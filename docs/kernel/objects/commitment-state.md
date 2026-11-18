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

> [!QUESTION] Goal: how is a recorded task told from a task committed for a planning horizon, and a promise chosen by the agent from a promise fixed from outside?

## States

Each task bears one of three **commitment states**. ^states

| State | Meaning | Entered at |
| --- | --- | --- |
| `backlog` | recorded, with no promise | capture |
| `cycle` | serves a work package selected for the current cycle | [cycle planning](../../procedures/cycle-planning.md) |
| `week` | committed for the current week | [week planning](../../procedures/week-planning.md), or one of the [lateral entries](../processes/planning-horizons.md#^lateral-entries) |

The state of a task is computed from its parent and from the planning that committed it. A week of commitment starts at a week planning held, as the [log of plannings](../processes/planning-horizons.md#^planning-log) records it. A committed task names the entry of the planning that committed it in `committed_by`, such as `committed_by: 2026-11-18/week`. ^state-rule

1. A task is in the state `week` when its `committed_by` names the entry of the last week planning held, or when it recurs. A task admitted at a day planning names the entry of that day planning in `committed_by`. The expiry of that commitment remains open.
2. Otherwise, a task is in the state `cycle` when its parent is selected for the current cycle.
3. Any other task is in the state `backlog`, including a [loose task](work-hierarchy.md#^loose-tasks) that no planning has committed.

- **A week ends at the next week planning.** A task left undone in the state `week` returns to the state `cycle` or `backlog` when the next week planning is held, unless that planning commits it again. A postponed week planning leaves the commitments of the week in force.
- **A recurring task is never promised again.** It stays in the state `week`, and its completion closes it until its rule counts enough periods begun since then; only its cancellation closes it for good.
- **The backlog is hidden by default.** No view displays it outside a planning session, which removes the permanent competition among recorded tasks.
- **Priority is derived.** The order of the tasks of a week follows from the [selection rule](../processes/task-selection.md#^selection-rule), so a priority assigned by hand has meaning only within its parent, as the importance of a task.
- **The task of the day is a mark, not a state.** The [day planning](../../procedures/day-planning.md) marks at most `daily_marks` tasks of the week.

## Origin

Each commitment has one of three **origins**. ^origin

| Origin | Fixed by | Enters through |
| --- | --- | --- |
| `chosen` | the agent, at a planning session | the downward planning |
| `imposed` | an [external party](external-party.md), with a result and a date | the [feasibility test](../processes/imposed-deadlines.md) |
| `request` | the conversion of a reactive request that exceeds a request window | the [triage](../processes/reactive-work.md#^triage), then the feasibility test when the requester fixes a date |

- **A date is not a commitment, unless a party relies on it.** A date is recorded only as a [deadline](deadline.md), on the level that it concerns. A scheduled date is set only by a planning. An author proposes a task for a planning by `proposed_for`, as the [proposal](../processes/planning-horizons.md#^proposal) states.
- **An accepted request is a commitment,** with the date that the response mode of its party fixes or that the agent promised.

## Open questions

The decision on [plannings across horizons](../../adr/plannings-across-horizons.md) leaves two questions of the state rule open:

- when a commitment expires at each horizon, such as a task that a day planning admits into the week;
- which check compares a log entry with the references on the committed records, and which of the two prevails when they differ.
