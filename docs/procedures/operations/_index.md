---
tags:
  - index
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Operations
  - Procedures of the operations
---
# Operations

Guides each [operation](../../kernel/processes/plannings.md#^operations) of a planning, step by step, at every cycle that declares it.

> [!IMPORTANT] Performers of the steps
> Each step names its default performer: the user, a member or a tool. A step names a tool only where a command of `horai` performs it, as the [command reference](../../guide/cli-reference.md) documents. The settings may assign another performer to a step; the field by which they assign one remains open in the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md).

> [!IMPORTANT] Operation and step of the common policy
> The operation *take in* decides the unexpected tasks. The third step of the [common policy](../../kernel/processes/plannings.md#^common-policy) takes in the candidates of a commitment, and no operation selects those candidates.

## Tests against the recorded work

- [Assess](assess.md): compares the targets of the aims and the deadlines with the recorded work

## Bounds of a commitment

- [Admit](admit.md): decides which deliverables become active under the cap and the feasibility test
- [Allocate](allocate.md): fits the committed work to the amounts of the buckets

## Placement in time

- [Distribute](distribute.md): places the committed work in blocks, request windows and appointments
- [Focus](focus.md): orders the work of a day by a main task and other marks

## Unplanned events

- [Take in](take-in.md): decides the unexpected tasks that enter a plan
- [Adjust](adjust.md): restores a plan whose commitments no longer fit
- [Acknowledge](acknowledge.md): reads the events recorded by members and acknowledges their tasks
