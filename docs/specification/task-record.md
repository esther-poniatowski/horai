---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Task record
---
# Task record

> [!QUESTION] Goal: which fields does a task state, so that its commitment and its order follow from the plan?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

Every task follows one generic schema, as the decision on [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) states. The method profile binds groups of fields to [activities](../kernel/objects/activity.md), and a task admits the fields of the groups bound to its activity beside the generic fields. A task states a `question` in place of its `action` when it answers a question.

## Parent

A task names at most one parent, so that its hours count once at each level above it, as the decision on [stores of actions and life of a task](../adr/stores-of-actions-and-task-life.md) states:

- a task of a [work package](../kernel/objects/work-package.md) is held by that work package in the store of actions;
- a loose task of an activity of the overhead, such as a planning ritual, names the overhead;
- any other loose task names no parent, and its hours count only in the buckets of its categories.

The decision on [explicit names](../adr/explicit-names.md) keeps the name `overhead`, but no record fixes the field by which a loose task names the overhead. A task of a work package admits no `recurs`. A loose task admits it.

## Fields

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| key | always | authored | the identifier of the task, a slug of the action, fixed at creation and unique in the plan; the tasks of a store, of a work package or of the archive form a mapping keyed by identifier | [keyed records, groups of fields and requests](../adr/keyed-records-groups-and-requests.md) |
| `action` | unless the task states a question | authored | one brief imperative sentence, of at most 90 characters, such as `Create the contact profile of Yusuf Helal` | [task wording](../adr/stores-of-actions-and-task-life.md) |
| `question` | for a task that answers a question | authored | the question, one interrogative sentence ending with a question mark, in place of `action`; such a task does not recur, and its budget is a time box: once the time spent on it reaches the budget, the selection holds it until the agent renews the budget or closes the task | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) |
| `answer` | optional, for a task that states a question | authored | the answer found, in Markdown | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) |
| `activity` | always | authored | an activity of the method profile; no work package gives a default | [roles, outputs and activities](../adr/roles-outputs-and-activities.md) |
| `output` | optional | authored | the key of an existing output, or a placeholder `{type, name}` for an output to create; without the field, the type of the output follows from the activity. The note that holds an answer or a decision, such as a file of the folder `_decisions/` of the domain, is the output of its task | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md), [output](../kernel/objects/output.md) |
| fields of a group | when a group is bound to the activity | authored | the fields of each group that the method profile binds to the activity, such as `options`, `chosen` and `rationale` for *deciding*, the options weighed, the option chosen, and why; each optional | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) |
| `direction` | optional | authored | `restores` · `improves`, in place of the default direction of the activity; read on a task whose final output is an asset; `check` reports a task that restores and names a placeholder in its `output` | [task classes and direction](../adr/task-classes-and-direction.md) |
| `details` | optional | authored | the context, the links and the remarks that the action needs, in Markdown, so that condensed views keep the action alone | [task wording](../adr/stores-of-actions-and-task-life.md) |
| `author` | always | authored | the member that recorded the task, or `user` | [members and delegation](../adr/members-and-delegation.md) |
| `assignee` | optional | authored | `user` or a member, the performer who acts on the task next; absent for future work | [members and delegation](../adr/members-and-delegation.md) |
| `acknowledged` | once the user acknowledges the task | authored | a timestamp with its offset, at which the user last acknowledged the task, for an acknowledgement made out of the order of the watermark of the day | [members and delegation](../adr/members-and-delegation.md) |
| final output | always | computed | the deliverable or the asset that the work package of the task names; for the overhead, the output of the work package, or of the loose task, a management output; none for a task without a parent or in a work package without one | [task classes and direction](../adr/task-classes-and-direction.md) |
| task class | always | computed | production for a deliverable · maintenance for an asset when the task restores · capability building for an asset when the task improves · overhead for a management output · none without a final output | [task classes and direction](../adr/task-classes-and-direction.md) |
| class of service | always | computed | `expedite` · `fixed_date` · `standard` · `intangible`, in the sense of Kanban; the test that assigns each class remains open | [classes of service](../adr/classes-of-service.md) |
| `complexity` | optional | authored | `low` · `medium` · `high`: the demand of the task on the agent, the complexity of its activity when absent; outside the hours of high energy, the selection offers the tasks of high complexity last | [complexity](../adr/stores-of-actions-and-task-life.md) |
| `planning.committed_week` | when the task is committed for a week | authored | the date of the weekly review that committed the task, as the [review log](log-record.md) records it; absent on a recurring task | [state rule](../kernel/objects/commitment-state.md#^state-rule) |
| `planning.scheduled` | set by the weekly review | authored | a date within the week; once reached, it makes the task urgent within its parent; a member signals urgency by proposing such a date | [weekly review](../procedures/weekly-review.md), [members and delegation](../adr/members-and-delegation.md) |
| `state` | always | computed | `backlog` · `cycle` · `week` | [state rule](../kernel/objects/commitment-state.md#^state-rule) |
| `origin` | when the task enters the plan as an imposed commitment or a converted request | authored | `chosen` · `imposed` · `request`; `chosen` when absent | [origin](../kernel/objects/commitment-state.md#^origin) |
| `budget` | optional | authored | a duration, by which the weekly review fits the tasks of a week to its capacity; for a question task, its time box | [weekly review](../procedures/weekly-review.md) |
| `lifecycle.created` | optional | authored | the event at which the task was recorded, `{at, by}` | [life of a task](../adr/stores-of-actions-and-task-life.md), [members and delegation](../adr/members-and-delegation.md) |
| `lifecycle.started` | when work on the task begins | authored | the event at which work began, `{at, by}`; `check` reports a time later than the first clock entry on the task | [life of a task](../adr/stores-of-actions-and-task-life.md) |
| `lifecycle.completed` | when the task is done | authored | the event of completion, `{at, by}`; for a recurring task, its last completion | [life of a task](../adr/stores-of-actions-and-task-life.md) |
| `lifecycle.cancelled` | when the task is dropped | authored | the event of cancellation, `{at, by}`, with its `reason`, such as a duplicate or a change of plan; a cancelled task is closed for good, and releases the tasks that depend on it | [life of a task](../adr/stores-of-actions-and-task-life.md) |
| `status` | always | computed | `open` · `completed` · `cancelled`, from the events above | [life of a task](../adr/stores-of-actions-and-task-life.md) |
| `recurs` | for a recurring loose task | authored | its rule of recurrence: a default rule, `daily` · `weekly` · `cycle`, a named rule of `recurrences`, or a period such as `P2W` or `P2C`, counting days (D), weeks of commitment (W), months (M) or cycles (C); the task is always in the state `week`, and is open again once that many periods have begun since its last completion | [recurrence rules](../adr/strategic-review-and-recurrence-rules.md) |
| `depends_on` | for an order | authored | entries `{on, because}`: `on` names a work package or a task of the plan, in any parent, or an output by its key; `because`, optional, states why; a work package counts as done once closed, a task once closed or, when its request delegates no review, once the response is received | [dependency](../kernel/objects/dependency.md), [keyed records, groups of fields and requests](../adr/keyed-records-groups-and-requests.md) |
| `coordination.request` | when the task opens an exchange with a party, or delegates work to a member | authored | `party` and `expects`, what is expected in return; then `sent`, `follow_up`, `fallback` and `received`, as the exchange proceeds; `review`, for delegated work, holds the `test` of the output and the date `accepted`. A request to a member omits `party`, and its `follow_up` states the expected delivery. The task is offered until `sent`, first within its work package and also in the request windows; it waits until `received`; it is then offered again, and a task with a review is completed once the review accepts the output | [waiting](../kernel/objects/external-party.md#^waiting), [keyed records, groups of fields and requests](../adr/keyed-records-groups-and-requests.md), [members and delegation](../adr/members-and-delegation.md) |
| `coordination.prepares` | for the preparation of an appointment | authored | the identifier of the appointment that the task prepares, recurring or dated | [calendar record](calendar-record.md) |
| `non_negotiable_since` | optional | authored | the date at which the agent set the mark; at most one record of the plan bears it; `check` reports a second mark, and a mark left on a closed work package or a completed task | [non-negotiable key](../kernel/processes/task-selection.md#^non-negotiable-key) |
| `importance` | optional | authored | `highest` · `high` · `medium` · `low` · `lowest`; the first two make the task important within its parent | [selection rule](../kernel/processes/task-selection.md#^selection-rule) |
| `steps` | optional | authored | the checks within the task, one level deep, each with an `action`, a mark `done`, and optionally `details`; a step that needs its own date, dependency or selection is a task | [boundaries of the levels](../kernel/objects/work-hierarchy.md#^boundaries) |
| `risk` | optional | authored | `level`, `high` · `medium` · `low`, and an optional `reason`; within a quadrant, the higher level comes first, and a task without risk comes between `medium` and `low` | [selection rule](../kernel/processes/task-selection.md#^selection-rule), [keyed records, groups of fields and requests](../adr/keyed-records-groups-and-requests.md) |
| `request_kind` | for a task converted from a request | authored | the kind of the request | [request](../kernel/processes/reactive-work.md#^request) |

## Events and acknowledgement

Each dated event of the life of a task records its time and its actor, as `{at, by}`, where `by` names a member or `user`. The events of a member hold a timestamp with its offset, in the form of ISO 8601, as the clock log does; the events of the user hold a date or a timestamp. The records do not state whether the dates of a request take the same form.

A task needs acknowledgement when a member recorded an event on it after both the time `acknowledged` of the task and the latest watermark `acknowledged` in the [log of days](log-record.md). A member carries out tasks without waiting for an acknowledgement, under two limits stated by the decision on [members and delegation](../adr/members-and-delegation.md):

- a member changes no commitment and cancels no task of the user;
- a task that a member writes for the user to perform is not committed for the user until the user acknowledges it.

A delegated task keeps its request without `party`. The sessions of the user on the task count as *delegating* before the delivery, and as *evaluating* after it, as the [log record](log-record.md) states. The hours of the member do not consume the capacity of the user, and the charge to the final output of the work package is unchanged. When a question blocks a member, the question is answered in the conversation of the member, or recorded as a question task assigned to the user, on which the task of the member depends.

Deferred work, and work that another performer must do, enters the store of actions when it is recorded. The other tasks of a run stay in the task tool of the harness or in one scratch file of the run. Before ending, the run completes, drops or records each of them, and deletes the file.

## Fields read from the parent

The phase, the cycle, the predictability, the deadline, the rank and the worth of a task of a work package are read from its work package, and are not restated on the task. Within a block, a loose task that is important and urgent precedes the work packages of the block; the other loose tasks follow the ranked work packages, in the order of their quadrant and of their importance. A task bears no date of deadline: a date that a party relies on is recorded on the level that it concerns.

The marks of a day, the tasks marked for it and its main task, are recorded in the [log of days](log-record.md), not on the tasks.

## Open questions

The decision on [members and delegation](../adr/members-and-delegation.md) leaves open, among others, whether the actor of the event `created` replaces the field `author`, which tasks a member completes and which it only delivers to the acceptance of the user, and whether the rounds of a request are kept as a list when a check rejects an output. Whether Ekphrasis offers the fields of a group from the value of `activity`, or the schema of a task is generated from the method profile, remains to be checked, as the decision on [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) states.
