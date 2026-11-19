---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Level records
  - Deliverable record
  - Asset record
  - Work package record
  - Exploration record
---
# Level records

> [!QUESTION] Goal: which fields do the deliverable, the asset, the work package and the exploration state, so that the roadmap, the budgets, the waits and the deadlines can be computed?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

The roles and the aims sit above these levels, and are declared in the [agent settings](agent-settings-record.md), not in plan records. The deliverables, the assets, the work packages and the tasks are plan records, as the decision on [settings, profiles and records](../adr/settings-and-profiles.md) states. Each unit of work names at most one parent, so that its hours count once at each level above it.

## Deadline, at any level

A deliverable and a work package may each bear one deadline, with the same fields. A deadline is recorded only here, on the level that it concerns.

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `deadline.date` | option imposed deadlines | authored | a date | [deadline](../kernel/objects/deadline.md#^deadline) |
| `deadline.strictness` | with a deadline | authored | `hard` when missing the date loses the result, `soft` when its value only decays | [kinds](../kernel/objects/deadline.md) |
| `deadline.party` | with a deadline | authored | the party that relies on it: a declared party by its identifier, or an occasional one by `{name: ...}` | [promised dates](../kernel/objects/deadline.md#^promised-date) |
| `deadline.work`, `demand`, `buffer`, `slack` | with a deadline | computed | durations | [slack](../kernel/objects/deadline.md#^slack) |
| `deadline.buffer_consumed`, `work_done` | with a deadline | computed | fractions | [consumption](../kernel/objects/deadline.md#^buffer-consumption) |

## Deliverable

A deliverable is one instance of an aim, a final output yielded to an external party, as the decision on [aims and targets](../adr/aims-and-targets.md) states. The deliverable names its role and its deliverable type, which together identify its aim, and takes the typical acceptance criteria of that aim. When the deliverable is handed to a party, one criterion is the acceptance by that party. A deliverable keeps one file, named by its identifier.

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `id` | always | authored | the slug of the title, fixed at creation and unique in the plan; it names the file of the record | — |
| `title` | always | authored | the title, from which the identifier is formed | [file layout](file-layout.md) |
| `role` | always | authored | the identifier of the role that requires the deliverable, among the roles declared in the agent settings | [aims and targets](../adr/aims-and-targets.md), [explicit names](../adr/explicit-names.md) |
| `type` | always | authored | the identifier of a deliverable type of the domain profile, which supplies the defaults below; with the role, it names the aim of the deliverable | [domain profile record](domain-profile-record.md) |
| `phase` | when the deliverable has left its starting phase | authored | `exploration` · `validation` · `delivery`; the starting phase of the type when absent | [phases](../kernel/objects/phase.md#^phases) |
| `stages` | optional | authored | the stages of the deliverable, in place of those of its type, in the form of the domain profile | [domain profile record](domain-profile-record.md) |
| `status` | always | authored | `active` · `awaiting-admission` · `stopped` · `done`; an admission at the planning of the cycle that admits the deliverables, the season planning by default, holds until the deliverable is stopped or done | [admission](../kernel/processes/plannings.md#^admission), [plannings across cycles](../adr/plannings-across-cycles.md), [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) |
| `completed` | once the status is `done` | authored | the date on which the deliverable became done, by which a target counts the deliverables of its aim done within its period | [aims and targets](../adr/aims-and-targets.md), [explicit names](../adr/explicit-names.md) |
| `accountable_to` | option external parties | authored | the identifier of the party to whom the agent answers for the deliverable | [accountability](../kernel/objects/external-party.md) |
| `derived_from` | for a deliverable that presents another | authored | the identifier of the deliverable that it presents, such as the article of a talk, itself derived from none; the two share one place under `active_deliverables_max` | [derived deliverables](../adr/parties-and-derived-deliverables.md) |
| `deadline` | when the deliverable bears one | — | as above | — |

Whether an admitted deliverable also lists the entries that admit it in `committed_in`, beside its `status`, remains open.

## Asset

An asset is a final output that the agent declares independent of any deliverable, by naming it as the parent of its work package, as the decision on [roles, outputs and activities](../adr/roles-outputs-and-activities.md) states. An asset is a capability, which typically performs an activity, such as a tool, a platform or a competence, or a process asset, which typically governs an activity, such as a template or a grading scale. An asset is a root beside the roles: its hours are charged to it, and never attributed to a role, as the decision on [stores of actions and life of a task](../adr/stores-of-actions-and-task-life.md) states.

An asset is a plan record, kept in one file named by its identifier, `plan/assets/<id>.yml`, as the [file layout](file-layout.md) states. Its fields are named by the decision on [explicit names](../adr/explicit-names.md).

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `title` | always | authored | the name of the asset | [explicit names](../adr/explicit-names.md) |
| `type` | always | authored | the type of asset of the domain profile, which the buckets of the outer side read | [roles, outputs and activities](../adr/roles-outputs-and-activities.md), [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `standard` | optional | authored | the standard that the asset meets or is declared to meet; a task restores when it brings the asset back to that standard, and improves when it adds to it | [task classes and direction](../adr/task-classes-and-direction.md), [explicit names](../adr/explicit-names.md) |

## Work package or exploration

A [work package](../kernel/objects/work-package.md) is a group of tasks with one budget and one stated output, finished within one iteration of the cycle that commits it, the round by default: a milestone toward its parent. When the work toward a milestone exceeds that iteration, it is cut into several work packages. An exploration is a work package that states a `question` in place of its `output`, and its budget is an appetite, as the decision on [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) states. A question answered by one action is a question task; a question that needs several tasks is an exploration. The store of actions of its folder keys each work package by its identifier.

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| key | always | authored | the identifier of the work package, a slug fixed at creation and unique in the plan | [keyed records](../adr/keyed-records-groups-and-requests.md) |
| `output` | unless the work package is an exploration | authored | the result that the work package delivers, named as a noun phrase or a state, such as `Draft of the article` | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) |
| `question` | for an exploration | authored | the question that the exploration answers, one interrogative sentence ending with a question mark | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) |
| `serves` | when the work package serves one | authored | the deliverable or the asset that the work package serves, by its identifier, or `overhead`; a work package that names none of them, such as the follow-up of a conference, has no parent | [stores of actions and life of a task](../adr/stores-of-actions-and-task-life.md), [explicit names](../adr/explicit-names.md) |
| `acceptance_criteria` | optional | authored | a list of observable states, each checkable, that judge the work package done, such as the acceptance by a party; without the list, the work package is done once its tasks are closed | [definition of done](../kernel/objects/work-package.md#^definition-of-done) |
| `stage` | for the work package of a stage | authored | the identifier of the stage of its deliverable that the work package holds; the work package is then named `<deliverable>-<stage>` | [request windows and stages](../adr/request-windows-and-stages.md) |
| `predictability` | when a planning commits the work package | authored, or computed by threshold | `routine` · `exploratory` | [classes of predictability](../kernel/objects/appetite.md) |
| `budget` | when a planning commits the work package | authored, or computed from `estimate` | a duration: the estimate of the agent, recorded raw, or the appetite of an exploration | [appetite](../kernel/objects/appetite.md#^appetite), [fit of work to capacity](../adr/fit-of-work-to-capacity.md) |
| `estimate` | optional, for a routine work package | authored | three durations, `optimistic`, `probable` and `pessimistic`, whose PERT value, $(T_{opt} + 4\,T_{prob} + T_{pess})/6$, is the budget of a work package that states none; a stated `budget` prevails | [buffer](../kernel/objects/deadline.md#^buffer) |
| `consumed` | always | computed | a duration: the time spent on the work package and on its tasks, computed from the clock entries | [log record](log-record.md) |
| `remaining` | with a budget | computed | a duration: the budget less the time consumed since the budget was set, and zero once the budget is consumed. The budget was set by the planning that first committed the work package, the earliest entry of its `committed_in`. A decision entry that renewed or reduced the budget sets it again at its date. A work package carried into a new iteration without such a decision keeps counting from the budget set by that first planning, and `check` reports it | [worth key](../kernel/processes/task-selection.md#^valuation-key) |
| `overruns` | always | computed | the number of checkpoints passed | [checkpoint](../kernel/objects/appetite.md#^checkpoint) |
| `depends_on` | option graph of work packages | authored | entries `{on, because}`, as for a [task](task-record.md): `on` names a work package, a task, or an output by its key, such as an intermediate output produced by the work package of another deliverable, or an asset that the work package uses; `because`, optional, states why | [graph of work packages](../kernel/objects/dependency.md#^work-package-graph), [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) |
| `successor_work` | option graph of work packages | computed | a duration | [unblocking](../kernel/objects/dependency.md#^graph-uses) |
| `supplied_by` | option external parties | authored | a party, for an external dependency | [external dependency](../kernel/objects/dependency.md#^external-dependency) |
| `non_negotiable_since` | optional | authored | the date at which the agent set the mark; at most one record of the plan bears it; `check` reports a second mark, and a mark left on a closed work package or a completed task | [non-negotiable key](../kernel/processes/task-selection.md#^non-negotiable-key) |
| `rank` | under an ordinal worth, when selected | authored | an integer that orders the work package within its iteration; the selection orders the tasks of a bucket by it, and the planning of the cycle that allocates on the outer side, the round by default, cuts the work packages of lowest rank within a bucket whose budgets exceed its amount | [scales](../kernel/objects/value.md#^scales), [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `value`, `cost_of_delay` | under a cardinal worth | authored | amounts in the unit of the worth, each with its basis | [quantities](../kernel/objects/value.md#^quantities) |
| `deadline` | when the work package bears one | — | as above | — |
| `status` | always | authored | `open` · `done` · `reduced` · `stopped`; `open` when the work package is created | [checkpoint decision](../procedures/checkpoint-decision.md) |
| `committed_in` | when a planning commits the work package | authored | the entries of the [log of plannings](log-record.md) that commit the work package, each written `<date>/<cycle>`, as a list such as `[2026-11-09/round]` | [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md), [plannings across cycles](../adr/plannings-across-cycles.md) |
| `origin` | when the work package enters the plan as an imposed commitment or a converted request | authored | `chosen` · `imposed` · `request`; `chosen` when absent | [origin](../kernel/objects/commitment-state.md#^origin) |

The final output of a work package is the deliverable or the asset that it names in `serves`, and, for a work package of the overhead, its own output, a management output. A work package without a parent has no final output. An intermediate output reused across deliverables is produced in the work package of the deliverable that first requires it, and charged there once; the later work packages state it in `depends_on`, and charge only their own work on it.

A recorded budget is the estimate of the agent. A rule applies the current median ratio of the class of calibration once, when it reads the budget. The class of calibration of a work package is the type of its output and its predictability, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states.

The preparation of an appointment that expects a deliverable is charged to a work package that names that deliverable. The reserve of its budget is stated in the [calendar record](calendar-record.md).
