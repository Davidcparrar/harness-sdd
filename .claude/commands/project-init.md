# /project-init — Greenfield project layer

One-time pass. HITL is conversational (AskUserQuestion-driven), not gated —
the human is in the room; the two hard gates live in the feature pipeline.

1. **Interview** (you + spec-agent in project mode): what is this, for whom,
   what's explicitly out. → `docs/project.md` (1 page, frontmatter
   `type: vision`).
2. **Use cases** (spec-agent, project mode): `docs/use-cases/UC-NNN-*.md`,
   Jacobson-lite, ≤½ page each. No BPMN, no entity model unless the domain is
   data-heavy (then ONE `docs/entity-model.md` page is allowed).
3. **Architecture conversation** (you drafting with the human):
   `docs/architecture/overview.md` — module map + dependency direction,
   arc42-Inception-Canvas shape, 1 page — plus one interface 1-pager per module
   in `docs/architecture/modules/`. Boundary heuristic: a module is earned when
   its interface is meaningfully smaller than its implementation AND it is
   independently testable through that interface alone. Otherwise it's a folder.
4. **Constitution** (you + human): `docs/constitution.md` ≤2 pages —
   conventions, test strategy, public-interface rule, allowed libraries,
   budgets. Run `.claude/scripts/check_doc_budget.sh` before accepting.
5. **Roadmap seed**: one UC ⇒ 1–3 features, each sized to one pipeline pass.
   `harness_db.py init`, then per feature:
   `harness_db.py add <id> "<title>" --uc UC-NNN --modules <m1,m2>` and record
   every ordering constraint as an edge: `harness_db.py dep <id> <blocker>`
   (interface consumers depend on interface producers; platform modules
   before their first consumer). `harness_db.py graph` to sanity-check with
   the human.

Done when all artifacts exist, pass the budget check, and the human has
confirmed `harness_db.py roadmap` + `graph`.
