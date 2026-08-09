# /feature <id> — Run the feature pipeline

$ARGUMENTS is the feature ID (`harness_db.py get <id>`). You are the Leader.

0. **Checkpoint first.** Create `features/<id>-<slug>/`, write `state.md`
   (feature, tier, phase, gate outcomes) BEFORE spawning anything; update it
   at every phase change. Files are the truth on resume.
1. **Size the pass** (tier table): trivial → skip to step 6 with the failing
   acceptance criterion as spec. Uncertain → spike MANDATORY; skipping
   requires the human to say so at kickoff — record it in `state.md`.
2. **Research** (optional): research-subagent → persisted to the feature dir.
3. **Spike** (per tier): spike-agent with the open questions.
   [`set <id> --status spiked`]
4. **Spec**: spec-agent (feature mode) [`--status specd`], then reviewer
   (spec mode). On REJECT, route by CLASS (CLAUDE.md).
5. **GATE 1** — present spec + review verdict. Approval is explicit; silence
   is not approval. Record it in `state.md`. [`--status approved`]
6. **Worktree**: `bash .claude/scripts/worktree.sh add <id>` (respects
   HARNESS_MAX_PARALLEL). All implementation happens inside it.
7. **Implement**: spawn implementer-<lang> with the delegation contract,
   working dir = the worktree. [`--status in-progress`]
   On `SPEC-CONFLICT`, stop and route to spec-agent.
8. **Review**: reviewer (code mode) inside the worktree; must rerun verify.
   [`--status in-review`] REJECT `code-defect` → fix loop ≤2 cycles →
   escalate. REJECT `spec-amendment` → amend → human approves diff → re-implement.
9. **Push + PR**: commit, push `feat/<id>`, `gh pr create` — body: one-para
   summary, link to `features/<id>/spec.md` + `review-code.md`.
   [`--status pr-open --pr <url>`] Then **STOP — Gate 2 is the human merging
   the PR.** Do not merge it yourself.
10. **Post-merge bookkeeping** (only after `gh pr view --json state` says
    MERGED): apply `PROMOTES:` deltas to module docs + ADR, move the feature
    dir to `features/archive/`, [`--status merged`],
    `worktree.sh remove <id>`, delete branches, fast-forward main.
