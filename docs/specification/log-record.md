---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Log record
---
# Log record

> [!QUESTION] Goal: which entries are logged, so that the estimates and the metrics can be computed?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

The clock entries are written by the tool when the agent marks the start or the stop of its work, and the time spent is computed from them. The other entries are authored, and a tool writes their timestamps, as facts that it observes.

## Clock entry

The agent marks the start and the stop of its work, and the tool writes one entry for each mark. Starting a task stops the task under way.

| Field | When it is required | Values |
| --- | --- | --- |
| `at` | always | the date and the hour, recorded by the tool |
| `event` | always | `start` · `stop` |
| `task` | for a `start` | the identifier of a task, of a work package for work without a task, or of an appointment for attending it |
| `recalled` | for a span stated at the close of the day | a mark: the agent stated the span from memory, and the tool did not observe it |

## Time spent

The time spent on a task during a day is computed from the clock entries, and stored nowhere. It measures how long the agent worked on that task, and not what was done: the completion of the task records the work done.

At the close of the day, the tool lists the spans of the planned blocks that no clock entry covers, and the tasks still running. The agent assigns each span to a task, which writes a pair of clock entries marked `recalled`, or leaves it untracked.

The computed time spent has three fields:

| Field | When it is required | Values |
| --- | --- | --- |
| `date` | always | a date |
| `task` | always | the identifier of a task, or of a parent for work without a task |
| `duration` | always | the time spent |

When the request of a task holds a `review`, the time spent on the task after its wait records the response `received` is time spent verifying delegated output. That time is reported apart. On a task delegated to a [member](../kernel/objects/member.md), the sessions of the user count as *delegating* before the delivery, and as *evaluating* after it. The time of *evaluating* is this time of verification, as the decision on [members and delegation](../adr/members-and-delegation.md) states.

## Planning entry

Each planning held writes one entry in the log of plannings of its month, `log/plannings/<month>.yml`, as the decision on [plannings across horizons](../adr/plannings-across-horizons.md) states. The entry is keyed by the date of the planning and by its planning horizon, `day`, `week`, `cycle` or `strategic`. The horizon enters the key since two plannings of different horizons may fall on one date. The form `<date>: {<horizon>: {committed, refused}}` is fixed by the decision on [explicit names](../adr/explicit-names.md).

| Field | When it is required | Values |
| --- | --- | --- |
| `committed` | when the planning commits a record | the identifiers of the records that the planning commits |
| `refused` | when the planning refuses a proposal | the identifiers of the tasks whose proposal the planning refuses |
| `marked` | for a day planning | the identifiers of the tasks marked for the day, at most `daily_marks` of them |
| `main` | optional, for a day planning | the marked task that is the main task of the day |
| `acknowledged` | optional, for a day planning | a watermark: a time, which acknowledges every event recorded before it on any task |

Each committed record names its entry in `committed_by`, as `<date>/<horizon>`, such as `committed_by: 2026-11-18/week`. A week of commitment runs from a week planning held to the next one held, as the [state rule](../kernel/objects/commitment-state.md#^state-rule) states. The check reports a last week planning held more than seven days before the current date, since its commitments stay in force until the next week planning. The check carries over from the former review log of the decision on [dates, reviews and recurring tasks](../adr/dates-reviews-and-recurring-tasks.md). A recurring task is always in the state `week`, and no planning commits it.

A refused proposal is listed under `refused`, and its field `proposed_for` is cleared; the task stays in its store. The `status` of a deliverable remains beside the log, since the admission of a deliverable at the strategic planning holds until the deliverable is stopped or done.

The marks of a day stay marks, not commitments. The marks belong to the day, so the [day planning](../procedures/day-planning.md) edits no store of actions to record them. `check` reports a day that marks more than `daily_marks` tasks, a marked task that the plan does not hold, and a main task that is not among the marked tasks.

The day planning reads a digest of the events recorded by members since the last watermark, as the decision on [members and delegation](../adr/members-and-delegation.md) states. The day planning lists first the tasks proposed for the day. A candidate enters the week when it passes a test of importance, of date or dependency, and of room. Admitting or refusing a candidate acknowledges it. The admitted tasks are listed under `committed` in the entry of the day planning, and the strategic planning counts them.

The decision on [plannings across horizons](../adr/plannings-across-horizons.md) leaves open, among other questions, two points of this log. The first is the check that compares a log entry with the references `committed_by` on the committed records, and which of the two prevails. The second is the expiry of a commitment at each horizon, such as a task that a day planning admits into the week.

## Decision entry

One entry is written at each [checkpoint decision](../procedures/checkpoint-decision.md), and at the completion of each work package.

| Field | Values |
| --- | --- |
| `date` | the date of the decision or of the completion |
| `work_package` | the identifier of the work package |
| `checkpoint_decision` | `done` · `stop` · `reduce` · `renew` |
| `ratio` | the time consumed divided by the budget; censored for `stop` and `reduce` |
| `rationale` | required except for `done`. It states what was obtained, what remains unknown, and why this decision; for `renew`, it names the fact that was unknown when the first budget was set |

## Request entry

Where reactive work is on, one entry is written at each [request triage](../procedures/request-triage.md).

| Field | Values |
| --- | --- |
| `arrived` | the date and the hour of arrival, recorded by the tool |
| `party` | the requester |
| `kind` | the kind of the request, from the domain profile |
| `response_mode` | the response mode that applied to the request: `immediate` · `windowed` · `scheduled` |
| `outcome` | `respond` · `convert` · `redirect` · `decline` |
| `responded` | the date and the hour of the response, recorded by the tool |
| `duration` | the time spent |
| `interrupted` | a mark, when a block was interrupted |

## Adjustment entry

Where deadlines are on, one entry is written for each adjustment of a [deadline feasibility](../procedures/deadline-feasibility.md): the deadline, the adjustment, and what it displaces.

## Deviation entry

One entry is written when the week planning finds a deviation from a [policy](../kernel/foundations/parameters.md#^parameter-kinds): the policy, the deviation, and the cycle. The strategic planning closes each deviation entry, by protecting the policy or by changing it with a recorded reason. A target missed at the close of its period also records a deviation, as the decision on [aims and targets](../adr/aims-and-targets.md) states. The strategic planning answers that deviation by protecting the aim or by revising the target in a recorded decision.

The latency of a party is read from the date `sent` of each [request](party-record.md) and the date `received` of its wait, and needs no entry of its own.
