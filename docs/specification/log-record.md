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

The agent marks the start and the stop of its work, and the tool writes one entry for each mark. Starting a task stops the running task. The file of one month, `log/clock/<month>.yml` in the [file layout](file-layout.md), states that month under its key `month` and lists the entries under its key `entries`.

| Field | When it is required | Values |
| --- | --- | --- |
| `at` | always | the date and the hour, recorded by the tool |
| `event` | always | `start` · `stop` |
| `task` | for a `start` | a logical target that names a task, or a work package for work without a task, by the rule on [references](../adr/tracking-and-planning.md#^references); `planning` adds the appointments, as [tracking and planning](../adr/tracking-and-planning.md) decides |
| `recalled` | for a span stated at the close of the day | a mark: the agent stated the span from memory, and the tool did not observe it |

## Time spent

The time spent on a task during a day is computed from the clock entries, and stored nowhere. It measures how long the agent worked on that task, and not what was done: the completion of the task records the work done.

A **session** is the span of work that begins at an entry `start`. The session ends at the next clock entry: a `stop`, or the `start` of another task. While the task runs, the session extends up to the present moment. ^session

At the close of the day, the tool lists the spans of the planned blocks that no clock entry covers, and the tasks still running. The agent assigns each span to a task, which writes a pair of clock entries marked `recalled`, or leaves it untracked.

The computed time spent has three fields:

| Field | When it is required | Values |
| --- | --- | --- |
| `date` | always | a date |
| `task` | always | the logical target that the clock entry names: a task, or a work package for work without a task |
| `duration` | always | the time spent |

When the request of a task holds a `review`, the time of the sessions on the task that start on or after the day on which its wait records the response in `received_on` is time spent verifying delegated output. That time is reported apart. On a task delegated to a [member](../kernel/objects/member.md), the sessions of the user count as *delegating* before the delivery, and as *evaluating* after it. The time of *evaluating* is this time of verification, as the decision on [members and delegation](../adr/members-and-delegation.md) states.

## Planning entry

Each planning held writes one entry in the [log of plannings](../kernel/processes/plannings.md#^planning-log) of its month, `log/plannings/<month>.yml`, as the decision on [plannings across cycles](../adr/plannings-across-cycles.md) states. The entry is keyed by the date of the planning and by the key of its [cycle](../kernel/objects/cycle.md), `day`, `week`, `round` or `season` by default. The cycle enters the key since two plannings of different cycles may fall on one date. The entry takes the form `<date>: {<cycle>: {committed, deferred, delegated, dropped, selections}}`, as the decision on [decisions and events](../adr/decisions-and-events.md) states. An [unscheduled planning](../kernel/processes/plannings.md#^unscheduled-planning) writes its own entry, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states.

| Field | When it is required | Values |
| --- | --- | --- |
| `committed` | when the planning commits a record | the logical targets of the records that the planning commits, endeavors, work packages or tasks |
| `deferred` | when the planning defers a record | the logical targets of the records that wait for a later planning |
| `delegated` | when the planning delegates a record | the logical targets of the records that pass to another performer, whom the event `delegated` of each record names in `to` |
| `dropped` | when the planning drops a record | the logical targets of the records that will not be carried out |
| `continued` | when an unscheduled planning triggered by a [gate](../kernel/objects/milestone.md#^gate) continues an endeavor | the logical targets of the endeavors continued; a decision to pause, to reduce or to drop is an event of the endeavor |
| `selections` | when the agent chooses among the candidates of a bucket that outnumber its free places | one record per bucket, `{bucket, selected, over, reason}`: `bucket`, the key of the bucket; `selected`, the logical targets of the chosen endeavors; `over`, the logical targets of the other candidates; `reason`, the ground of the choice, as the [commitment of endeavors](../kernel/processes/plannings.md#^endeavor-commitment) states |
| `marked` | for a day planning | the logical targets of the tasks marked for the day, at most `daily_marks` of them |
| `main` | optional, for a day planning | the logical target of the marked task that is the main task of the day |

The four lists replace `not_committed` and `not_acknowledged`. Each decision also adds an event to the record that it concerns. The field `in` of that event names the entry of the planning, written `<date>/<cycle>`, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) and the [events](task-record.md#^events) of a task state. The events replace the field `committed_in`. A week of commitment runs from a week planning held to the next one held, as the [state rule](../kernel/objects/commitment-state.md#^state-rule) states. The check reports a last week planning held more than seven days before the current date, since its commitments remain in force until the next week planning. The check carries over from the former review log of the decision on [dates, reviews and recurring tasks](../adr/dates-reviews-and-recurring-tasks.md). A recurring task is always in the state `week`, and no planning commits it.

When a planning defers a task, the planning may set its `proposed_for` or its `ready_from`, and the task remains in its store. The status of an [endeavor](level-records.md#^endeavor) is computed from its events. A commitment of an endeavor holds until the endeavor is paused, dropped or completed. The planning of the cycle that commits endeavors, the season planning by default, commits each endeavor.

The operation *focus* chooses the marks of a day, and the marks commit nothing. The marks belong to the day, so the [day planning](../procedures/day-planning.md) edits no store of actions to record them. `check` reports a day that marks more than `daily_marks` tasks, a marked task that the plan does not hold, and a main task that is not among the marked tasks.

The day planning reads the [digest](../kernel/objects/member.md#^digest) of the events recorded by members since the last day planning, as the decision on [members and delegation](../adr/members-and-delegation.md) states. The day planning lists first the tasks proposed for the day. A candidate enters the week when it passes a test of importance, of date or dependency, and of room. A planning decides a task only once the user has understood it, by its [acknowledgement](../kernel/objects/member.md#^acknowledgement). The tasks that enter the week are listed under `committed` in the entry of the day planning, and the season planning counts them.

The decision on [plannings across cycles](../adr/plannings-across-cycles.md) leaves open, among other questions, two points of this log. The first is the check that compares a log entry with the events of the committed records that name it in `in`, and which of the two prevails. The second is the expiry of a commitment at each cycle, such as a task that a day planning commits into the week. The decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) leaves open four further points. The first is the expiry of the commitments of two cycles that commit the same record. The second concerns the fields of the entry of a cycle that declares the operations *focus* or *acknowledge*. The third concerns the steps of the common policy that an unscheduled planning follows. The fourth is the key of the entry of an unscheduled planning that falls on the date of a scheduled planning of its cycle. The decision on [explicit names](../adr/explicit-names.md) states the fields `marked` and `main` only for the entry of a day planning. The decision on [members and delegation](../adr/members-and-delegation.md) leaves open the time from which the digest of a day planning starts, since this log dates its entries without a time.

## Decision entry

One entry is written at each [checkpoint decision](../procedures/checkpoint-decision.md), and at the completion of each work package.

| Field | Values |
| --- | --- |
| `date` | the date of the decision or of the completion |
| `work_package` | a logical target that names the work package |
| `checkpoint_decision` | `completed` · `drop` · `reduce` · `renew`; `completed` replaces `done`, and `drop` replaces `stop` |
| `ratio` | the time consumed divided by the budget; censored for `drop` and `reduce` |
| `rationale` | required except for `completed`. It states what was obtained, what remains unknown, and why this decision; for `renew`, it names the fact that was unknown when the first budget was set |

## Request entry

Where reactive work is on, one entry is written at each [request triage](../procedures/request-triage.md).

| Field | Values |
| --- | --- |
| `arrived_at` | the date and the hour of arrival, recorded by the tool |
| `party` | the requester |
| `kind` | the kind of the request, from the domain profile |
| `response_mode` | the response mode that applied to the request: `immediate` · `windowed` · `scheduled` |
| `outcome` | `respond` · `convert` · `redirect` · `decline` |
| `responded_at` | the date and the hour of the response, recorded by the tool |
| `duration` | the time spent |
| `interrupted` | a mark, when a block was interrupted |

## Adjustment entry

Where deadlines are on, one entry is written for each adjustment of a [deadline feasibility](../procedures/deadline-feasibility.md): the deadline, the adjustment, and what it displaces.

## Deviation entry

One entry is written when the week planning finds a deviation from a [policy](../kernel/foundations/parameters.md#^parameter-kinds): the policy, the deviation, and the round. The season planning closes each deviation entry, by protecting the policy or by changing it with a recorded reason. A threshold missed at the close of its period also records a deviation, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states. The planning of the cycle that commits endeavors, the season planning by default, answers that deviation by protecting the aim or by revising the threshold in a recorded decision.

The latency of a party is read from the date `sent_on` of each [request](party-record.md) and the date `received_on` of its wait, and needs no entry of its own.

## Indicator entry

The agent records each observed value of an [indicator](../kernel/objects/role-and-aim.md#^indicator) in the log of indicators of its year, `log/indicators/<year>.yml`, of type `horai:indicator-log@1`, as the decisions on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) and on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) state. Three objects declare indicators: a [standing output](level-records.md#^standing-output), a standing deliverable or an asset; an [endeavor](level-records.md#^endeavor), a one-shot deliverable or an endeavor record; and an aim, an entry of the agent settings. The record of a standing output or of an endeavor and the settings of an aim hold no observed value. Each entry takes the form `{on, declared_by, indicator, value}`, whose field `declared_by` replaces the former fields `asset`, `output` and `aim`. The form of the value of `declared_by` follows the bullet "References" of the decision on [explicit names](../adr/explicit-names.md). A work package and a milestone only name indicators in their criteria, so an entry never names them. ^indicator-entry

| Field | When it is required | Values |
| --- | --- | --- |
| `on` | always | the date of the observation |
| `declared_by` | always | the record that declares the indicator: a logical target that names a standing output, a one-shot deliverable or an endeavor record, or `{aim: <key>}` for an aim, whose key is among the `aims` of the [agent settings](agent-settings-record.md#^aims) |
| `indicator` | always | the key of the indicator among the `indicators` of the record named in `declared_by` |
| `value` | always | the value observed, stated by the agent; `horai` computes none |

A threshold on an indicator reads, at the close of each period, the last value recorded in this log, and the review reports the indicators that state no level, as the [agent settings](agent-settings-record.md#^aims) state. When a value crosses the `alert` of an indicator of a standing output, a maintaining task is due at the next planning that reads this log, as the [standing output](level-records.md#^standing-output) states. When an acceptance criterion states an indicator at a level, `{indicator, bound, level}`, the criterion is also read from this log.
