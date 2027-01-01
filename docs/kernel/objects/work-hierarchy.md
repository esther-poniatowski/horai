---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Hierarchy of charging
  - Hierarchy of work
  - Charging parent
  - Chains of charging
  - Side of the deliverables
  - Side of the assets
  - Overhead
  - Loose task
  - Orphan task
  - Store of actions
  - Events of a record
  - Status of a record
---
# Hierarchy of charging

> [!QUESTION] Goal: under which parent is each task charged, so that its hours count once at each level above it?

## Levels

Work is ordered on the levels below, as the decisions on the [ratified ontology](../../adr/ratified-ontology.md), on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md) and on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) state. ^levels

| Level | Object | Parent | Declared in |
| --- | --- | --- | --- |
| Role | a mission evaluated by a party, as defined in the note on [roles and aims](role-and-aim.md#^role) | none | agent settings, under `roles` |
| [Capital](output.md#^capital) | the stock of the assets of the agent | none: a root beside the roles | no declaration of its own |
| Type of output | a type of deliverable, listed by a role in `delivers`, or a type of asset, listed by a role in `served_by` | the role that delivers the type, or the capital | domain profile, and the lists of the roles in the agent settings |
| Deliverable | one output of a deliverable type, yielded to a party, [one-shot or standing](output.md#^standing) | its type, named in its field `type`, under the role that delivers that type; the role named in its field `role` when several roles deliver the type | plan record |
| Asset | a standing output kept by the agent for its future work, an artifact or an attainment, such as a library or a competence | its type of asset, named in its field `type`, under the capital | plan record, `plan/assets/<id>.yml` |
| [Endeavor record](output.md#^endeavor-record) | a bounded effort on one standing output, with its acceptance criteria and its roadmap | the standing deliverable or the asset named in its field `serves` | plan record, `plan/endeavors/<id>.yml` |
| [Milestone](milestone.md#^milestone) | a checkable state of an [endeavor](milestone.md#^endeavor), a one-shot deliverable or an endeavor record | the endeavor, in the order of its roadmap | the list `milestones` of its parent |
| [Work package](work-package.md) | a group of tasks with one budget and one output or question, aimed at the next milestone of its parent and finished within one iteration of the cycle that commits it, the round by default | the deliverable, the endeavor record, the asset or the overhead served, or none | store of actions |
| Task | one action, stating its activity once committed, and possibly its output | a work package, the overhead, a deliverable, an endeavor record, an asset, or none | store of actions |

An [aim](role-and-aim.md#^aim) stands outside these levels, since an aim charges no hours. Its criteria read only the outputs that name it in their field `aim`.

The **overhead** is a root beside the roles. The overhead holds the tasks whose target output is a management output, such as a plan of a week. Among them are the plannings that plan every role at once: the day planning, the week planning, the round planning and the season planning. Each planning is held by a recurring task named `<key>-planning` after the key of its cycle: `day-planning`, `week-planning`, `round-planning` and `season-planning` by default. The overhead receives a [reserve](bucket.md#^reserves) and no share, and its hours are never attributed to the roles. Likewise, the hours of an asset and of the endeavors on it are charged to the asset, and never attributed to a role.

## Chains of charging

The hours of a task are charged up one of two chains, from each level to the level above it, as the decisions on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md) and on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) state. Each side holds standing outputs with the endeavors on them, and the side of the deliverables also holds the one-shot deliverables. ^chains

- **Side of the deliverables:** role → type of deliverable → one-shot deliverable → (milestone) → work package → task, or role → type of deliverable → standing deliverable → endeavor record → (milestone) → work package → task. A deliverable whose type several roles deliver names its role in `role`.
- **Side of the assets:** capital → type of asset → asset → endeavor record → (milestone) → work package → task.

A deliverable and an asset are their own target outputs. An endeavor record is not a target output: the hours of its work packages are charged to the standing output named in its `serves`. When a work package names a standing output in `serves`, such as maintaining work on a tool or on the platform of a team, its hours join the chain at that output. The overhead stands outside both chains.

**Charging through the milestone.** When a work package names a milestone in its field `milestone`, its hours add up under that milestone. Therefore, the milestone reads the time spent reaching it, against its `estimate`. When a work package names no milestone, such as maintaining work on a standing output, its hours are charged to its parent directly. The rule is stated in the decision on [milestones and roadmaps](../../adr/milestones-and-roadmaps.md). ^milestone-charge

## Parent rule

A task names at most one parent, so that its hours count once at each level above it. A work package names its parent in `serves`: a deliverable, an endeavor record, an asset or `overhead`. A loose task names a parent only under the rules below. The rules are stated in the decision on [stores of actions and the life of a task](../../adr/stores-of-actions-and-task-life.md). ^parent-rule

- A task of a work package names that work package.
- A loose task of an activity of the overhead, such as a planning, names the overhead.
- A loose task may name a deliverable, an endeavor record or an asset, such as an entry of the [register of debt](activity.md#^fault-and-weakness), as the decision on [workstreams and effect](../../adr/workstreams-and-effect.md) states.
- Any other loose task names no parent, and its hours count only in the [buckets](bucket.md#^sides) of its categories.

A work package that names no parent holds finite work outside any endeavor or standing output, such as the follow-up of a conference.

## Charging of outputs

The parent of a work package decides where the hours of its tasks are charged, whatever the activity of each task. ^charging

- **Intermediate output of one work package.** The work that produces it is a task of that work package, such as the simulation that produces the data of an article.
- **Intermediate output reused across deliverables.** A figure used in an article, then in a poster and slides, is produced and charged once. Its work package is the work package of the deliverable that first requires the figure. The task that creates the figure gives it an identifier in its field `creates`. The later work packages name the figure by the target `{id}` in `depends_on`, and charge only their own work on it.
- **Asset.** An asset is produced by the work packages that name it or one of the endeavors on it, and the work packages that use it state it in `depends_on`.
- **Output shared between roles.** An intermediate output is charged to the role of the deliverable that first requires it, and an asset to itself, under no role.
- **Ensemble of assets.** Work whose standard belongs to several assets together is charged to the asset that represents their [ensemble](output.md#^ensemble).

## Loose tasks

A **loose task** serves no work package, so that recurring work and loose actions need no invented work package. ^loose-tasks

- **Recurring loose task.** A loose task may state its rule of recurrence in `recurs`. The task opens again once its rule counts the stated number of days, weeks, months or iterations begun since its last completion, as the decision on the [strategic review and the recurrence rules](../../adr/strategic-review-and-recurrence-rules.md) states. Then the task records the event `reopened`. The rule takes one of four forms:
  - the key of a declared cycle, `day`, `week` or `round` by default, which replaces the former default rules `daily`, `weekly` and `cycle`, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states;
  - a rule named in the field `recurrences`;
  - a period, such as `P2W`;
  - a count of the iterations of a named cycle, such as two iterations of the round, which replaces the retired designator `C`. The notation of such a count remains open in the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md).
- **One-off loose task.** A loose task that does not recur enters a week only when a planning of a cycle that commits tasks commits it. By default, that planning is a week planning or a day planning, as the [state rule](commitment-state.md#^state-rule) states.
- **Store of actions.** Every folder keeps its work packages, its loose tasks and its waits in one store of actions, under `work_packages`, `tasks` and `waits`, placed beside the files that they touch. The store bears the file name set by the key `actions_file`, `TODO.yml` by default. The central folder keeps its own store in `plan/`. ^store-of-actions

## Capture

The work not yet placed in the hierarchy is held in three files: the inbox, the ideas file and the archive, as the [capture record](../../specification/capture-record.md) states.

- **The inbox is emptied weekly.** The week planning turns each entry of the inbox into a task or into an entry of the ideas file, or discards the entry.
- **An idea is not a task.** The ideas file holds the deliverables and the work packages not yet committed, and the readings not yet committed. The ideas file is reviewed at the planning of the cycle that commits the endeavors, the season planning by default. The ideas file is never archived, since an idea may wait years before it becomes a deliverable. ^ideas-file
- **An uncommitted loose task expires.** The orphan rule counts iterations of the cycle that commits the work packages, the round by default. At each planning of that cycle, a one-off loose task is moved to the archive when no planning has committed it for `orphan_iterations` iterations. The rule spares a task that waits on a party, and a task on which another open task depends. Whether the rule spares a task assigned to a [member](member.md), or waiting on one, remains open. ^orphan-rule

## Events of a record

Every endeavor, standing output, work package and task keeps its history in a list `events`, as the decisions on [decisions and events](../../adr/decisions-and-events.md) and on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) state. Each event states `event`, the past participle of its verb, and optionally eight further fields: ^events

- `on`, the day of the event, or `at`, its moment with its offset; the user may omit both;
- `by`, its actor;
- `to`, the performer who receives the record by the event `delegated`, required on that event: `user`, `{member: <key>}` or `{party: <key>}`;
- `as`, the value of the event `acknowledged`, `understood` or `needs_clarification`, required on that event;
- `in`, the entry of the [log of plannings](../processes/plannings.md#^planning-log) whose planning took the decision;
- `reason`, its justification, which a rule may require, such as the drop of an endeavor;
- `link`, a record that the event concerns, such as the record that replaces a dropped one.

The events are `created`, `acknowledged`, `committed`, `started`, `deferred`, `delegated`, `paused`, `resumed`, `reduced`, `dropped`, `completed`, `reopened`, `released` and `retired`. The events `released` and `retired` apply to a standing output only, as the [events of a standing output](milestone.md#^standing-output-events) state. The event `resumed` ends the pause of every record that admits `paused`, and a paused task is not ready until it is resumed, by the rule on the [owner of an event](../../adr/tracking-and-planning.md#^event-owner). A recurring task records `reopened`, as its [reopening](../../specification/task-record.md#^reopened) states.

- **End of an effort and of an output.** The event `dropped` ends an effort that will not be carried out, started or not, and the event `started` records whether work began. The event `retired` ends a [standing output](output.md#^standing) whose service ends, such as a platform handed over.

- **Status computed.** The status of a record is computed from its last event, an empty list giving the status `created`, by the rule on the [status of a record](../../adr/tracking-and-planning.md#^status), and no record stores a status. A finished endeavor, work package or task is `completed`, and an ended standing output is `retired`.
- **Retired fields.** The list `events` replaces the field `status`, the field `committed_in`, the date `completed`, the dates of the life of a task under `lifecycle` and the time `acknowledged`.

## Boundaries of the levels

Two adjacent levels differ by the unit committed at each of them. The boundaries follow the project and the next action of Getting Things Done, the scope and the task of Shape Up, and the work package of a breakdown structure. ^boundaries

- An **endeavor** is committed, paused or dropped by a planning on its own, and completes with its own acceptance criteria. When a bounded effort fails this test, the effort is a milestone of the endeavor that it advances, by the [test of the endeavor](milestone.md#^boundary-test).
- A **work package** is budgeted and finished within one iteration of the cycle that commits it, the round by default. Therefore, the work toward a milestone that lasts longer than that iteration is cut into several work packages.
- A **task** is one action, offered by the selection, startable without further planning, and done in one block or a few. A task is committed for an iteration of a cycle that commits tasks, the week by default. When a task needs a plan of its own, the task is a work package.
- A **step** is a check inside one task, never selected, committed or budgeted on its own, and steps hold no steps. When a step needs its own date, dependency or selection, the step becomes a task.

A [deadline](deadline.md#^deadline-placement) is placed on a milestone or on a task, and covers the work that must be completed before that milestone or that task.
