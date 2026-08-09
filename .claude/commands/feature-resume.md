# /feature-resume [id] — Resume an interrupted feature pass

1. Find the feature — the one named, else `harness_db.py list` for the most
   advanced non-merged/non-parked status, cross-checked against non-archived
   `features/*/` dirs and `git worktree list`.
2. Rebuild true status from files, trusting them over `state.md` and the DB:
   - spike done ⇔ `spike/findings.md` ends with `<!-- STATUS: COMPLETE -->`
   - spec done ⇔ `spec.md` + its review verdict file exist
   - implementation done ⇔ `verify.sh` passes inside the feature's worktree
   - Gate 1 passed ⇔ `state.md` records the human's explicit approval —
     NEVER inferred from artifact existence
   - Gate 2 passed ⇔ `gh pr view <pr> --json state` says MERGED —
     NEVER inferred from the PR merely existing
3. Reconcile the DB to the rebuilt truth (`harness_db.py set`), then continue
   from the first incomplete phase via `/feature`. Never redo completed work;
   never skip a gate that isn't recorded/merged.
