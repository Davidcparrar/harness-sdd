---
type: architecture
status: draft
refs: []
---

# Architecture Overview
<!-- 1 page, arc42-canvas shape. The module map every agent loads —
     keep it interface-grained, never implementation-grained. -->

## Value & key requirements
(3 bullets max: what this system must do well)

## Module map
```
┌───────────┐   ┌───────────┐      feature modules (vertical,
│ <feat-a>  │   │ <feat-b>  │      one per domain area)
└─────┬─────┘   └─────┬─────┘
      ▼               ▼
┌────────┐  ┌────────┐             platform modules (horizontal,
│ <db>   │  │ <llm>  │             cross-cutting; port + adapters inside)
└────────┘  └────────┘
   (arrows only point down/one way — platform never imports feature)
```
Boundary rule: a module is earned when its interface is meaningfully smaller
than its implementation AND it is independently testable through that
interface alone. Cross-cutting concerns are platform modules, extracted on
second use — see constitution › Architecture.

## Key decisions
(pointers to docs/adr/, not restatements)

## Risks / debt
(3 bullets max)
