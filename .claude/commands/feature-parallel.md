# /feature-parallel — Run ready features concurrently

Parallelism is module-footprint-gated AND capped. Spec/spike/Gate-1 work is
NOT parallelized — only approved features enter here.

1. **Frontier**: `harness_db.py ready` (approved + all deps merged). Drop any
   feature whose `modules` footprint overlaps another selected or in-flight
   feature. Deps and footprints must be recorded honestly — if two "disjoint"
   features share a file, they weren't disjoint; fix the module map.
2. **Cap**: take at most `HARNESS_MAX_PARALLEL` minus already-active
   worktrees (`worktree.sh` refuses beyond the cap mechanically — do not
   work around a REFUSED).
3. **Launch**: for each selected feature, `worktree.sh add <id>`, then spawn
   all implementers in ONE message (each pinned to its worktree path, with
   the standard delegation contract). As each returns, spawn its reviewer;
   as each review passes, push + `gh pr create` per feature
   [`--status pr-open --pr <url>`].
4. **Gate 2 stays per-feature**: each PR is merged (or declined) by the human
   independently. Merge order rule: whoever merges second rebases
   `feat/<id>` on origin/main and reruns `verify.sh` before merging.
5. **Bookkeeping per merged PR** as in `/feature` step 10.
6. All DB status updates happen in the primary checkout by you — worktree
   agents never touch `harness.db`.
