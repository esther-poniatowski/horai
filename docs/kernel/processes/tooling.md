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

1. **Pull rule.** No task of tooling exists without a named work package that consumes its output. The task is done when that work package is unblocked, not when the means is complete. ^pull-rule
2. **Thin slice.** The work implements the smallest end-to-end path that serves the consumer. Generalizations go to the **register of debt**, a set of [loose tasks](../objects/work-hierarchy.md) that hold the deferred generalizations of the means. The **work on debt** is the work on the tasks of that register, processed in a [cool-down](../objects/cycle.md#^cool-down). ^debt
3. **Constraint rule.** A means that blocks a committed work package is the constraint of the system. The means is driven without interruption to a thin slice, under a fixed [appetite](../objects/appetite.md) charged to the consuming work package. A ceiling on the [bucket](../objects/bucket.md) that holds the means, such as a ceiling on capability building, applies only to the work that blocks nothing. ^constraint-rule
4. **No overrun outward.** The former rule forbade a block of a stream of means to extend into the block of another stream, since work on means absorbed whole days by that route. Its restatement on buckets remains [open](capacity-allocation.md#^overrun).

## Limits of the rules

- **Means that are results.** The rules do not apply to a means that is delivered to a party and valued for itself, such as a tool built for the role of administrator. Such a means is a deliverable, by the test of membership of the [output class](../objects/output.md).
- **A declared asset.** The agent may declare a means an asset, by naming it as the parent of its work package. The hours of the means are then charged to the asset, as the decision on [stores of actions and the life of a task](../../adr/stores-of-actions-and-task-life.md) states. The constraint rule charges a blocking slice to the consuming work package instead, and the records do not yet reconcile the two charges.
- **Delegation changes the costs.** When the building of a means is delegated, to a [member](../objects/member.md) or to an [external party](../objects/external-party.md), building is cheap and the scarce resources are verification and maintenance. The choice of a durable means therefore weighs the cost of maintaining it, and the time of verification is [logged](feedback.md#^verification-time).
- **Make or obtain.** Under a cardinal [worth](../objects/value.md), the cost of building is compared with the cost of obtaining the means from outside.
- **Recurrent requests pull tooling.** A reactive request that recurs is a consumer in the sense of the pull rule, as the process of [reactive work](reactive-work.md) states.

The rules derive from [Lean pull](../../references/kanban-and-lean-pull.md) and from the [theory of constraints](../../references/critical-path-and-constraints.md). The decision on [constraint logic](../../adr/enablement-constraint-logic.md) records why a flat maximum was rejected. The steps are given in the [procedure for a tooling request](../../procedures/tooling-request.md).
