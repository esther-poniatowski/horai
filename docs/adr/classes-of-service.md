---
tags:
  - decision
status: accepted
created: 2026-11-16
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Class of service
  - Response mode
---
# Classes of service

> [!QUESTION] Goal: what does the class of service of a task name, so that the term keeps the meaning that Kanban gives it?

`horai` named "class of service" the speed at which the agent answers a kind of request, stated per party. Kanban names by that term the profile of urgency of a work item, which follows from the shape of its cost of delay.

## Decision

- **Class of service.** The class of service of a task is one of `expedite`, `fixed_date`, `standard` and `intangible`, in the sense of Kanban.
- **Computed.** The class is computed for each task from its recorded fields, and the agent does not state it.
- **Response mode.** The speed at which the agent answers a kind of request is its response mode, stated optionally per party, as the decision on [parties, derived deliverables and the lifetimes of the profile](parties-and-derived-deliverables.md) records.
- **Required response mode.** Each kind of request states its default response mode, and the check rejects a kind without a response mode.

## Constraints that decide the terms

- **A conventional term keeps its definition,** as the rule of terms of the [alignment with the time-management course](time-management-alignment.md) requires.
- **A field is read by a rule.** A class stated by the agent would repeat the deadlines and the origin of the task.

## Options weighed

- **The class of service stated by the agent on each task.** Rejected for the second constraint.
- **"Class of service" kept for the response to a request.** Rejected for the first constraint.

## Consequences

- The schema of the parties names the response modes, and the kernel note on reactive work follows.
- The test that assigns each class from the fields of a task, and the rule that reads the class, remain open.
