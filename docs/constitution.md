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
- Levels allowed: E2E, integration, unit **of public interfaces only**.
- Public surface = `__all__` of each package `__init__.py`. Underscore ⇒
  private ⇒ untestable. Enforced by `check_test_imports.py`.
- No mocks for executable code: tmp dirs, real components; fakes only at
  system edges (network, clock, external services).
- TDD: acceptance criteria (EARS) → failing tests → implementation.

## Conventions
- Functional-first internals; class-based API only where consumers expect it
  (library surface). Types everywhere; illegal states unrepresentable.
- Naming: snake_case / PascalCase / UPPER_SNAKE. 80-col. f-strings only.
- Comments: only non-obvious *why*; default none.
- Allowed libraries: (list; additions require an ADR)

## Budgets (hook-enforced)
constitution ≤2p · spec ≤2p · module doc ≤1p · ADR ≤½p · use case ≤½p ·
spike findings ≤1p · agent inline return ≤300 tokens
