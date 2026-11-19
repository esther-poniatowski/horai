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
---
# Hierarchy of charging

> [!QUESTION] Goal: under which parent is each task charged, so that its hours count once at each level above it?

## Levels

Work is ordered on six levels, as the decision on the [ratified ontology](../../adr/ratified-ontology.md) states. ^levels

| Level | Object | Parent | Declared in |
| --- | --- | --- | --- |
| Role | a mission evaluated by a party, as defined in the note on [roles and aims](role-and-aim.md#^role) | none | agent settings |
| Aim | a deliverable type bound to a role | the role | agent settings, under `roles` |
| Deliverable | one instance of an aim, yielded to a party | the aim, named by its role and its deliverable type | plan record |
| Asset | a capability or a process asset, such as a library or a grading template | none: a root beside the roles | plan record, `plan/assets/<id>.yml` |
| [Work package](work-package.md) | a group of tasks with one budget and one output, finished within one iteration of the cycle that commits it, the round by default | the deliverable, the asset or the overhead served, or none | store of actions |
| Task | one action, stating its activity and possibly its output | a work package, the overhead, or none | store of actions |

The **overhead** is a root beside the roles. The overhead holds the tasks whose final output is a management output, such as a plan of a week. Among them are the plannings that plan every role at once: the day planning, the week planning, the round planning and the season planning. Each planning is held by a recurring task named `<key>-planning` after the key of its cycle: `day-planning`, `week-planning`, `round-planning` and `season-planning` by default. The overhead receives a [reserve](bucket.md#^reserves) and no share, and its hours are never attributed to the roles. Likewise, the hours of an asset are charged to the asset, and never attributed to a role.

## Parent rule

A task names at most one parent, so that its hours count once at each level above it. A work package or a loose task names its parent in `serves`: a deliverable, an asset or `overhead`. The rules are stated in the decision on [stores of actions and the life of a task](../../adr/stores-of-actions-and-task-life.md). ^parent-rule

- A task of a work package names that work package.
- A loose task of an activity of the overhead, such as a planning, names the overhead.
- Any other loose task names no parent, and its hours count only in the [buckets](bucket.md#^sides) of its categories.

A work package that names no parent holds finite work outside any deliverable, such as the follow-up of a conference.

## Charging of outputs

The parent of a work package decides where the hours of its tasks are charged, whatever the activity of each task. ^charging

- **Intermediate output of one work package.** The work that produces it is a task of that work package, such as the simulation that produces the data of an article.
- **Intermediate output reused across deliverables.** A figure used in an article, then in a poster and slides, is produced and charged once. Its work package is the work package of the deliverable that first requires the figure. The later work packages state it by its key in `depends_on`, and charge only their own work on it.
- **Asset.** An asset is produced by the work packages that name it, and the work packages that use it state it in `depends_on`.
- **Output shared between roles.** An intermediate output is charged to the role of the deliverable that first requires it, and an asset to itself, under no role.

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
- **An idea is not a task.** The ideas file holds the deliverables and the work packages not yet admitted, and the readings not yet committed. The ideas file is reviewed at the planning of the cycle that admits the deliverables, the season planning by default. The ideas file is never archived, since an idea may wait years before it becomes a deliverable. ^ideas-file
- **An uncommitted loose task expires.** The orphan rule counts iterations of the cycle that commits the work packages, the round by default. At each planning of that cycle, a one-off loose task goes to the archive when no planning has committed it for `orphan_iterations` iterations. The rule spares a task that waits on a party, and a task on which another open task depends. Whether the rule spares a task assigned to a [member](member.md), or waiting on one, remains open. ^orphan-rule

## Boundaries of the levels

Two adjacent levels differ by the unit committed at each of them. The boundaries follow the project and the next action of Getting Things Done, the scope and the task of Shape Up, and the work package of a breakdown structure. ^boundaries

- A **work package** is budgeted and finished within one iteration of the cycle that commits it, the round by default. Therefore, the work toward a parent that lasts longer than that iteration is cut into several work packages.
- A **task** is one action, offered by the selection, startable without further planning, and done in one block or a few. A task is committed for an iteration of a cycle that commits tasks, the week by default. When a task needs a plan of its own, the task is a work package.
- A **step** is a check inside one task, never selected, committed or budgeted on its own, and steps hold no steps. When a step needs its own date, dependency or selection, the step becomes a task.

A [deadline](deadline.md) can attach to a deliverable or to a work package. The work that the deadline covers is the remaining work of the levels below it.
