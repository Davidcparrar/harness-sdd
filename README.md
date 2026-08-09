# SDD Harness Template

Project template for the spec-driven, TDD, two-gate Claude Code harness.
Design rationale + sources: `../research/2026-08-03-sdd-harness/report.md`.

## Use
1. Copy this tree into a new project root (or sync into an existing one).
2. `chmod +x .claude/scripts/*.{sh,py}`; adjust `verify.sh` / `verify-web.sh`
   commands to the project toolchain.
3. Copy `research-subagent.md` from your `deep-research` repo into
   `.claude/agents/` if you want in-pipeline research (sync, don't fork).
4. Greenfield: `/project-init`. Brownfield: `/project-onboard`. Both seed the
   roadmap DB (`harness_db.py init/add/dep`).
5. Then `/feature <id>` per feature, `/feature-parallel` for the ready
   frontier, `/feature-resume` after interruptions.

## Layout
```
CLAUDE.md                  Leader role (thin)
roadmap.md                 pointer — the roadmap lives in harness.db
harness.db                 SQLite roadmap + dependency graph (gitignored,
                           Leader-written, primary checkout only)
.claude/
  agents/                  spec-agent, spike-agent, implementer-python,
                           implementer-web, reviewer
  commands/                project-init, project-onboard, feature,
                           feature-parallel, feature-resume
  scripts/                 verify.sh (+verify-web.sh chained),
                           check_test_imports.py, check_doc_budget.sh (+--hook),
                           harness_db.py (roadmap CRUD/deps/ready/graph),
                           worktree.sh (parallel checkouts, cap-enforced)
  worktrees/               one worktree per in-flight feature (gitignored)
  settings.json            hooks + least-privilege allowlist +
                           env.HARNESS_MAX_PARALLEL (parallel cap)
docs/                      constitution (≤2p), architecture canvas + module
                           1-pagers, use-cases, ADRs
features/<id>/             spec.md, state.md, spike/, review-*.md → archive/
```

## Pipeline
```
spike → spec → spec review → GATE 1 (human approves spec in session)
→ worktree → implement (TDD) → code review → push + PR
→ GATE 2 = the human MERGING the PR → bookkeeping (archive, db, ADRs)
```
Parallel: `harness_db.py ready` → disjoint module footprints only → one
worktree each (`worktree.sh add`, capped by `HARNESS_MAX_PARALLEL`) → one PR
each; second merger rebases and reruns verify.

## Adding a language
Never copy-fork an implementer. Duplicate only the
`<!-- LANGUAGE OVERLAY -->` block into `implementer-<lang>.md`, keep the core
verbatim, add a chained `verify-<lang>.sh`. (`implementer-web.md` is the
worked second example.)

## Non-negotiables
- Gate 1 is explicit in-session approval; Gate 2 is the PR merge itself —
  agents never merge PRs and never infer approval.
- Tests touch public surfaces only, enforced by script, not prose.
- Spike code never reaches `src/` (hook + verify-blocked).
- Every doc has a word ceiling; the budget hook blocks over-budget writes.
- Parallel work: disjoint modules, own worktree, capped; the DB is only ever
  written by the Leader from the primary checkout.
