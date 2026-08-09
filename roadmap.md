# Roadmap

The roadmap lives in **`harness.db`** (SQLite, gitignored, Leader-written,
primary checkout only) — not in this file. View it with:

```bash
python3 .claude/scripts/harness_db.py roadmap --active   # markdown table
python3 .claude/scripts/harness_db.py graph              # dependency graph
python3 .claude/scripts/harness_db.py ready              # parallel frontier
```

This pointer file exists so nobody reintroduces a hand-maintained table that
drifts from the DB and becomes a merge-conflict surface in parallel runs.
