# /project-onboard — Brownfield project layer

Same artifacts as `/project-init`, different door. This is the one place a
parallel wave transfers from the research harness: *reading* a codebase is
independent work even when writing isn't.

1. **Explore sweep**: spawn 2–5 read-only Explore agents in a single message,
   each owning a disjoint slice (entry points & flows / module boundaries &
   dependency direction / conventions & tooling / test landscape). Each returns
   inline findings ≤1 page; you persist them to `docs/onboarding/agent-<n>.md`.
2. **Architecture as found**: distill the sweep into
   `docs/architecture/overview.md` + module 1-pagers describing what IS, not
   what should be. Note violations of the dependency direction; don't fix them.
3. **Constitution, descriptive first**: record conventions *as found* in
   `docs/constitution.md`; the human blesses (or amends) them into prescriptive.
   Existing-code conventions win over personal preference — flag conflicts,
   don't silently override.
4. **Use cases — only for what's about to change.** Do not reverse-engineer
   UC docs for stable code nobody will touch.
5. **Roadmap seed** from the human's backlog, status `proposed`.

Converges on the identical artifact set as `/project-init`, so the feature
pipeline is entry-agnostic from here on.
