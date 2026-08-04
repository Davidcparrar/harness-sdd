# /feature <id> — Run the feature pipeline

$ARGUMENTS is the roadmap feature ID. You are the Leader; follow CLAUDE.md.

0. **Checkpoint first.** Create `features/<id>-<slug>/` and write `state.md`
   (feature, tier, phase, gate outcomes) BEFORE spawning anything. Update it at
   every phase change. Files are the truth on resume.
1. **Size the pass** (tier table in CLAUDE.md). Trivial ⇒ skip to step 5 with
   the failing acceptance criterion as the spec. Uncertain ⇒ spike is
   MANDATORY; skipping requires the human to say so at kickoff, and you record
   that in `state.md`.
2. **Research** (optional): research-subagent, findings persisted to the
   feature dir.
3. **Spike** (per tier): spawn spike-agent with the open questions.
   [roadmap → `spiked`]
4. **Spec**: spawn spec-agent (feature mode). [roadmap → `spec'd`]
   Then reviewer (spec mode). On REJECT, route by CLASS (CLAUDE.md table).
5. **GATE 1** — present the spec + review verdict to the human. Approval is
   explicit; silence is not approval. [roadmap → `approved`]
6. **Implement**: spawn implementer-<lang> with the delegation contract
   (objective, output format, authoritative context, boundaries, budget).
   [roadmap → `in-progress`]. On `SPEC-CONFLICT`, stop and route to spec-agent.
7. **Review**: reviewer (code mode). [roadmap → `in-review`]
   On REJECT class `code-defect`: fix loop, ≤2 cycles, then escalate to human.
   On REJECT class `spec-amendment`: spec-agent amends → human approves the
   diff (mini-Gate-1) → targeted re-implementation.
8. **GATE 2** — present diff summary + review verdict to the human.
9. **Merge**: apply `PROMOTES:` deltas to `docs/architecture/modules/`, write
   ADR if boundaries changed, move the feature dir to `features/archive/`,
   [roadmap → `merged`].
