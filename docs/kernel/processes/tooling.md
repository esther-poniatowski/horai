---
tags:
  - theory
index: "[Processes](docs/kernel/processes/_index.md)"
aliases:
  - Tooling
  - Pull rule
  - Constraint logic
---
# Tooling

> [!QUESTION] Goal: how is the work on means bounded, so that it serves the results without absorbing them?

A work package depends on an [artifact, not on its generator](../objects/dependency.md#^artifact-dependency). Four rules follow for the work on means, such as tools, templates and the code of a simulation.

1. **Pull rule.** No task of tooling exists without a named work package that consumes its output. The task is completed when that work package is unblocked, not when the means is complete. ^pull-rule
2. **Thin slice.** The work implements the smallest end-to-end path that serves the consumer. Each deferred generalization of the means is entered in the [register of debt](#^debt). ^thin-slice
3. **Constraint rule.** A means that blocks a committed work package is the constraint of the system. The means is driven without interruption to a thin slice, under a fixed [appetite](../objects/appetite.md). The slice is charged as its work package states, by the rule on a [declared asset](#^declared-asset). A ceiling on the improving work within the [bucket](../objects/bucket.md) that holds the means applies only to the work that blocks nothing. ^constraint-rule
4. **No overrun outward.** The former rule forbade a block of a stream of means to extend into the block of another stream, since work on means absorbed whole days by that route. Its restatement on buckets remains [open](capacity-allocation.md#^overrun).

## Register of debt

Each deferred generalization of a means is an entry of the [register of debt](../objects/activity.md#^fault-and-weakness), as a known weakness of any other deliverable or asset is. A *fixing* task on a means closed by a workaround also writes an entry for the cause of its fault. ^debt

## Limits of the rules

- **Means that are results.** The rules do not apply to a means that is delivered to a party and valued for itself, such as a tool built for the role of administrator. Such a means is a deliverable, by the test of purpose among the [output classes](../objects/output.md).
- **A declared asset.** The agent may declare a means an asset by writing the record of the asset, with its standard, and by naming the asset as the parent of its work packages. The hours of the means are then charged to the asset, as the decision on [stores of actions and the life of a task](../../adr/stores-of-actions-and-task-life.md) states. By the same decision, when a slice of work on the means blocks a deliverable under the [constraint rule](#^constraint-rule), the work package that holds the slice decides its charge. When that work package names the asset as its parent, the slice is charged to the asset. Otherwise, the slice is charged to the deliverable, and the means is an intermediate output. ^declared-asset
- **Delegation changes the costs.** When the building of a means is delegated, to a [member](../objects/member.md) or to an [external party](../objects/external-party.md), building is cheap and the scarce resources are verification and maintenance. The choice of a durable means therefore weighs the cost of maintaining it, and the time of verification is [logged](feedback.md#^verification-time).
- **Make or obtain.** Under a cardinal [worth](../objects/value.md), the cost of building is compared with the cost of obtaining the means from outside.
- **Recurrent requests pull tooling.** A reactive request that recurs is a consumer in the sense of the pull rule, as the process of [reactive work](reactive-work.md) states.

The rules derive from [Lean pull](../../references/kanban-and-lean-pull.md) and from the [theory of constraints](../../references/critical-path-and-constraints.md). The decision on [constraint logic](../../adr/enablement-constraint-logic.md) records why a flat maximum was rejected. The steps are given in the [procedure for a tooling request](../../procedures/tooling-request.md).
