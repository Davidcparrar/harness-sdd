---
type: spec
status: draft
refs: [UC-NNN]
---

# Spec: <feature name> (roadmap NNN)
<!-- ≤2 pages — readable in 2 minutes, hook-enforced. -->

## Problem
(one paragraph: what changes for the user)

## Non-goals
- (explicit exclusions — the scope creep this feature invites)

## Assumptions
- [spike-verified] …
- [unverified] … <!-- no unverified assumption may be load-bearing for the test plan -->

## Reference Implementation
<!-- ≤150 lines, excerpt or pointer into spike/ref/.
     Illustrative — reimplement under constitution rules. Omit if no spike ran. -->

## Architecture Delta
(module-level changes; add `PROMOTES: <module>` iff a public interface or
module boundary changes — triggers module-doc amendment + ADR at merge)

## Test Plan
<!-- EARS form, interface-level only; each criterion = one test, written first,
     at its tagged level. [integration] required when crossing module
     boundaries; [e2e] required when touching the outer entry point. -->
- [unit] WHEN <condition> THE SYSTEM SHALL <behavior>
- [integration] WHEN <condition> THE SYSTEM SHALL <behavior>
- [e2e] WHEN <invalid input at entry point> THE SYSTEM SHALL <failure behavior>
- [property] FOR ALL <input> THE SYSTEM SHALL <invariant / round-trip law>
