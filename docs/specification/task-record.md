---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Task record
  - Wait record
---
# Task record

> [!QUESTION] Goal: which fields do a task and a wait state, so that the commitment and the order of each task follow from the plan?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

Every task follows one generic schema, as the decision on [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) states. The domain profile binds groups of fields to [activities](../kernel/objects/activity.md), and a task admits the fields of the groups bound to its activity beside the generic fields. A task states a `question` in place of its `action` when it answers a question.

## Parent

A task names at most one parent, so that its hours count once at each level above it, as the decision on [stores of actions and life of a task](../adr/stores-of-actions-and-task-life.md) states:

- a task of a [work package](../kernel/objects/work-package.md) is held by that work package in the store of actions;
- a loose task of an activity of the overhead, such as a planning ritual, states `serves: overhead`;
- any other loose task names no parent, and its hours count only in the buckets of its categories.

The field `serves` is named by the decision on [explicit names](../adr/explicit-names.md). A task of a work package admits no `recurs`. A loose task admits it.

## Fields

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| key | always | authored | the identifier of the task, a slug of the action, fixed at creation and unique in the plan; the tasks of a store, of a work package or of the archive form a mapping keyed by identifier | [keyed records, groups of fields and requests](../adr/keyed-records-groups-and-requests.md) |
| `action` | unless the task states a question | authored | one brief imperative sentence, of at most 90 characters, such as `Create the contact profile of Yusuf Helal` | [task wording](../adr/stores-of-actions-and-task-life.md) |
| `question` | for a task that answers a question | authored | the question, one interrogative sentence ending with a question mark, in place of `action`; such a task does not recur, and its budget is a time box: once the time spent on it reaches the budget, the selection holds it until the agent renews the budget or closes the task | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) |
| `answer` | optional, for a task that states a question | authored | the answer found, in Markdown | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) |
| `activity` | always | authored | an activity of the domain profile; no work package gives a default | [roles, outputs and activities](../adr/roles-outputs-and-activities.md) |
| `output` | optional | authored | the key of an existing output, or a placeholder `{type, name}` for an output to create; without the field, the type of the output follows from the activity. The note that holds an answer or a decision, such as a file of the folder `_decisions/` of the domain, is the output of its task | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md), [output](../kernel/objects/output.md) |
| fields of a group | when a group is bound to the activity | authored | the fields of each group that the domain profile binds to the activity, such as `options`, `chosen` and `rationale` for *deciding*, the options weighed, the option chosen, and why; each optional | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) |
| `direction` | optional | authored | `restores` · `improves`, in place of the default direction of the activity; read on a task whose final output is an asset; `check` reports a task that restores and names a placeholder in its `output` | [task classes and direction](../adr/task-classes-and-direction.md) |
| `details` | optional | authored | the context, the links and the remarks that the action needs, in Markdown, so that condensed views keep the action alone | [task wording](../adr/stores-of-actions-and-task-life.md) |
| `author` | always | authored | the member that recorded the task, or `user` | [members and delegation](../adr/members-and-delegation.md) |
| `assignee` | optional | authored | `user` or a member, the performer who acts on the task next; absent for future work | [members and delegation](../adr/members-and-delegation.md) |
| `acknowledged` | once a planning acknowledges the task | authored | a timestamp with its offset, at which a planning last accepted that the task must be carried out, by the [acknowledgement](../kernel/objects/member.md#^acknowledgement) | [members and delegation](../adr/members-and-delegation.md) |
| final output | always | computed | the deliverable or the asset that the work package of the task names; for the overhead, the output of the work package, or of the loose task, a management output; none for a task without a parent or in a work package without one | [task classes and direction](../adr/task-classes-and-direction.md) |
| task class | always | computed | production for a deliverable · maintenance for an asset when the task restores · capability building for an asset when the task improves · overhead for a management output · none without a final output | [task classes and direction](../adr/task-classes-and-direction.md) |
| class of service | always | computed | `expedite` · `fixed_date` · `standard` · `intangible`, in the sense of Kanban; the test that assigns each class remains open | [classes of service](../adr/classes-of-service.md) |
| `complexity` | optional | authored | `low` · `medium` · `high`: the demand of the task on the agent, the complexity of its activity when absent; outside the hours of high energy, the selection offers the tasks of high complexity last | [complexity](../adr/stores-of-actions-and-task-life.md) |
| `committed_in` | when a planning commits the task | authored | the entries of the [log of plannings](log-record.md) that commit the task, each written `<date>/<cycle>`, as a list such as `[2026-11-18/week]`; absent on a recurring task | [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md), [plannings across cycles](../adr/plannings-across-cycles.md), [state rule](../kernel/objects/commitment-state.md#^state-rule) |
| `proposed_for` | when an author proposes the task to a planning | authored | a date, or the key of a declared cycle, `day` · `week` · `round` · `season` by default, stated by any author, the user or a member; each planning lists first the tasks proposed for its cycle, and a refusal clears the field, as the [log record](log-record.md) states; at the planning of the cycle that commits the work packages, the round by default, a proposed task prompts the creation or the choice of a work package; a member signals an urgent task by `proposed_for` and by its `importance` | [plannings across cycles](../adr/plannings-across-cycles.md), [members and delegation](../adr/members-and-delegation.md) |
| `planning.scheduled` | set only by a planning | authored | a date within the week; once reached, it makes the task urgent within its parent | [plannings across cycles](../adr/plannings-across-cycles.md), [week planning](../procedures/week-planning.md) |
| `state` | always | computed | `backlog` · `round` · `week` by default; each state other than `backlog` is the key of the cycle that commits the record, except for a recurring task, always in the state `week`. A task takes the key of the cycle that commits its parent, `round` by default, while its parent is committed for the current iteration of that cycle | [state rule](../kernel/objects/commitment-state.md#^state-rule) |
| `origin` | when the task enters the plan as an imposed commitment or a converted request | authored | `chosen` · `imposed` · `request`; `chosen` when absent | [origin](../kernel/objects/commitment-state.md#^origin) |
| `budget` | optional | authored | a duration, by which the planning of the cycle that allocates on the inner side, the week by default, fits the tasks of an iteration to its capacity; for a question task, its time box | [week planning](../procedures/week-planning.md) |
| `lifecycle.created` | optional | authored | the event at which the task was recorded, `{at, by}` | [life of a task](../adr/stores-of-actions-and-task-life.md), [members and delegation](../adr/members-and-delegation.md) |
| `lifecycle.started` | when work on the task begins | authored | the event at which work began, `{at, by}`; `check` reports a time later than the first clock entry on the task | [life of a task](../adr/stores-of-actions-and-task-life.md) |
| `lifecycle.completed` | when the task is done | authored | the event of completion, `{at, by}`; for a recurring task, its last completion | [life of a task](../adr/stores-of-actions-and-task-life.md) |
| `lifecycle.cancelled` | when the task is dropped | authored | the event of cancellation, `{at, by}`, with its `reason`, such as a duplicate or a change of plan; a cancelled task is closed for good, and releases the tasks that depend on it | [life of a task](../adr/stores-of-actions-and-task-life.md) |
| `status` | always | computed | `open` · `completed` · `cancelled`, from the events above | [life of a task](../adr/stores-of-actions-and-task-life.md) |
| `recurs` | for a recurring loose task | authored | its rule of recurrence: a default rule, `day` · `week` · `round`, each the key of a declared cycle; a named rule of `recurrences`; a period such as `P2W`, counting days (D), weeks of commitment (W) or months (M); or a count of the iterations of a named cycle, such as two iterations of the round, whose notation is open; the task is always in the state `week`, and is open again once that many days, weeks, months or iterations have begun since its last completion | [recurrence rules](../adr/strategic-review-and-recurrence-rules.md) |
| `depends_on` | for an order | authored | entries `{on, because}`: `on` names a work package or a task of the plan, in any parent, a wait of a store, or an output by its key; `because`, optional, states why; a work package counts as done once closed, and a task once closed; when a wait, or a task that sent a request, counts as done is open, as the section on the [wait](#wait) states | [dependency](../kernel/objects/dependency.md), [keyed records, groups of fields and requests](../adr/keyed-records-groups-and-requests.md), [wait records](../adr/wait-records.md) |
| `coordination.request` | when the task opens an exchange with a party, or delegates work to a member | authored | `party`, then `sent` and `fallback` as the exchange proceeds, and the key of the [wait](#wait) that holds the awaited response, by a field whose name no record fixes; `review`, for delegated work, holds the `test` of the output and the date `accepted`. A request to a member omits `party`, and the `follow_up` of its wait states the expected delivery. The task is offered until `sent`, first within its work package and also in the request windows; it waits until its wait records the response `received`; it is then offered again, and a task with a review is completed once the review accepts the output | [waiting](../kernel/objects/external-party.md#^waiting), [keyed records, groups of fields and requests](../adr/keyed-records-groups-and-requests.md), [wait records](../adr/wait-records.md), [members and delegation](../adr/members-and-delegation.md) |
| `coordination.prepares` | for the preparation of an appointment | authored | the identifier of the appointment that the task prepares, recurring or dated | [calendar record](calendar-record.md) |
| `non_negotiable_since` | optional | authored | the date at which the agent set the mark; at most one record of the plan bears it; `check` reports a second mark, and a mark left on a closed work package or a completed task | [non-negotiable key](../kernel/processes/task-selection.md#^non-negotiable-key) |
| `importance` | optional | authored | `highest` · `high` · `medium` · `low` · `lowest`; the first two make the task important within its parent | [selection rule](../kernel/processes/task-selection.md#^selection-rule) |
| `steps` | optional | authored | the checks within the task, one level deep, each with an `action`, a mark `done`, and optionally `details`; a step that needs its own date, dependency or selection is a task | [boundaries of the levels](../kernel/objects/work-hierarchy.md#^boundaries) |
| `risk` | optional | authored | `level`, `high` · `medium` · `low`, and an optional `reason`; within a quadrant, the higher level comes first, and a task without risk comes between `medium` and `low` | [selection rule](../kernel/processes/task-selection.md#^selection-rule), [keyed records, groups of fields and requests](../adr/keyed-records-groups-and-requests.md) |
| `request_kind` | for a task converted from a request | authored | the kind of the request | [request](../kernel/processes/reactive-work.md#^request) |

## Events and acknowledgement

Each dated event of the life of a task records its time and its actor, as `{at, by}`, where `by` names a member or `user`. The events of a member hold a timestamp with its offset, in the form of ISO 8601, as the clock log does; the events of the user hold a date or a timestamp. The records do not state whether the dates of a request take the same form.

A task of a member awaits a decision when a member recorded an event on it after its last decision. A planning sets the time `acknowledged` when it accepts that the task must be carried out, whoever its assignee, as the [acknowledgement](../kernel/objects/member.md#^acknowledgement) states; a refusal is recorded in the log of plannings. Reading the events of the task decides nothing. A member carries out tasks without waiting for an acknowledgement, under two limits stated by the decision on [members and delegation](../adr/members-and-delegation.md):

- a member changes no commitment and cancels no task of the user;
- a task that a member writes for the user to perform is committed for the user only by a planning, which acknowledges the task when it commits it.

A delegated task keeps its request without `party`. The sessions of the user on the task count as *delegating* before the delivery, and as *evaluating* after it, as the [log record](log-record.md) states. The hours of the member do not consume the capacity of the user, and the charge to the final output of the work package is unchanged. When a question blocks a member, the question is answered in the conversation of the member, or recorded as a question task assigned to the user, on which the task of the member depends.

Deferred work, and work that another performer must do, enters the store of actions when it is recorded. The other tasks of a run stay in the task tool of the harness or in one scratch file of the run. Before ending, the run completes, drops or records each of them, and deletes the file.

## Wait

A wait is a keyed record of a store of actions, under the mapping `waits`, beside the tasks of that store, as the decision on [wait records](../adr/wait-records.md) states. The request of a task opens a wait. A wait opened by no task records an event that the agent did not request, such as a dataset that others will release. A task that needs the response states `depends_on: {on: <key of the wait>}`, so that several tasks depend on one wait and none of them restates it.

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| key | always | authored | the identifier of the wait, unique in the plan | [wait records](../adr/wait-records.md) |
| `expects` | always | authored | the response or the event expected in return | [wait records](../adr/wait-records.md) |
| `follow_up` | optional | authored | the date at which the party is reminded; for a request to a member, the expected delivery | [wait records](../adr/wait-records.md), [members and delegation](../adr/members-and-delegation.md) |
| `received` | once the response arrives | authored | the date at which the response was received | [wait records](../adr/wait-records.md) |
| `party` | for a wait that no request opens | authored | the party from which the event is awaited | [explicit names](../adr/explicit-names.md) |

The decision on [wait records](../adr/wait-records.md) leaves three questions open. The first is when a wait counts as done for the tasks that depend on it. The second is whether the sending task still counts as done for its dependents once the response is received. The third is which planning lists a wait whose `follow_up` date has passed.

## Fields read from the parent

A task of a work package reads from its work package the phase, the planning that committed the work package, the predictability, the deadline, the rank and the worth, which the task does not restate. Within a block, a loose task that is important and urgent precedes the work packages of the block; the other loose tasks follow the ranked work packages, in the order of their quadrant and of their importance. A task bears no date of deadline: a date that a party relies on is recorded on the level that it concerns.

The marks of a day, the tasks marked for it and its main task, are recorded in the [log of plannings](log-record.md), not on the tasks.

## Open questions

The decision on [plannings across cycles](../adr/plannings-across-cycles.md) leaves open the group of fields of a task that holds `proposed_for`, and which planning lists a task proposed for a date. The records fix neither the group of `committed_in` nor the name of the field by which a request names its wait. The decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) leaves open the notation of a rule of recurrence that counts the iterations of a named cycle. The decision on [members and delegation](../adr/members-and-delegation.md) leaves open, among others, whether the actor of the event `created` replaces the field `author`, which tasks a member completes and which it only delivers to the acceptance of the user, and whether the rounds of a request are kept as a list when a check rejects an output. Whether Ekphrasis offers the fields of a group from the value of `activity`, or the schema of a task is generated from the domain profile, remains to be checked, as the decision on [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) states.
