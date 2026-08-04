# /feature-resume [id] — Resume an interrupted feature pass

1. Find the feature dir — the one named, else the most recent under `features/`
   whose `state.md` phase is not `merged`/`parked`.
2. Rebuild true status from files, trusting them over `state.md`:
   - spike done ⇔ `spike/findings.md` ends with `<!-- STATUS: COMPLETE -->`
   - spec done ⇔ `spec.md` exists and its review verdict file exists
   - implementation done ⇔ `verify.sh` passes on the branch
   - a gate passed ⇔ `state.md` records the human's explicit approval —
     NEVER infer approval from artifact existence.
3. Continue from the first incomplete phase via the `/feature` protocol.
   Never redo completed work; never skip a gate that hasn't been recorded.
