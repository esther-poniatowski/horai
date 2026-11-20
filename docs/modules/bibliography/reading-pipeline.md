---
tags:
  - module
  - theory
index: "[Bibliography](docs/modules/bibliography/_index.md)"
aliases:
  - Reading pipeline
  - Positioning questions
---
# Reading pipeline

> [!QUESTION] Goal: how is reading selected and bounded, so that it positions each deliverable and starts from a definite point?

## Entry point

Each deliverable maintains a list of **positioning questions**, such as "which existing result is closest to this claim?" or "which method solves this subproblem?". Reading is selected against these questions, which gives the tasks of *surveying* a starting point. ^positioning-questions

## Pipeline

A paper passes through four steps: inbox, triaged, read, synthesized. ^pipeline

- **Triage is delegated.** [Members](../../kernel/objects/member.md) of the team perform the first pass on the inbox, and the reader decides to keep or to discard.
- **Work in progress is limited.** At most three papers are in the step `read` at once, a default taken from [Kanban](../../references/kanban-and-lean-pull.md).
- **Depth is chosen.** A paper receives one of the three depths of [three-pass reading](../../references/three-pass-reading.md): a decision in ten minutes, a structured note in one hour, or a full reproduction, reserved for a paper whose method is reused.
- **A session ends with an artifact.** Each session produces a paragraph of related work or a note linked to the claims of a deliverable.

## Two modes

| Mode | Source of the reading | Budget |
| --- | --- | --- |
| Targeted | a positioning question or a work package | the budget of the work package that needs the reading, within the bucket of its target output |
| Surveillance | alerts and new publications | one session a week, within the bucket of the knowledge of the state of the art |

The steps of a session are given in the [procedure for a reading session](reading-session.md).
