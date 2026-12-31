---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Commitment state
  - Backlog
  - Origin of a commitment
---
# Commitment state

> [!QUESTION] Goal: how is a recorded task told from a task committed for an iteration of a cycle, and a promise chosen by the agent from a promise fixed from outside?

## States

Each task bears one of three **commitment states** by default. ^states

| State | Meaning | Entered at |
| --- | --- | --- |
| `backlog` | recorded, with no promise | capture |
| `round` | serves a work package committed for the current iteration of the round | [round planning](../../procedures/round-planning.md) |
| `week` | committed for the current week | [week planning](../../procedures/week-planning.md), or one of the [lateral entries](../processes/plannings.md#^lateral-entries) |

The state of a task is computed from its parent and from the planning that committed it. A week of commitment starts at a week planning held, as the [log of plannings](../processes/plannings.md#^planning-log) records it. Each planning that commits a task adds the event `committed` to its [events](work-hierarchy.md#^events), whose field `in` names the entry of that planning, such as `in: 2026-11-18/week`. A state that names a cycle is the key of the cycle that commits the record, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. By default, the former state `cycle` is `round`, and the state `week` keeps its name. ^state-rule

1. A task is in the state `week` when an event `committed` of the task names the entry of the last week planning held, or when it recurs. A task committed at a day planning names the entry of that day planning in its event `committed`. The expiry of that commitment remains open.
2. Otherwise, a task is in the state named after the cycle that commits its parent, `round` by default, when its parent is committed for the current iteration of that cycle.
3. Any other task is in the state `backlog`, including a [loose task](work-hierarchy.md#^loose-tasks) that no planning has committed.

- **A week ends at the next week planning.** A task left undone in the state `week` returns to the state `round` or `backlog` when the next week planning is held, unless that planning commits it again. A postponed week planning leaves the commitments of the week in force.
- **A recurring task is never promised again.** It remains in the state `week`, and its completion closes it until its rule counts enough days, weeks, months or iterations begun since then; only its drop closes it permanently.
- **The backlog is hidden from the views.** No view displays it, which removes the permanent competition among recorded tasks. A planning lists the backlog by the command `horai list`, as the decision on [tracking and planning](../../adr/tracking-and-planning.md#^listing) states.
- **Priority is derived.** The order of the tasks of a week follows from the [selection rule](../processes/task-selection.md#^selection-rule), so a priority assigned by the agent has meaning only within its parent, as the importance of a task.
- **The task of the day is a mark, not a state.** The [day planning](../../procedures/day-planning.md) marks at most `daily_marks` tasks of the week by the operation *focus*, and the marks commit nothing.

## Origin

Each commitment has one of three **origins**. ^origin

| Origin | Fixed by | Enters through |
| --- | --- | --- |
| `chosen` | the agent, at a planning session | the downward planning |
| `imposed` | an [external party](external-party.md), with a result and a date | the [feasibility test](../processes/imposed-deadlines.md) |
| `request` | the conversion of a reactive request that exceeds a request window | the [triage](../processes/reactive-work.md#^triage), then the feasibility test when the requester fixes a date |

- **A date is not a commitment, unless a party relies on it.** A date relied on by a party is recorded as a [deadline](deadline.md#^deadline-placement), on the milestone or the task concerned. A scheduled date, `scheduled_for`, is set only by a planning, and an intended date, `intended_by`, is set by the user for itself, as the [other dates](deadline.md#^other-dates) state. An author proposes a task for a planning by `proposed_for`, as the [proposal](../processes/plannings.md#^proposal) states.
- **An accepted request is a commitment,** with the date that the response mode of its party fixes or that the agent promised.

## Open questions

The decisions on [plannings across cycles](../../adr/plannings-across-cycles.md) and on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) leave three questions of the state rule open:

- when a commitment expires at each cycle, such as a task that a day planning commits into the week;
- when the commitments of two cycles that commit the same record expire;
- which check compares a log entry with the references on the committed records, and which of the two prevails when they differ.
