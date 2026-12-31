---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Work package
  - Work package that states a question
  - Acceptance criteria
  - Definition of done
---
# Work package

> [!QUESTION] Goal: which object carries the budget, the output or the question, and the dependencies of the work toward the next milestone?

A **work package** is a group of tasks with one budget, aimed at the next [milestone](milestone.md#^milestone) of its parent. The work package names that milestone in its field `milestone`, and is finished within one iteration of the cycle that commits it, the round by default. The criterion of a work package names an output, built by tasks that each produce a component of it, or a question to answer. The rules are stated in the decision on [milestones and roadmaps](../../adr/milestones-and-roadmaps.md). ^work-package

- **Parent.** A work package names its parent in the [hierarchy of charging](work-hierarchy.md#^levels) in `serves`, when it has one. The parent is a deliverable, an [endeavor record](output.md#^endeavor-record), an asset or the overhead. A work package that names a milestone charges its hours [through that milestone](work-hierarchy.md#^milestone-charge).
- **Output.** A work package states its `output`, the result delivered, named as a noun phrase or a state, as the decision on [answers, decisions and outputs](../../adr/answers-decisions-and-outputs.md) states.
- **Acceptance criteria.** The test of done is written before the work starts, as an optional list `acceptance_criteria`, each criterion an observable state that can be checked. When the output is handed to an [external party](external-party.md), one criterion is the acceptance by that party. A work package without the list, such as the follow-up of a conference, is done once its tasks are closed, since a criterion would restate them; the user then records its event `completed`, and `horai check` warns while that event is missing, by the rule on the [status of a record](../../adr/tracking-and-planning.md#^status). ^definition-of-done
- **Overrun.** The **overrun** of a work package is the time logged on it beyond its budget. A work package under a budget may draw on the [cool-down](cycle.md#^cool-down) of its cycle when it overruns, whereas a work package that states a question reaches its checkpoint at its appetite. ^overrun
- **Next milestone only.** A work package is created only for the next milestone of a roadmap, by [rolling-wave planning](milestone.md#^rolling-wave).
- **Grain.** The open work packages of an [endeavor](milestone.md#^endeavor) are bounded by the [fit](../processes/capacity-allocation.md#^round-fit) of the work packages to the buckets of the outer side, and by no count of items. The fit runs at each planning of the cycle that allocates on the outer side. The decision on the [fit of work to capacity](../../adr/fit-of-work-to-capacity.md) retires the former count `milestones_open`.
- **Events.** A work package keeps its history in its list [`events`](work-hierarchy.md#^events), and its status is computed from its last event. Its commitment is the event `committed`, whose field `in` names the entry of the [log of plannings](../processes/plannings.md#^planning-log). A [checkpoint](appetite.md#^checkpoint) that drops or reduces the work package records the event `dropped` or `reduced`.
- **Unit of worth.** A work package is the smallest unit whose completion stops a cost of delay or delivers a value. Therefore, the worth of a result is stated, and compared, at the work package and not at the task, as the [selection rule](../processes/task-selection.md#^valuation-key) states.
- **Carried attributes.** The [records of the levels](../../specification/level-records.md) document the attributes of a work package. Among them are its parent, its milestone, its output, its budget, its predictability, the time consumed and its dependencies. Where they apply, a work package also carries its rank or its [value](value.md). A work package states no [deadline](deadline.md#^deadline-placement), and derives the earliest deadline of its tasks.

## Question in place of an output

When a work package states a `question` in place of its `output`, its budget is an [appetite](appetite.md). A work package states a question when its result cannot be named in advance, such as a spike that precedes a decision. The question takes the interrogative form of a question task. A question answered by one action is a question task, and a question that needs several tasks is a work package that states a question. ^question-work-package
