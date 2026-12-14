---
tags:
  - decision
status: accepted
created: 2026-12-14
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Tracking and planning
  - Division into tracking and planning
---
# Tracking and planning

> [!QUESTION] Goal: how is `horai` divided, so that an agent records its work and its time before it adopts the planning method?

The first [commitment](../kernel/foundations/commitments.md#^c-inventory) separates the inventory of tasks from their commitment: a task is recorded without any promise, and enters a plan only by a [planning](../kernel/processes/plannings.md), a session that decides on the recorded work. The software does not follow this separation. In the current code, a plan without a profile fails `horai check`, and each group of tasks names a stream of that profile. The specification removes the streams, but still requires each task to state an activity of the domain profile.

## Decision

- **Two parts.** The package `horai` holds two subpackages. ^parts
  - `tracking` holds the recorded work, its history, the responses that it awaits, the captured entries and the time spent.
  - `planning` decides which work is committed, for which iteration of a cycle, and under which capacity and aims.
- **One direction.** `planning` imports `tracking`, and `tracking` never imports `planning`. One application layer and the command line sit above both parts, and import both. ^direction
- **Owner of a type of record.** A type of record belongs to `tracking` when it holds recorded work, awaited responses, captured entries or observed time. The declarations of the members and of the parties belong to `tracking` too, since such records name them, and so does the configuration of the tool. Every other type belongs to `planning`, with all its fields. ^record-owner
- **Owner of a field.** On a record of `tracking`, a field belongs to `tracking` when it meets three conditions, and to `planning` otherwise. A planning may still write a field of `tracking`. ^owner
  - an author can state the field without any operation of the planning method, such as a planning, the triage of a request or a test of feasibility;
  - the field is not addressed to such an operation;
  - the field neither allots capacity, as a budget or a response mode does, nor ranks tasks of different parents, as a rank or a worth does.
- **Names of planning objects.** A field of `tracking` may name an object of `planning`, such as an activity, a deliverable or a cycle. `tracking` stores the name as written, and `planning` checks and interprets it. ^names
- **Owner of a computed value.** A computed value belongs to `tracking` when every value that it reads belongs to `tracking`, and to `planning` otherwise. ^computed-owner
- **Activity.** A task may omit its `activity` until the task itself is committed: ^activity
  - a one-off task must state it once a planning commits the task to a week, and the earlier commitment of its work package does not require it;
  - a recurring task must state it as soon as `planning` is in use, since the task always counts as committed to the week;
  - a task of a member follows the same rule, so the member can carry it out before any planning decides on it.
- **Listing the backlog.** The command `horai list` requires a filter, such as a folder, a date or an awaited response. The option `--all` replaces the filter and lists every open task. No view of `planning` displays the backlog. ^listing
- **Two points of extension.** `tracking` declares two interfaces, each with a default, and `planning` supplies a fuller implementation of each: ^extensions
  - **Recurrence** states when a recurring task is open again. The default counts days, calendar weeks and months. `planning` adds the cycles, the named rules and the counts of iterations, and replaces the calendar weeks by the [weeks of commitment](../kernel/objects/commitment-state.md#^state-rule).
  - **Named records** states which record a name designates, and whether that record is completed. The default knows the tasks, the work packages and the waits. `planning` adds its own records, such as the outputs and the appointments.
- **Unresolved names.** When the default cannot resolve a rule of recurrence, the task stays open. When the default cannot resolve a dependency, the dependency counts as not completed. `horai check` reports both as warnings. ^unresolved

## Owner of each field

The table applies these rules to the [specification](../specification/_index.md). ^owners

| Record | Fields of `tracking` | Fields of `planning` |
| --- | --- | --- |
| Configuration of the tool | all | — |
| Team | all | — |
| Party | the key, `name`, `kind`, `relations` | `response_mode` |
| Work package: content | the key, `output`, `question`, `acceptance_criteria`, `events` | `origin` |
| Work package: relations | `serves`, `milestone`, `depends_on`, `supplied_by` | — |
| Work package: capacity and order | — | `predictability`, `budget`, `estimate`, `rank`, `value`, `cost_of_delay`, `non_negotiable_since` |
| Task: content | the key, `action`, `question`, `answer`, `details`, `steps`, `events` | `origin`, `request_kind` |
| Task: kind of work | `activity`, `output`, `trigger`, and the fields of the groups bound to an activity | — |
| Task: performers | `author`, `assignee`, `acknowledgement` | — |
| Task: relations | `serves`, `depends_on`, `coordination.prepares` | — |
| Task: capacity and order | `importance`, `risk`, `complexity` | `budget`, `non_negotiable_since` |
| Task: dates | `ready_from`, `intended_by`, `recurs`, and the `due_by`, `strictness`, `party` and `resource` of its `deadline` | `proposed_for`, `planning.scheduled_for` |
| Task: request | the `party`, `sent_on`, `fallback_by`, the `review` and the key of the wait | — |
| Wait | all | — |
| Inbox, ideas, archive | all | — |
| Clock log | all | — |
| Deliverable, asset, endeavor record, with their roadmaps | — | all |
| Domain profile, agent settings, typical week, calendar | — | all |
| Log of plannings; entries of decisions, deviations, requests, adjustments and indicators | — | all |

The second table applies the rule on the [computed values](#^computed-owner). ^computed-owners

| Object | Values of `tracking` | Values of `planning` |
| --- | --- | --- |
| Member, party | the status of a member | the `latency` of a party, read at a quantile that the agent settings state |
| Work package | the status, `consumed` | `remaining`, `overruns`, `successor_work`, the target output, the derived deadline |
| Task | the status, the [readiness](../kernel/processes/task-selection.md#^readiness) | the target output, the direction, the workstream, the class of service, the `state`, the latest start, the urgency, and every computed field of its deadline |
| Request | — | `expected`, `latest` |
| Time spent | the time per task, per parent and per day, and the time of verification of a delegated output | the hours per bucket and per workstream |

Four placements need a reason:

- **`importance`** orders a task within its parent only, as the decision on [distributed records](distributed-records.md) states, so it ranks no tasks of different parents.
- **`proposed_for`** addresses a task to a planning, so it fails the second condition, although any author may state it.
- **`request_kind` and `origin`** record the result of a triage or of a test of feasibility, so they fail the first condition.
- **`events`** receives the events of both parts. `tracking` owns the list and the operation that appends to it, and `planning` calls that operation. The field `in` of an event names an entry of the log of plannings, by the rule on [names](#^names).

## Constraints that decide the division

- **Early use.** The author must record tasks and time in a vault before the planning is implemented.
- **Recording before the settings are final.** The values of the settings of the author still await a review, so no recorded task may depend on them.
- **Shared records.** The planning reads the tasks, the waits, the parties and the clock log. Therefore, the two parts share one format of records and one reader of files.
- **One application layer.** The command line and the plugin share one application layer, as the decision on the [Python core and the Obsidian plugin](python-core-and-plugin.md) states.

## Options weighed

- **One undivided package.** Rejected for the first two constraints.
- **Two packages in two repositories.** Rejected for the last two constraints: the plugin would call two applications. This option would win if a consumer recorded work without ever planning it, with releases of its own.
- **Two packages released from one repository.** Rejected: each release would coordinate two versions, and no consumer needs the two parts at different rhythms. This option would win if such a consumer appeared.
- **Recording in the lines of the Tasks plugin.** Rejected: the decision on [distributed records](distributed-records.md) already excludes these lines, which carry no parent and no budget.
- **Planning as a set of options of the core.** Rejected: the parts of the core depend on one another, so some combinations of options would be invalid. A selection of tasks, for instance, needs the capacity of the buckets.
- **Every field that names a planning object assigned to `planning`.** Rejected: an author states the activity, the parent and the recurrence of a task when recording it. Moreover, `output`, `recurs` and `acceptance_criteria` would each have two owners, according to the form of their value. The cost of the chosen rule is that `tracking` admits fields that it never interprets.
- **An `activity` required on every task.** Rejected: `tracking` would read the domain profile, and no computation of `tracking` reads the activity.
- **A backlog hidden once the planning is adopted.** Rejected: the same command of `tracking` would answer differently according to the use of `planning`, against the single direction.
- **A complete list by default.** Rejected: a list of every recorded task restores the competition among tasks that the [commitment state](../kernel/objects/commitment-state.md) removes.
- **Other names for the first part.** The word "recording" is rejected, since every file of a plan is a record. The word "inventory" is rejected, since it excludes the clock.

## Consequences

- **First release.** The first release implements `tracking` with the commands `check`, `list`, `capture`, `start`, `stop`, `complete`, `drop`, `report time` and `info`. The commands `complete` and `drop` append an event to a file that the author also edits by hand. Therefore, this release needs a writer that changes only the edited value and keeps the rest of the file.
- **Check of a plan.** The application layer runs the rules of `tracking` on every plan, and adds the rules of `planning` when the plan holds records of `planning`. A plan that holds only records of `tracking` is valid. A defect of a record of `planning` never invalidates a record of `tracking`.
- **Files of `planning` in the first release.** The first release does not read these files. `horai check` names them in a warning, so that a plan that already holds settings passes.
- **Appointments.** The command `start` accepts an appointment in the current code. The command refuses appointments until `planning` supplies them.
- **Close of the day.** The command that records a span from memory belongs to `tracking`, receives the span from its caller, and comes after the first release. The list of the planned blocks that no clock entry covers belongs to `planning`.
- **Commands withdrawn.** The commands `next` and `view week` read the former formats, so they are withdrawn until `planning` is implemented. The command `stages` is withdrawn for good, since the decision on [milestones and roadmaps](milestones-and-roadmaps.md) retires it.
- **Tasks without an activity.** A task without an activity has no direction, so its workstream is *none*, unless the task belongs to the overhead. The weekly report counts its hours there.
- **Two meanings of a division.** The proposed [three layers](three-layer-architecture.md) divide the method between a kernel, a profile and modules. The two parts divide the software. Each part keeps its own domain, files, rules and rendering, in the sense of the [architecture](../internals/architecture.md).

### Amended notes

This decision amends the notes below in place, except the architecture. ^amended

- **Activity of a task.** These notes required an activity on every task:
  - the decisions on [roles, outputs and activities](roles-outputs-and-activities.md) and on [answers, decisions and outputs](answers-decisions-and-outputs.md);
  - the kernel notes on the [activity](../kernel/objects/activity.md) and on the [hierarchy of charging](../kernel/objects/work-hierarchy.md);
  - the [task record](../specification/task-record.md), where every task also had a workstream;
  - the [design overview](../design-overview.md) and the procedure [bootstrap](../procedures/bootstrap.md).
- **Hidden backlog.** The [commitment state](../kernel/objects/commitment-state.md) and the [views](../specification/views.md) admitted a view of the backlog during a planning. The command `horai list` replaces that view.
- **Options of the method.** The [core and its options](../kernel/foundations/core-and-options.md) gain `tracking` as their base. An option no longer decides whether a record may state a field of `tracking`. In particular, the decision on [members and delegation](members-and-delegation.md) and the note on the [member](../kernel/objects/member.md) admitted a team file only under the option Delegation.
- **Readiness.** The decision on [members and delegation](members-and-delegation.md) and the note on the [selection of tasks](../kernel/processes/task-selection.md) stated that the selection computes the readiness of a task. The selection now reads the readiness that `tracking` computes.
- **Structure of the software.** The [architecture](../internals/architecture.md) describes the current code, one package in five layers. The note changes with the code.

## Open questions

- **Place of the planning fields.** On a task and on a work package, the fields of `planning` sit either in one group `planning`, or beside the other fields, admitted by a second schema. The choice depends on whether the forms of [Ekphrasis](https://github.com/esther-poniatowski/ekphrasis) can compose two schemas.
- **Records of outputs.** The deliverables, the assets and the endeavor records belong to `planning`. These records would move to `tracking` if a report on past work, such as the time per output, needed more than their identifiers.
- **Parent outside the plan.** Before the records of outputs exist, the field `serves` of a [loose task](../kernel/objects/work-hierarchy.md#^loose-tasks) may name either an output still to declare, or any note that another tool resolves.
- **Kind of a party.** The [party record](../specification/party-record.md) requires the `kind` of every party. Like the activity of a task, the `kind` could be optional until `planning` reads it.
- **Place of a plan.** Two accepted decisions conflict. The [Python core and the Obsidian plugin](python-core-and-plugin.md) gives a plan a vault of its own. The [distributed records](distributed-records.md) place its records beside the projects.
