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
┌──────────┐      ┌──────────┐      ┌──────────┐
│  <mod-a> │ ───▶ │  <mod-b> │ ───▶ │  <mod-c> │
└──────────┘      └──────────┘      └──────────┘
   (dependency direction — arrows only point one way)
```
Boundary rule: a module is earned when its interface is meaningfully smaller
than its implementation AND it is independently testable through that
interface alone.

## Key decisions
(pointers to docs/adr/, not restatements)

## Risks / debt
(3 bullets max)
