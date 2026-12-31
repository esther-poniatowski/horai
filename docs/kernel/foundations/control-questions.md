---
tags:
  - theory
index: "[Foundations](docs/kernel/foundations/_index.md)"
aliases:
  - Control questions
  - Control functions
---
# Control questions

> [!QUESTION] Goal: which questions must any solution of the problem answer, and which mechanism of the kernel answers each?

The [root question](overview.md#^root-question) divides into nine control questions. A system that leaves one of them without a stated rule answers it by default, usually by the order of arrival. ^nine-questions

| Function | Question | Mechanism of the kernel |
| --- | --- | --- |
| Classification | of which kind is this work? | the [role](../objects/role-and-aim.md), the [output class](../objects/output.md) of the [target output](../objects/output.md#^target-output), the [effect](../objects/activity.md#^effect) and the [workstream](../objects/activity.md#^workstream) of a task; [predictability](../objects/appetite.md#^predictability-classes) |
| Commitment of endeavors | which [endeavors](../objects/milestone.md#^endeavor), one-shot deliverables or endeavor records, are active, which start, and which are paused or dropped? | the step of commitment of the [planning](../processes/plannings.md#^endeavor-commitment) whose cycle commits endeavors, the season planning by default, under the cap `active_max` of each bucket of the outer side that states one and the commitment criteria of the aims |
| Allocation | how much capacity does each kind receive? | the [buckets](../objects/bucket.md) and the [allocation of capacity](../processes/capacity-allocation.md) |
| Placement | when, within the week, does each kind receive its allocation? | [blocks and request windows](../objects/cycle.md#^block), under the [availability](../objects/availability.md) of the agent |
| Commitment | which subset is promised, for which iteration of which cycle, and to whom? | [commitment states](../objects/commitment-state.md), the [plannings of the cycles](../processes/plannings.md), [deadlines](../objects/deadline.md) |
| Ordering | which task comes next? | [selection rule](../processes/task-selection.md) |
| Termination | when does a piece of work end? | [appetite and checkpoint](../objects/appetite.md), [control of uncertainty](../processes/uncertainty-control.md), the [signal of a stalled roadmap](../objects/milestone.md#^stall-signal) |
| Coordination | on whom does the work wait, and who waits on it? | [external parties](../objects/external-party.md), [members](../objects/member.md), [coordination](../processes/external-coordination.md), [reactive work](../processes/reactive-work.md) |
| Adaptation | how are the estimates and the policies revised? | [feedback](../processes/feedback.md) |

The task inventory of the [diagnosis](diagnosis.md) answers the first question in part, by tags, and none of the others.

## Order of the answers

The questions are answered in the order of the table, and each answer bounds the next:

- the commitment of endeavors precedes allocation, so that capacity is divided among few endeavors;
- allocation and placement precede ordering, so that tasks are compared only within one bucket and one block;
- commitment precedes ordering, so that the candidates of a selection are few;
- termination is fixed before the work starts, so that it does not depend on the state of mind of the agent at the moment of the overrun.
