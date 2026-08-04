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
<!-- EARS form, interface-level only; each criterion = one test, written first. -->
- WHEN <condition> THE SYSTEM SHALL <behavior>
- WHEN <condition> THE SYSTEM SHALL <behavior>
