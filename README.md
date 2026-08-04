# SDD Harness Template

Project template for the spec-driven, TDD, two-gate Claude Code harness.
Design rationale + sources: `../research/2026-08-03-sdd-harness/report.md`.

## Use
1. Copy this tree into a new project root (or sync into an existing one).
2. `chmod +x .claude/scripts/*.{sh,py}` and adjust `verify.sh` if the
   toolchain differs.
3. Copy `research-subagent.md` from your `deep-research` repo into
   `.claude/agents/` if you want in-pipeline research (deliberately not
   duplicated here — sync, don't fork).
4. Greenfield: run `/project-init`. Brownfield: run `/project-onboard`.
5. Then `/feature <id>` per roadmap row; `/feature-resume` after interruptions.

## Layout
```
CLAUDE.md                  Leader role (thin; <500 words)
roadmap.md                 project-level view, one line per feature
.claude/
  agents/                  spec-agent, spike-agent, implementer-python, reviewer
  commands/                project-init, project-onboard, feature, feature-resume
  scripts/                 verify.sh, check_test_imports.py, check_doc_budget.sh
  settings.json            hooks (budget/import checks on edit, verify on stop)
docs/
  constitution.md          conventions/test strategy — the fixed context (≤2p)
  architecture/            overview (1p canvas) + module 1-pagers
  use-cases/  adr/         ½-page templates
features/_template/        spec.md + state.md skeletons
```

## Adding a language
Never copy-fork `implementer-python.md`. Duplicate only the
`<!-- LANGUAGE OVERLAY -->` block into `implementer-<lang>.md`, keep the core
verbatim, and swap `verify.sh`'s commands. (Rationale: the python→react
copy-fork left `uv run pytest` in a React agent — see report §8.4.)

## Non-negotiables
- Two human gates: pre-implementation (spec) and pre-merge. Approval is
  explicit; agents never infer it.
- Tests touch public surfaces only (`__all__`), enforced by script, not prose.
- Spike code never reaches `src/` (hook-blocked).
- Every doc has a word ceiling; over budget = failing check, not a style nit.
