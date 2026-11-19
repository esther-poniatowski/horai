---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Work package
  - Exploration
  - Acceptance criteria
  - Definition of done
---
# Work package

> [!QUESTION] Goal: which object carries the budget, the output and the dependencies of a piece of work, at a grain where a roadmap is legible?

A **work package** is a group of tasks with one budget and one stated output, finished within one iteration of the cycle that commits it, the round by default. Each work package advances its parent in the [hierarchy of charging](work-hierarchy.md#^levels), when it names one in `serves`, by one output, built by tasks that each produce a component of it. ^work-package

- **Output.** A work package states its `output`, the result delivered, named as a noun phrase or a state, as the decision on [answers, decisions and outputs](../../adr/answers-decisions-and-outputs.md) states.
- **Acceptance criteria.** The test of done is written before the work starts, as an optional list `acceptance_criteria`, each criterion an observable state that can be checked. When the output is handed to an [external party](external-party.md), one criterion is the acceptance by that party. A work package without the list, such as the follow-up of a conference, is done once its tasks are closed, since a criterion would restate them. ^definition-of-done
- **Overrun.** The **overrun** of a work package is the time logged on it beyond its budget. A work package under a budget may draw on the [cool-down](cycle.md#^cool-down) of its cycle when it overruns, whereas an exploration stops at its appetite. ^overrun
- **Grain.** The open work packages of a deliverable are bounded by the [fit](../processes/capacity-allocation.md#^round-fit) of the work packages to the buckets of the outer side, and by no count of items. The fit runs at each planning of the cycle that allocates on the outer side. The decision on the [fit of work to capacity](../../adr/fit-of-work-to-capacity.md) retires the former count `milestones_open`.
- **Unit of worth.** A work package is the smallest unit whose completion stops a cost of delay or delivers a value. Therefore, the worth of a result is stated, and compared, at the work package and not at the task, as the [selection rule](../processes/task-selection.md#^valuation-key) states.
- **Carried attributes.** The [records of the levels](../../specification/level-records.md) document the attributes of a work package. Among them are its parent, its output, its budget, its predictability, the time consumed, its dependencies and its stage. Where they apply, a work package also carries its [deadline](deadline.md), its rank or its [value](value.md). A committed work package lists in `committed_in` the entries of the plannings that committed it, as the [log of plannings](../processes/plannings.md#^planning-log) states.

## Exploration

An **exploration** is a work package that states a `question` in place of its `output`, and whose budget is an [appetite](appetite.md). The question takes the interrogative form of a question task. A question answered by one action is a question task, and a question that needs several tasks is an exploration. ^exploration

> [!WARNING] Work packages in exploration
> An output presupposes that the result can be named in advance. During exploration this presupposition fails, and the work package states a question, as the [phases](phase.md) state.
