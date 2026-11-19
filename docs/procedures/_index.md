---
tags:
  - index
index: "[horai documentation](docs/_index.md)"
aliases:
  - Procedures
---
# Procedures

Guides the performance of each recurring act of the kernel, once the [rule](../kernel/processes/_index.md) that it applies is fixed. The procedures of a [module](../modules/_index.md) are stated with that module.

## Installation

- [Bootstrap](bootstrap.md): installs the method on an existing inventory of tasks

## Planning

> [!IMPORTANT] One policy for every planning
> Each planning applies the [common policy](../kernel/processes/plannings.md#^common-policy) at its own cycle, as the decision on [plannings across cycles](../adr/plannings-across-cycles.md) states. Each planning held logs one entry in the log of plannings.

> [!IMPORTANT] Composition of a planning
> The procedure of a planning composes the common policy with the procedures of the operations that its cycle declares, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states. Beside the seven steps and the links to the operations, a procedure of a planning states only the steps specific to its default cycle.

- [Season planning](season-planning.md): decides the active deliverables and the policies for the coming rounds
- [Round planning](round-planning.md): selects the work packages and the explorations of a round, and fits their budgets to the buckets
- [Week planning](week-planning.md): closes a week and commits the next one
- [Day planning](day-planning.md): marks the tasks of a day, and admits into the week the tasks proposed for the day
- [Operations](operations/_index.md): guides each operation of a planning at every cycle whose declaration lists it

## Decisions during the work

- [Checkpoint decision](checkpoint-decision.md): decides the fate of a piece of work whose budget is consumed
- [Tooling request](tooling-request.md): decides whether and how far a means is built when the work appears blocked

## Coordination

- [Request triage](request-triage.md): decides the outcome of an unplanned request at its arrival
- [External request](external-request.md): states a request to an external party or to a member, with its follow-up and its fallback
- [Deadline feasibility](deadline-feasibility.md): tests a date fixed from outside before it is accepted, and at each round planning
