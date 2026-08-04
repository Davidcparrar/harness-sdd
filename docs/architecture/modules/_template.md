---
type: module
status: draft
refs: []
---

# Module: <name>
<!-- ≤1 page. Interface-first: this is the ONLY thing neighbor agents load. -->

## Public interface
<!-- The names in __all__, with one-line signatures + contracts.
     If this section can't say anything the code doesn't, merge the module back. -->
- `func(x: T) -> U` — what it guarantees; errors it raises

## Invariants & decisions
- (what must always hold; link ADRs)

## Dependencies
- consumes: <module> (via its public interface only)
