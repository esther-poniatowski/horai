---
tags:
  - decision
status: accepted
created: 2026-11-20
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Decisions and events
  - Acknowledgement
  - Decision of a planning
  - Events of a record
  - Commit
  - Drop
---
# Decisions and events

> [!QUESTION] Goal: which decisions does a planning take on the records that it examines, and how does a record keep the history of those decisions, under one vocabulary?

The records of a plan named similar acts with many terms. An endeavor was admitted, and work was committed. A candidate was refused, a work package stopped, a task cancelled, and an endeavor dropped. A finished task was completed, whereas a finished work package was done. Endeavors and work packages stored a status beside the dates of its changes, whereas a task computed its status from its events. The acknowledgement of a task of a member mixed two questions: whether the user understood the task, and whether the task must be carried out. A review of these terms against the reference frameworks found that each family of terms names one act, and that the distinctions worth keeping are fewer than the terms.

## Decision

- **Acknowledgement.** The **acknowledgement** of a task states whether the user has understood a task authored by another than the user, such as a member. The acknowledgement is the value `as` of the last event `acknowledged` of the task, and is empty while the task has no such event; since 2026-12-29 no task states it as a field. The value is one of two:
  - `understood`: the user has understood the task, which can now be decided;
  - `needs_clarification`: the task returns to its author, who reformulates it, specifies it or explains it.

  Only an understood task can be decided. The acknowledgement no longer states that the task must be carried out: that is a decision.
- **Four decisions.** A planning takes one of four decisions on each candidate that it examines, an endeavor, a work package or a task, whoever its author:
  - **commit**: the record enters the plan, an endeavor for as long as it lasts, and a work package or a task for the iteration of the planning; no date is required;
  - **defer**: the record waits for a later planning; no date is required. A deferred proposal keeps its `proposed_for`, so that each planning of that cycle offers it again until it is committed, delegated or dropped, and the planning may set a new `proposed_for` or a `ready_from`;
  - **delegate**: the record passes to another performer, whom the event `delegated` names in `to`;
  - **drop**: the record will not be carried out.

  A member carries out its tasks without waiting for a decision, as the decision on [members and delegation](members-and-delegation.md) states. For such a task, commit confirms the work, which may already have started, and drop stops it.
- **The verb commit for endeavors, work packages and tasks.** The verb **commit** applies to endeavors, work packages and tasks alike. The operation *admit* is retired: its rules, the cap of a bucket, the order of the candidates and the criteria, apply at the step of commitment of the planning whose cycle commits endeavors, the season by default. The criteria of an aim formerly named `admission` become `commitment_criteria`.
- **The verb drop in place of stop, cancel, refuse and decline.** The verb **drop** replaces stop, cancel, refuse and decline. A dropped record keeps its history. The outcome "stop" of a checkpoint becomes "drop", and the parameter `stop_overruns` becomes `drop_overruns`. The outcomes of the signal of a stalled roadmap are to reconsider, to focus, to pause and to drop.
- **Log of plannings.** The entry of a planning lists its decisions under `committed`, `deferred`, `delegated` and `dropped`, beside `selections`, the choice of the agent among tied candidates. These lists replace `not_committed` and `not_acknowledged`. An unscheduled planning triggered by a gate also lists under `continued` the endeavors that it continues, as the decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) states.
- **Events of a record.** Every endeavor, work package and task keeps a list `events`, and so does every standing output, deliverable or asset, as the decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) states. Each event states `event`, the past participle of its verb, and optionally:
  - `on`, the day of the event, or `at`, its moment with its offset, either of which the user may omit;
  - `by`, its actor;
  - `to`, the performer to whom the event `delegated` passes the record, the user by `user`, a member by `{member: <key>}` or a party by `{party: <key>}`, by the rule on [performers](tracking-and-planning.md#^performers), required on that event;
  - `as`, the value of the event `acknowledged`, `understood` or `needs_clarification`, required on that event;
  - `in`, the entry of the log of plannings that took the decision;
  - `reason`, its justification, which a rule may require, such as the drop of an endeavor;
  - `link`, a record that the event concerns, such as the record that replaces a dropped one.

  The events are `created`, `acknowledged`, `committed`, `started`, `deferred`, `delegated`, `paused`, `reduced`, `dropped`, `completed`, `reopened` and `resumed`, and, for a standing output only, `released` and `retired`. The event `resumed` ends the pause of every record that admits `paused`, as the rule on the [owner of an event](tracking-and-planning.md#^event-owner) states. When the service of a standing output ends, the output is `retired`, whereas `dropped` ends an effort, started or not. A recurring task records `reopened` when its rule of recurrence opens it again after its last event `completed`, as the decision on [tracking and planning](tracking-and-planning.md#^reopened) states.
- **Status computed from the events.** The status of a record is the participle of its last event, such as `created` for an endeavor not yet committed, or `committed` and `started` for an endeavor in progress, and no record stores a status. The cap of a bucket counts the endeavors whose last event is `committed` or `started`. A finished record is `completed`, and the outcome `done` of a checkpoint becomes `completed` as well. The list `events` replaces the field `status`, the field `committed_in`, the date `completed` and the events of the life of a task.

## Constraints that decide the design

- **Understanding comes before deciding.** Getting Things Done clarifies each captured input before it organizes it, as the note on [Getting Things Done and PARA](../references/getting-things-done-and-para.md) states. Its decisions on an actionable item, to do it, delegate it or defer it, are stated from memory and unchecked; that note does not document them yet.
- **One act takes one name.** The criterion of the decision on [explicit names](explicit-names.md) requires that a name, read with its value, states its meaning; several names for one act defeat it.
- **Kanban names the entry into the system its commitment point.** The term fits every record that a planning lets in, whatever its duration (Anderson, stated from memory).
- **A status beside its dates states one fact twice.** The life of a task already computed its status from its events, as the decision on [stores of actions and the life of a task](stores-of-actions-and-task-life.md) states.

## Options weighed

- **Acknowledgement as the acceptance that the task must be carried out.** Replaced by the author: acceptance is a decision, whereas understanding is a separate question with its own answer.
- **Four outcomes of acknowledgement, accept, refuse, defer and delegate.** Rejected by the author: the dimensions of understanding and of decision would be merged again.
- **"Admit" for endeavors beside "commit" for work.** Rejected by the author in favour of one verb.
- **"Do", "delete", "decline" or "cancel" for the decisions.** Rejected: "do" reads as execution, whereas a planning only enters the record in its iteration; "delete" suggests the erasure of a record that is kept; "decline" and "cancel" were merged into "drop".
- **A status field beside the dates.** Rejected by the author: it states one fact twice.
- **"Done" for a finished record.** Rejected: the events are past participles of their verbs, and "completed" is that of "complete".
- **`choices` in place of `selections`.** Rejected by the author, although "selection" also names the rule that picks the next task in a block.

## Consequences

- The decision on [tracking and planning](tracking-and-planning.md) amends this decision in place on 2026-12-29:
  - the fields `to` and `as` of an event, each required on its event;
  - the author, the assignee and the acknowledgement of a task, [computed from its events](tracking-and-planning.md#^performers);
  - the event [`reopened`](tracking-and-planning.md#^reopened) of a recurring task.
- This decision replaces:
  - in the decision on [members and delegation](members-and-delegation.md), the definition of the acknowledgement and the field `acknowledged`;
  - in the decision on [plannings across cycles](plannings-across-cycles.md), the fields `not_committed` and `committed_in`;
  - in the decision on [cycles, horizons and operations](cycles-horizons-and-operations.md), the operation *admit*;
  - in the decisions on [aims and targets](aims-and-targets.md) and on [aims, criteria and thresholds](aims-criteria-and-thresholds.md), the field `admission`;
  - in the decision on [milestones and roadmaps](milestones-and-roadmaps.md), the statuses of an endeavor;
  - in the decision on [stores of actions and the life of a task](stores-of-actions-and-task-life.md), the dates of the life of a task and its status;
  - the outcomes "stop" and `done` of a checkpoint, and the parameter `stop_overruns`.
- The decision on [explicit names](explicit-names.md) records the new names.
- The decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) amends this decision in place: the event `retired`, the events of the standing outputs, and the list `continued` of the planning triggered by a gate.
