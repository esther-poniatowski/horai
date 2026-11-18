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
| `task` | for `start` | the identifier of a task, of a work package for work without a task, or of an appointment for attending it |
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

The time spent on a task after the response to its request is received, when the request holds a `review`, is time spent verifying delegated output, and is reported apart. On a task delegated to a [member](../kernel/objects/member.md), the sessions of the user count as *delegating* before the delivery, and as *evaluating* after it. The time of *evaluating* is this time of verification, as the decision on [members and delegation](../adr/members-and-delegation.md) states.

## Review entry

One entry is written at each weekly review held. The review starts a week of commitment, which the next review held ends, as the [state rule](../kernel/objects/commitment-state.md#^state-rule) states.

| Field | Values |
| --- | --- |
| `date` | the date on which the review was held; the tasks committed at the review name it in `planning.committed_week` |

The field `planning.committed_week` of a task names a logged review. The check reports a last review held more than seven days before the current date, since its commitments stay in force until the next review.

## Day entry

The [daily planning](../procedures/daily-planning.md) writes one entry for each day that it plans, in the log of days of the month, keyed by the date. The marks of a day belong to the day, so the daily planning edits no store of actions.

| Field | When it is required | Values |
| --- | --- | --- |
| `marked` | always | the identifiers of the tasks marked for the day, at most `daily_marks` of them |
| `main` | optional | the one marked task that is the main task of the day |
| `acknowledged` | optional | a watermark: a time, which acknowledges every event recorded before it on any task |
| *open*: the admitted tasks | when the daily planning admits a task | the identifiers of the tasks recorded after the weekly commitment and admitted into the week; the name of the field is not yet fixed by a record |

`check` reports a day that marks more than `daily_marks` tasks, a marked task that the plan does not hold, and a main task that is not among the marked tasks.

The daily planning reads a digest of the events recorded by members since the last watermark, as the decision on [members and delegation](../adr/members-and-delegation.md) states. The daily planning lists first the candidates for admission: the tasks recorded after the weekly commitment that are important, that hold a date within the week, or on which a task of a member depends. A candidate enters the week when it passes a test of importance, of date or dependency, and of room. Admitting or refusing a candidate acknowledges it. The strategic review counts the admitted tasks. No record states how an admitted task enters the state `week`.

## Decision entry

One entry is written at each [checkpoint decision](../procedures/checkpoint-decision.md), and at the completion of each work package.

| Field | Values |
| --- | --- |
| `date` | the date of the decision or of the completion |
| `milestone` | the identifier of the work package |
| `checkpoint_decision` | `done` · `stop` · `reduce` · `renew` |
| `ratio` | the time consumed divided by the budget; censored for `stop` and `reduce` |
| `rationale` | required except for `done`. It states what was obtained, what remains unknown, and why this decision; for `renew`, it names the fact that was unknown when the first budget was set |

## Request entry

Where reactive work is on, one entry is written at each [request triage](../procedures/request-triage.md).

| Field | Values |
| --- | --- |
| `arrived` | the date and the hour of arrival, recorded by the tool |
| `party` | the requester |
| `kind` | the kind of the request, from the method profile |
| `class` | the response mode of the request: `immediate` · `windowed` · `scheduled` |
| `outcome` | `respond` · `convert` · `redirect` · `decline` |
| `responded` | the date and the hour of the response, recorded by the tool |
| `duration` | the time spent |
| `interrupted` | a mark, when a block was interrupted |

## Adjustment entry

Where deadlines are on, one entry is written for each adjustment of a [deadline feasibility](../procedures/deadline-feasibility.md): the deadline, the adjustment, and what it displaces.

## Deviation entry

One entry is written when the weekly review finds a deviation from a [policy](../kernel/foundations/parameters.md#^parameter-kinds): the policy, the deviation, and the cycle. The strategic review closes each deviation entry, by protecting the policy or by changing it with a recorded reason.

The latency of a party is read from the dates sent and received of the [requests](party-record.md) of the tasks, and needs no entry of its own.
