---
type: constitution
status: draft
refs: []
---

# Constitution
<!-- ≤2 pages, hook-enforced. Adding a rule that busts the budget means
     deleting one — or turning the rule into a script/hook (0 tokens at runtime). -->

## Project shape
- [ ] Application | Library — (pick; changes API/idiom rules)
- Language/toolchain: Python 3.13+, uv, ruff, ty, pytest

## Test strategy (binding)
- Levels allowed — all through **public interfaces only**:
  - **Unit**: one module's public surface, in-process.
  - **Integration**: 2+ modules together through their public interfaces,
    real components (tmp dirs, in-memory infra). REQUIRED for any feature
    crossing module boundaries.
  - **E2E**: the whole system through its outermost entry point (CLI/API).
    REQUIRED for any feature touching that entry point: ≥1 happy + 1 failure path.
  - **Property-based** (Hypothesis): for invariants, round-trips
    (encode/decode, save/load), and algebraic laws — prefer over example
    lists when the input space is large.
- Public surface = `__all__` of each package `__init__.py`. Underscore ⇒
  private ⇒ untestable. Enforced by `check_test_imports.py`.
- No mocks for executable code: tmp dirs, real components; fakes only at
  system edges (network, clock, external services).
- TDD: acceptance criteria (EARS) → failing tests → implementation.

## Architecture (binding)
- Modular by default: dependency direction per `architecture/overview.md`,
  minimal cross-module coupling, neighbors known by public interface only.
- A module is earned when its interface is meaningfully smaller than its
  implementation AND it is independently testable through that interface
  alone. Otherwise it's a folder — don't split, don't document it separately.
- Any new cross-module dependency must be justified in the spec's
  Architecture Delta; one that reverses the dependency direction is a
  review-blocking violation.
- Two module kinds: **feature** modules (vertical, one per domain area) and
  **platform** modules (horizontal cross-cutting concerns — e.g. db, auth,
  llm — port defined once, adapters inside). Features depend downward on
  platform interfaces; a platform module NEVER imports a feature module,
  and features never import each other's internals sideways.
- Extract on second use: a cross-cutting concern lives inside the one feature
  that uses it until a second feature needs it — then promote it to a
  platform module (`PROMOTES:` delta + ADR). No `utils`/`common` dumping
  ground: a shared module must still pass the earn-a-module rule.

## Conventions
- Functional-first internals; class-based API only where consumers expect it
  (library surface). Types everywhere; illegal states unrepresentable.
- Naming: snake_case / PascalCase / UPPER_SNAKE. 80-col. f-strings only.
- Comments: only non-obvious *why*; default none.
- Allowed libraries: (list; additions require an ADR)

## Budgets (hook-enforced)
constitution ≤2p · spec ≤2p · module doc ≤1p · ADR ≤½p · use case ≤½p ·
spike findings ≤1p · agent inline return ≤300 tokens
