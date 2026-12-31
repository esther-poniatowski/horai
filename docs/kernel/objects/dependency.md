---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Dependency
  - Graph of work packages
  - Dependency on an output
---
# Dependency

> [!QUESTION] Goal: on what does a work package depend, at which grain are dependencies declared, and what does their graph compute for one agent?

## Dependencies between work packages

A work package or a task states its dependencies in `depends_on`, as the decisions on [keyed records, groups of fields and requests](../../adr/keyed-records-groups-and-requests.md) and on [answers, decisions and outputs](../../adr/answers-decisions-and-outputs.md) state. Each entry is `{on, because}`: `on` holds a logical target that names a work package, a task, an output or a [wait](external-party.md#^waiting), and `because`, optional, states why. An intermediate output has no record, so `on` names it by the target `{id}`. The task that creates the output states that identifier in its field `creates`, by the rule on the [intermediate output](../../adr/tracking-and-planning.md#^intermediate-output). The **graph of work packages** is the directed acyclic graph of the dependencies between the existing [work packages](work-package.md). Since [rolling-wave planning](milestone.md#^rolling-wave) creates the work packages of the next milestone only, the graph covers the work toward the next milestone of each roadmap. ^work-package-graph

- The graph is small enough to be drawn on one canvas.
- A dependency between two tasks orders them, in one parent or across parents: a task is taken only once its predecessors are completed or dropped, by the rule on [completion for the dependents](../../adr/tracking-and-planning.md#^dependents). A dependency between two tasks does not make their work packages depend on each other.

## What the graph computes for one agent

The critical path method gives the duration of a project whose activities run in parallel. One agent performs its own work in sequence, so the duration of its work is close to the sum of the budgets, plus the external latencies that its own work does not overlap. The graph therefore serves three computations, and not the longest path. ^graph-uses

1. **Precedence.** A work package is a candidate only when the work packages on which it depends are completed or dropped.
2. **Unblocking.** The **successor work** of a work package is the sum of the budgets of the work packages that depend on it, directly or not. Doing first the work package with the largest successor work keeps the most work available, which is the [unblocking key](../processes/task-selection.md#^selection-rule).
3. **Latest dates of external requests.** An external dependency must be requested early enough for its latency to elapse before the work that needs it, as the [feasibility test](../processes/imposed-deadlines.md#^feasibility-test) computes.

## A work package depends on an output

A work package depends on an **output**, such as a dataset or a figure, and not on the tool that generates it. ^artifact-dependency

By this rule, the statement "the work is blocked by the missing tool" names the wrong dependency. The output can be produced manually, by a tool made for the occasion, or obtained from outside. Each of these routes unblocks the work, and reveals the functions required of a durable tool. The rules that follow are stated in the process of [tooling](../processes/tooling.md).

## A work package can depend on an external party

When an [external party](external-party.md) supplies the output of a dependency, the dependency is an **external dependency**. An external dependency differs from the others on one point: its duration is a latency that the agent does not control. ^external-dependency

In the graph of work packages, an external dependency is an edge that bears the expected latency of the party. The rules that follow are stated in the process of [external coordination](../processes/external-coordination.md).
