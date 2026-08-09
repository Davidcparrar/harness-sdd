#!/usr/bin/env python3
"""Harness state DB: roadmap + feature dependency graph in SQLite.

The DB (default: harness.db at repo root, override with HARNESS_DB) is the
authoritative roadmap; `roadmap` renders the human view on demand.

Commands:
  init                                  create schema (idempotent)
  add ID TITLE [--uc] [--modules] [--tier] [--status] [--dir] [--notes]
  set ID [--status] [--title] [--tier] [--dir] [--pr] [--notes]
  get ID                                row + deps + dependents
  rm ID
  list [--status S]                     terse listing
  roadmap [--status S] [--active]      markdown table view
  dep ID DEPENDS_ON                     add edge (cycle-checked)
  undep ID DEPENDS_ON                   remove edge
  ready                                 approved features whose deps are all
                                        merged = the parallel frontier
  graph [--dot]                         dependency graph (ascii or graphviz)

Statuses: proposed spiked specd approved in-progress in-review pr-open merged parked
"""

from __future__ import annotations

import argparse
import os
import sqlite3
import subprocess
import sys

STATUSES = (
    "proposed", "spiked", "specd", "approved",
    "in-progress", "in-review", "pr-open", "merged", "parked",
)
TIERS = ("trivial", "standard", "uncertain")

SCHEMA = f"""
CREATE TABLE IF NOT EXISTS features (
  id         TEXT PRIMARY KEY,
  title      TEXT NOT NULL,
  uc         TEXT NOT NULL DEFAULT '',
  modules    TEXT NOT NULL DEFAULT '',
  tier       TEXT NOT NULL DEFAULT 'standard'
             CHECK (tier IN {TIERS!r}),
  status     TEXT NOT NULL DEFAULT 'proposed'
             CHECK (status IN {STATUSES!r}),
  dir        TEXT NOT NULL DEFAULT '',
  pr_url     TEXT NOT NULL DEFAULT '',
  notes      TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS deps (
  feature_id TEXT NOT NULL REFERENCES features(id) ON DELETE CASCADE,
  depends_on TEXT NOT NULL REFERENCES features(id) ON DELETE CASCADE,
  PRIMARY KEY (feature_id, depends_on),
  CHECK (feature_id <> depends_on)
);
"""


def db_path() -> str:
    if path := os.environ.get("HARNESS_DB"):
        return path
    try:
        root = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
    except subprocess.CalledProcessError:
        root = "."
    return os.path.join(root, "harness.db")


def connect() -> sqlite3.Connection:
    con = sqlite3.connect(db_path())
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(SCHEMA)
    return con


def touch(con: sqlite3.Connection, fid: str) -> None:
    con.execute(
        "UPDATE features SET updated_at = datetime('now') WHERE id = ?", (fid,)
    )


def require(con: sqlite3.Connection, fid: str) -> sqlite3.Row:
    row = con.execute("SELECT * FROM features WHERE id = ?", (fid,)).fetchone()
    if row is None:
        sys.exit(f"error: no feature '{fid}'")
    return row


def transitive_deps(con: sqlite3.Connection, fid: str) -> set[str]:
    seen: set[str] = set()
    stack = [fid]
    while stack:
        for (dep,) in con.execute(
            "SELECT depends_on FROM deps WHERE feature_id = ?", (stack.pop(),)
        ):
            if dep not in seen:
                seen.add(dep)
                stack.append(dep)
    return seen


def cmd_add(con, a) -> None:
    con.execute(
        "INSERT INTO features (id, title, uc, modules, tier, status, dir, notes)"
        " VALUES (?,?,?,?,?,?,?,?)",
        (a.id, a.title, a.uc, a.modules, a.tier, a.status, a.dir, a.notes),
    )
    print(f"added {a.id}: {a.title} [{a.status}]")


def cmd_set(con, a) -> None:
    require(con, a.id)
    fields = {
        "status": a.status, "title": a.title, "tier": a.tier,
        "dir": a.dir, "pr_url": a.pr, "notes": a.notes,
    }
    updates = {k: v for k, v in fields.items() if v is not None}
    if not updates:
        sys.exit("error: nothing to set")
    cols = ", ".join(f"{k} = ?" for k in updates)
    con.execute(
        f"UPDATE features SET {cols} WHERE id = ?", (*updates.values(), a.id)
    )
    touch(con, a.id)
    print(f"{a.id}: " + ", ".join(f"{k}={v}" for k, v in updates.items()))


def cmd_get(con, a) -> None:
    row = require(con, a.id)
    for key in row.keys():
        print(f"{key:11} {row[key]}")
    deps = [r[0] for r in con.execute(
        "SELECT depends_on FROM deps WHERE feature_id = ? ORDER BY 1", (a.id,))]
    dependents = [r[0] for r in con.execute(
        "SELECT feature_id FROM deps WHERE depends_on = ? ORDER BY 1", (a.id,))]
    print(f"{'depends on':11} {', '.join(deps) or '-'}")
    print(f"{'blocks':11} {', '.join(dependents) or '-'}")


def cmd_rm(con, a) -> None:
    require(con, a.id)
    con.execute("DELETE FROM features WHERE id = ?", (a.id,))
    print(f"removed {a.id}")


def cmd_list(con, a) -> None:
    query = "SELECT id, status, tier, title FROM features"
    params: tuple = ()
    if a.status:
        query += " WHERE status = ?"
        params = (a.status,)
    for row in con.execute(query + " ORDER BY id", params):
        print(f"{row['id']:6} {row['status']:12} {row['tier']:9} {row['title']}")


def cmd_roadmap(con, a) -> None:
    query = "SELECT * FROM features"
    params: tuple = ()
    if a.status:
        query, params = query + " WHERE status = ?", (a.status,)
    elif a.active:
        query += " WHERE status NOT IN ('merged', 'parked')"
    rows = con.execute(query + " ORDER BY id", params).fetchall()
    print("| ID | Feature | UC | Module(s) | Status | Deps | PR |")
    print("|----|---------|----|-----------|--------|------|----|")
    for r in rows:
        deps = ", ".join(d[0] for d in con.execute(
            "SELECT depends_on FROM deps WHERE feature_id = ? ORDER BY 1",
            (r["id"],)))
        print(f"| {r['id']} | {r['title']} | {r['uc'] or '—'} "
              f"| {r['modules'] or '—'} | {r['status']} | {deps or '—'} "
              f"| {r['pr_url'] or '—'} |")


def cmd_dep(con, a) -> None:
    require(con, a.id)
    require(con, a.depends_on)
    if a.id in transitive_deps(con, a.depends_on):
        sys.exit(f"error: {a.id} -> {a.depends_on} would create a cycle")
    con.execute(
        "INSERT OR IGNORE INTO deps (feature_id, depends_on) VALUES (?, ?)",
        (a.id, a.depends_on),
    )
    print(f"{a.id} depends on {a.depends_on}")


def cmd_undep(con, a) -> None:
    con.execute(
        "DELETE FROM deps WHERE feature_id = ? AND depends_on = ?",
        (a.id, a.depends_on),
    )
    print(f"removed {a.id} -> {a.depends_on}")


def cmd_ready(con, a) -> None:
    rows = con.execute("""
        SELECT f.id, f.title, f.modules FROM features f
        WHERE f.status = 'approved'
          AND NOT EXISTS (
            SELECT 1 FROM deps d
            JOIN features fd ON fd.id = d.depends_on
            WHERE d.feature_id = f.id AND fd.status <> 'merged')
        ORDER BY f.id
    """).fetchall()
    for r in rows:
        print(f"{r['id']:6} [{r['modules'] or 'no modules listed'}] {r['title']}")
    if not rows:
        print("(no approved features with all dependencies merged)")


def cmd_graph(con, a) -> None:
    feats = con.execute("SELECT id, status FROM features ORDER BY id").fetchall()
    edges = con.execute(
        "SELECT feature_id, depends_on FROM deps ORDER BY 1, 2").fetchall()
    if a.dot:
        print("digraph roadmap {\n  rankdir=LR;")
        for f in feats:
            print(f'  "{f["id"]}" [label="{f["id"]}\\n{f["status"]}"];')
        for e in edges:
            print(f'  "{e["depends_on"]}" -> "{e["feature_id"]}";')
        print("}")
        return
    blocked = {e["feature_id"] for e in edges}
    for f in feats:
        deps = [e["depends_on"] for e in edges if e["feature_id"] == f["id"]]
        arrow = f" <- {', '.join(deps)}" if deps else ""
        root = "" if f["id"] in blocked else " (root)"
        print(f"{f['id']} [{f['status']}]{arrow}{root}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init")
    a = sub.add_parser("add")
    a.add_argument("id"); a.add_argument("title")
    a.add_argument("--uc", default=""); a.add_argument("--modules", default="")
    a.add_argument("--tier", default="standard", choices=TIERS)
    a.add_argument("--status", default="proposed", choices=STATUSES)
    a.add_argument("--dir", default=""); a.add_argument("--notes", default="")
    s = sub.add_parser("set")
    s.add_argument("id")
    s.add_argument("--status", choices=STATUSES); s.add_argument("--title")
    s.add_argument("--tier", choices=TIERS); s.add_argument("--dir")
    s.add_argument("--pr"); s.add_argument("--notes")
    sub.add_parser("get").add_argument("id")
    sub.add_parser("rm").add_argument("id")
    ls = sub.add_parser("list"); ls.add_argument("--status", choices=STATUSES)
    rm_ = sub.add_parser("roadmap")
    rm_.add_argument("--status", choices=STATUSES)
    rm_.add_argument("--active", action="store_true")
    d = sub.add_parser("dep"); d.add_argument("id"); d.add_argument("depends_on")
    u = sub.add_parser("undep"); u.add_argument("id"); u.add_argument("depends_on")
    sub.add_parser("ready")
    g = sub.add_parser("graph"); g.add_argument("--dot", action="store_true")

    args = p.parse_args()
    con = connect()
    with con:
        if args.cmd == "init":
            print(f"initialized {db_path()}")
        else:
            globals()[f"cmd_{args.cmd}"](con, args)


if __name__ == "__main__":
    main()
