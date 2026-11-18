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
> Each planning applies the [common policy](../kernel/processes/planning-horizons.md#^common-policy) at its own planning horizon, as the decision on [plannings across horizons](../adr/plannings-across-horizons.md) states. Each planning held logs one entry in the log of plannings.

- [Strategic planning](strategic-planning.md): decides the active deliverables and the policies for the coming cycles
- [Cycle planning](cycle-planning.md): selects the work packages and the explorations of a cycle, and fits their budgets to the buckets
- [Week planning](week-planning.md): closes a week and commits the next one
- [Day planning](day-planning.md): marks the tasks of a day, and admits into the week the tasks proposed for the day

## Decisions during the work

- [Checkpoint decision](checkpoint-decision.md): decides the fate of a piece of work whose budget is consumed
- [Tooling request](tooling-request.md): decides whether and how far a means is built when the work appears blocked

## Coordination

- [Request triage](request-triage.md): decides the outcome of an unplanned request at its arrival
- [External request](external-request.md): states a request to an external party or to a member, with its follow-up and its fallback
- [Deadline feasibility](deadline-feasibility.md): tests a date fixed from outside before it is accepted, and at each cycle planning
