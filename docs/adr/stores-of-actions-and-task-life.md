---
tags:
  - decision
status: accepted
created: 2026-11-15
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Stores of actions
  - Life of a task
  - Complexity of a task
  - Charging parent
---
# Stores of actions and life of a task

> [!QUESTION] Goal: in which file does a folder keep its actions, and which fields state the wording, the life, the demand, the parent and the boundaries of a task, so that the records read as forms and as condensed views?

The first records of the author, read as forms, exposed seven defects. Each milestone was a file named by its identifier, so the actions of a folder had no uniform name. The test `done_when` of a group of follow-up actions restated its tasks. A task recorded only its completion, so a dropped task could not be recorded. A task bore a `title` that held paragraphs, links and remarks. Tasks of one stream differ in their demand on the agent, which the stream alone stated. The labels of a former system of tasks overlapped the streams and the items. Steps had no stated boundary with tasks, and the levels of work had no operational criterion.

> [!WARNING] Partly replaced
> The decision on [keyed records, groups of fields and requests](keyed-records-groups-and-requests.md) keys the entries of a store by their identifiers, in place of the field `id`, and groups the dates of the life of a task under `lifecycle`. The decision on [outputs and capital](outputs-and-capital.md) replaces the classes of an asset, and the decision on [milestones and roadmaps](milestones-and-roadmaps.md) retires the command `stages`. The decision on [decisions and events](decisions-and-events.md) replaces the dates of the life of a task by the list `events`, computes the status from the last event, and replaces `cancelled` by `dropped`.

## Decision

- **One store per folder.** A folder keeps its work packages and its loose tasks in one store of actions, `horai:actions@1`, under the file name that the configuration key `actions_file` sets, `TODO.yml` by default, the same in every folder. The central folder keeps its own store in `plan/`. Each item and each task states its identifier in its field `id`. An invalid entry of a store is excluded alone. The types `horai:milestone@1`, `horai:question@1` and `horai:task-list@1` are retired; a deliverable and an iteration keep one file each, named by their identifier; an aim has no record of its own.
- **Acceptance criteria.** The field `done_when` is replaced by an optional list `acceptance_criteria`, each criterion an observable state that can be checked. A work package without the list is done once its tasks are closed.
- **Life of a task.** A task owns the dates of its life: `created`, `started`, `completed`, and `cancelled` with its date and its reason. Its status, open, completed or cancelled, is computed. A cancelled task is closed permanently, and releases the tasks that depend on it. The sessions of work remain in the clock log; `check` reports a `started` later than the first session on the task.
- **Wording.** A task and a step state an `action`, one brief imperative sentence of at most 90 characters, and their `details` in Markdown.
- **Complexity.** A task may state its `complexity`, `low`, `medium` or `high`, in place of `needs_high_energy`. The blocks that hold work of high complexity belong at the hours of high energy, and outside those hours, the selection offers the tasks of high complexity after all the others. The default complexity of a task is the complexity of its activity, which the domain profile declares.
- **Charging parent.** A task names at most one parent, so that its hours count once at each level above it. A task of a work package names that work package; a loose task of an activity of the overhead, such as a planning ritual, names the overhead; any other loose task names no parent. The hours of a task without a parent count only in the buckets of its categories.
  - A work package names, as its parent, the deliverable, the asset or the overhead that it serves. An asset is a capability or a process asset, such as a library or a grading template, and the overhead holds the management outputs, such as the settings of a new plan. A work package that names none of them, such as the follow-up of a conference, names no parent.
  - An asset is a plan record and a root beside the roles: its hours are charged to it, and never attributed to a role. Accounting likewise charges the cost of building an asset to the asset, which it capitalizes, but then transfers that cost to the products by depreciation; `horai` makes no such transfer, as the note on [cost and financial accounting](../references/cost-and-financial-accounting.md) states.
  - The **overhead** is a root beside the roles. The overhead holds the tasks whose final output is a management output, as the decision on [workstreams and effect](workstreams-and-effect.md) states, among which the rituals planning every role at once: the day planning, the week planning, the round planning and the season planning. It receives a reserve and no share. University costing records general support apart from the core activities, and then attributes its costs to them; the overhead is never attributed to the roles, as Cooper and Kaplan urged for the costs of sustaining a facility.
  - Work that produces an intermediate output of one work package is a task of that package, whatever its activity, such as the simulation that produces the data of an article.
  - An intermediate output reused across deliverables, such as a figure used in an article, then in a poster and slides, is produced in the work package of the deliverable that first requires it, and charged there once. The later work packages name it by the target `{id}` in `depends_on`, by the rule on the [intermediate output](tracking-and-planning.md#^intermediate-output), as the decision on [answers, decisions and outputs](answers-decisions-and-outputs.md) states, and charge only their own work on it, as the rule of 100 % of a breakdown structure places each piece of work in one element.
  - An asset is produced by the work packages that name it, and the work packages that use it state it in `depends_on`.
  - The slice of work on a tool that blocks a deliverable is charged as its work package states: to the tool when the work package names the tool as its parent, an asset, and otherwise to the deliverable, the tool then being an intermediate output.
  - An output shared between roles follows the same rules: an intermediate output is charged to the role of the deliverable that first requires it, and an asset to itself, under no role.
  - The field `consumed_by` is retired. A link of contribution that charges no hours is deferred until a deliverable needs one.
- **Boundaries.** A work package is a group of tasks with one budget and a test of done, finished within one iteration of the cycle that commits it, the round by default. Each work package is a milestone toward its parent: one output, built by tasks that each produce a component of it, and a milestone longer than that iteration is cut into several work packages. A task is one action committed for an iteration of a cycle that commits tasks, the week by default, startable without further planning, and done in one block or a few. A step is a check inside one task, one level deep; a step that needs its own date, dependency or selection becomes a task.
- **Forms.** Every field of a schema bears a label and an instruction, and the status of an item is `open` by default, so that Ekphrasis presents each record as a form.

## Constraints that decide the formats

- **One store of actions per folder,** as the rules of the vault of the author require, under one name that any folder repeats.
- **Events where they happen.** A life event of a task happens once and belongs to the task; a session of work happens many times a day, and each start ends the session running on any task, so the sessions remain in one ordered log.
- **A field is read by a rule.** The complexity is read by the check of the blocks and by the selection.
- **Hours are charged once.** A hierarchy with one parent per unit sums the hours of each aim without splitting any hour, as the rule of 100 % of a breakdown structure requires.

## Options weighed

- **A free file name per item, or identity by the file name.** Rejected: the first leaves a folder with several files, and the second forbids a uniform name.
- **A required test of done, with guidance.** Rejected: a group of follow-up actions would restate its tasks.
- **A pause, or an explicit status.** Rejected: a wait and the backlog cover the pause, and a written status could contradict the dates.
- **The sessions on the task.** Rejected: `start` and `stop` would rewrite the files of the projects many times a day.
- **`title` with `description`, or `task` with `details`.** Rejected: a title names a heading, and the key `task` repeats the name of the record.
- **A field of complexity beside `needs_high_energy`.** Rejected: two properties would state one demand on the agent.
- **Labels of the kind of change.** Rejected: the question, the duplicate, the help and the documentation are covered by the question task, the cancellation, the wait and the deliverable types, and no rule reads the others.
- **A time split across parents.** Rejected: the hours of a task would be counted in fractions.
- **A rule by the number of users of an output.** Rejected: the number grows, and each new user would move hours already charged to a past work package.
- **`consumed_by`, the units that a result serves.** Rejected: it charged no hours, and no rule read it.
- **Nested steps.** Rejected: they would rebuild a hierarchy of tasks that escapes the selection and the budgets.

## Consequences

- The loader reads the stores of actions, centrally and under the roots, with the name of the configuration, and the command `stages` appends the work packages of the stages to the store of the folder of their deliverable.
- The fixture plan, and the plan of the author in Geonexus, move their work packages and their task lists into stores.
- This decision replaces the field `done_when`, and the field `needs_high_energy` of the decision on [properties apart from the trigger](properties-apart-from-the-trigger.md).
