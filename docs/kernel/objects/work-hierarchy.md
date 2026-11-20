---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Hierarchy of charging
  - Hierarchy of work
  - Charging parent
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

Work is ordered on the levels below, as the decisions on the [ratified ontology](../../adr/ratified-ontology.md) and on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md) state. ^levels

| Level | Object | Parent | Declared in |
| --- | --- | --- | --- |
| Role | a mission evaluated by a party, as defined in the note on [roles and aims](role-and-aim.md#^role) | none | agent settings, under `roles` |
| [Capital](output.md#^capital) | the stock of the assets of the agent | none: a root beside the roles | no declaration of its own |
| [Aim](role-and-aim.md#^aim) | an intention with its criteria, on a deliverable type of a role or on a type of asset | the one role listed in its `roles`, or the capital | agent settings, under `aims` |
| Deliverable | one instance of an aim on a deliverable type, yielded to a party | the aim, named in its field `aim` | plan record |
| Asset | an output kept by the agent for its future work, an artifact or an attainment, such as a library or a competence | the aim on its type of asset, named in its field `aim` | plan record, `plan/assets/<id>.yml` |
| [Investment](output.md#^investment) | a bounded effort on one asset, with its acceptance criteria and its roadmap | the asset | plan record, `plan/investments/<id>.yml` |
| [Milestone](milestone.md#^milestone) | a checkable state of an [endeavor](milestone.md#^endeavor), a deliverable or an investment | the endeavor, in the order of its roadmap | the list `milestones` of its parent |
| [Work package](work-package.md) | a group of tasks with one budget and one output or question, aimed at the next milestone of its parent and finished within one iteration of the cycle that commits it, the round by default | the deliverable, the investment, the asset or the overhead served, or none | store of actions |
| Task | one action, stating its activity and possibly its output | a work package, the overhead, a deliverable, an investment, an asset, or none | store of actions |

The **overhead** is a root beside the roles. The overhead holds the tasks whose target output is a management output, such as a plan of a week. Among them are the plannings that plan every role at once: the day planning, the week planning, the round planning and the season planning. Each planning is held by a recurring task named `<key>-planning` after the key of its cycle: `day-planning`, `week-planning`, `round-planning` and `season-planning` by default. The overhead receives a [reserve](bucket.md#^reserves) and no share, and its hours are never attributed to the roles. Likewise, the hours of an asset and of its investments are charged to the asset, and never attributed to a role.

## Chains of charging

The hours of a task are charged up one of two chains, from each level to the level above it, as the decision on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md) states. ^chains

- **Side of a role:** role → aim on a deliverable type → deliverable → (milestone) → work package → task.
- **Side of the capital:** capital → aim on a type of asset → asset → investment → (milestone) → work package → task.

A deliverable is its own target output. An investment is not a target output: the hours of its work packages are charged to its asset. When a work package names an asset in `serves`, such as maintaining work on a tool, its hours join the chain of the capital at that asset. The overhead stands outside both chains.

**Charging through the milestone.** When a work package names a milestone in its field `milestone`, its hours add up under that milestone. Therefore, the milestone reads the time spent reaching it, against its `estimate`. When a work package names no milestone, such as maintaining work on an asset, its hours are charged to its parent directly. The rule is stated in the decision on [milestones and roadmaps](../../adr/milestones-and-roadmaps.md). ^milestone-charge

## Parent rule

A task names at most one parent, so that its hours count once at each level above it. A work package names its parent in `serves`: a deliverable, an investment, an asset or `overhead`. A loose task names a parent only under the rules below. The rules are stated in the decision on [stores of actions and the life of a task](../../adr/stores-of-actions-and-task-life.md). ^parent-rule

- A task of a work package names that work package.
- A loose task of an activity of the overhead, such as a planning, names the overhead.
- A loose task may name a deliverable, an investment or an asset, such as an entry of the [register of debt](activity.md#^fault-and-weakness), as the decision on [workstreams and direction](../../adr/workstreams-and-direction.md) states.
- Any other loose task names no parent, and its hours count only in the [buckets](bucket.md#^sides) of its categories.

A work package that names no parent holds finite work outside any endeavor or asset, such as the follow-up of a conference.

## Charging of outputs

The parent of a work package decides where the hours of its tasks are charged, whatever the activity of each task. ^charging

- **Intermediate output of one work package.** The work that produces it is a task of that work package, such as the simulation that produces the data of an article.
- **Intermediate output reused across deliverables.** A figure used in an article, then in a poster and slides, is produced and charged once. Its work package is the work package of the deliverable that first requires the figure. The later work packages state it by its key in `depends_on`, and charge only their own work on it.
- **Asset.** An asset is produced by the work packages that name it or one of its investments, and the work packages that use it state it in `depends_on`.
- **Output shared between roles.** An intermediate output is charged to the role of the deliverable that first requires it, and an asset to itself, under no role.
- **Ensemble of assets.** Work whose standard belongs to several assets together is charged to the asset that represents their [ensemble](output.md#^ensemble).

## Loose tasks

A **loose task** serves no work package, so that recurring work and loose actions need no invented work package. ^loose-tasks

- **Recurring loose task.** A loose task may state its rule of recurrence in `recurs`. The task opens again once its rule counts the stated number of days, weeks, months or iterations begun since its last completion, as the decision on the [strategic review and the recurrence rules](../../adr/strategic-review-and-recurrence-rules.md) states. The rule takes one of four forms:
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
- **An uncommitted loose task expires.** The orphan rule counts iterations of the cycle that commits the work packages, the round by default. At each planning of that cycle, a one-off loose task goes to the archive when no planning has committed it for `orphan_iterations` iterations. The rule spares a task that waits on a party, and a task on which another open task depends. Whether the rule spares a task assigned to a [member](member.md), or waiting on one, remains open. ^orphan-rule

## Events of a record

Every endeavor, work package and task keeps its history in a list `events`, as the decision on [decisions and events](../../adr/decisions-and-events.md) states. Each event states `event`, the past participle of its verb, and optionally six further fields: ^events

- `on`, the day of the event, or `at`, its moment with its offset; the user may omit both;
- `by`, its actor;
- `in`, the entry of the [log of plannings](../processes/plannings.md#^planning-log) whose planning took the decision;
- `reason`, its justification, which a rule may require, such as the drop of an endeavor;
- `link`, a record that the event concerns, such as the record that replaces a dropped one.

The events are `created`, `acknowledged`, `committed`, `started`, `deferred`, `delegated`, `paused`, `reduced`, `dropped` and `completed`.

- **Status computed.** The status of a record is computed from its last event, and no record stores a status. A finished record is `completed`.
- **Retired fields.** The list `events` replaces the field `status`, the field `committed_in`, the date `completed`, the dates of the life of a task under `lifecycle` and the time `acknowledged`.

## Boundaries of the levels

Two adjacent levels differ by the unit committed at each of them. The boundaries follow the project and the next action of Getting Things Done, the scope and the task of Shape Up, and the work package of a breakdown structure. ^boundaries

- A **work package** is budgeted and finished within one iteration of the cycle that commits it, the round by default. Therefore, the work toward a milestone that lasts longer than that iteration is cut into several work packages.
- A **task** is one action, offered by the selection, startable without further planning, and done in one block or a few. A task is committed for an iteration of a cycle that commits tasks, the week by default. When a task needs a plan of its own, the task is a work package.
- A **step** is a check inside one task, never selected, committed or budgeted on its own, and steps hold no steps. When a step needs its own date, dependency or selection, the step becomes a task.

A [deadline](deadline.md#^deadline-placement) sits on a milestone or on a task, and covers the work that must be completed before that milestone or that task.
