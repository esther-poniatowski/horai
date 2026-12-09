---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Kanban and Lean pull
  - Work-in-progress limit
---
# Kanban and Lean pull

The Kanban Method is recorded under the fundamental questions in the note on the [Kanban Method](frameworks/kanban.md). Benson and Barry adapted Kanban to the work of one person [benson2011].

## Method

- **Pull.** A piece of work starts when a downstream stage has capacity for it or demands its output, and not when it becomes available upstream.

Two neighboring heuristics of software practice bear on the same question. The *rule of three* admits a duplication twice and calls for an abstraction at the third occurrence [fowler1999]. The *walking skeleton* is the smallest end-to-end implementation of a system, built before any part is completed [cockburn2004].

## Bearing on `horai`

- The [commitment states](../kernel/objects/commitment-state.md) apply the commitment point. The ideas file of the [capture](../adr/ratified-ontology.md) holds options in the sense of the [Kanban Method](frameworks/kanban.md#^option).
- The [pull rule](../kernel/processes/tooling.md#^pull-rule) and the thin slice apply pull and the walking skeleton to tooling.
- The limit of three papers in the [reading pipeline](../modules/bibliography/reading-pipeline.md#^pipeline) is a limit on work in progress. The review of 2026-11-11 found no controlled evidence on such limits for one person, so the value is a default.

## Sources

- [benson2011] ○ Benson and Barry, *Personal Kanban: Mapping Work, Navigating Life*, Modus Cooperandi Press, 2011
- [fowler1999] ○ Fowler, *Refactoring: Improving the Design of Existing Code*, Addison-Wesley, 1999
- [cockburn2004] ○ Cockburn, *Crystal Clear: A Human-Powered Methodology for Small Teams*, Addison-Wesley, 2004
