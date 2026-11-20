---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Level records
  - Deliverable record
  - Asset record
  - Standing output record
  - Work package record
  - Endeavor record
---
# Level records

> [!QUESTION] Goal: which fields do the endeavor, the deliverable, the standing output, the asset, the endeavor record, the roadmap and the work package state, so that the budgets, the waits and the deadlines can be computed?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

The roles and the aims sit above these levels, and are declared in the [agent settings](agent-settings-record.md), not in plan records. The deliverables, the assets, the work packages and the tasks are plan records, as the decision on [settings, profiles and records](../adr/settings-and-profiles.md) states. The endeavor records are plan records too, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states. Each unit of work names at most one parent, so that its hours count once at each level above it.

## Deadline

A deadline sits on a [milestone](#^roadmap) or on a task, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states. A deadline names the party that relies on it, or the resource whose exhaustion fixes it, such as the runway of a founder. Therefore, a date set by the agent for itself is never a deadline. The deadline of an [endeavor](#^endeavor) is the deadline of its last milestone. A work package states no deadline, and derives the earliest deadline of its tasks. When a task prepares an appointment, the task reads the start of the appointment as a derived deadline. The field `deadline` of a milestone or of a [task](task-record.md) states the fields below. ^deadline

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `deadline.due_by` | option imposed deadlines | authored | the date of the deadline, the latest date of the result, formerly `deadline.date` | [deadline](../kernel/objects/deadline.md#^deadline) |
| `deadline.strictness` | with a deadline | authored | `hard` when missing the date loses the result, `soft` when its value only decays | [kinds](../kernel/objects/deadline.md) |
| `deadline.party` | with a deadline set by a party | authored | the party that relies on it, never the agent itself: a declared party by its identifier, or an occasional one by `{name: ...}`; a deadline states `party` or `resource` | [promised dates](../kernel/objects/deadline.md#^promised-date), [dates and urgency](../adr/dates-and-urgency.md) |
| `deadline.resource` | with a deadline set by the exhaustion of a resource | authored | the resource whose exhaustion fixes the date, such as the funds of a founder; the form of its value is fixed by no record | [dates and urgency](../adr/dates-and-urgency.md) |
| `deadline.work`, `demand`, `buffer`, `slack` | with a deadline | computed | durations | [slack](../kernel/objects/deadline.md#^slack) |
| `deadline.buffer_consumed`, `work_done` | with a deadline | computed | fractions | [consumption](../kernel/objects/deadline.md#^buffer-consumption) |

## Endeavor

An **endeavor** is a bounded effort, committed, with acceptance criteria and a [roadmap](#^roadmap) of milestones, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states. An endeavor is a one-shot [deliverable](#^deliverable), whose record fuses the output with its single endeavor, or an [endeavor record](#^endeavor-record) on a standing output. Six rules apply to every endeavor alike: the [commitment](../kernel/processes/plannings.md#^endeavor-commitment), the [cap](../kernel/objects/bucket.md#^cap) of a bucket, the [statuses](../kernel/objects/milestone.md#^computed-status), the milestones, the [signal of a stalled roadmap](../kernel/objects/milestone.md#^stall-signal) and the completion. An endeavor is completed when its acceptance criteria hold. A one-shot deliverable is its own target output, whereas an endeavor record names the standing output to which its hours are charged. ^endeavor

Every endeavor states the fields below, beside the fields of its kind:

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `title` | always | authored | the title of the endeavor | [explicit names](../adr/explicit-names.md) |
| `acceptance_criteria` | always | authored | the acceptance criteria of the endeavor, which take the typical criteria of its aim; the endeavor is completed when they hold; each criterion is a condition that the agent checks, or an indicator at a level, `{indicator, bound, level}`, read from the [log of indicators](log-record.md#^indicator-entry), such as an endeavor on the network reaching 20 active collaborations; `check` rejects the acceptance criteria of an attainment when they are stated conditions only; an indicator named by a criterion is declared on the output that the endeavor serves, or by the endeavor itself, as the [indicators of an endeavor](../kernel/objects/role-and-aim.md#^indicator) state | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md), [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) |
| `indicators` | optional | authored | the indicators declared by the endeavor itself, in the form of the `indicators` of a [standing output](#^standing-output), such as the number of exercises solved in one domain for an endeavor on the competence | [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) |
| `events` | always | authored | the events of the endeavor, in the form of the [events of a task](task-record.md#^events): among them `created`, `committed`, `paused`, `dropped` and `completed`; the drop of an endeavor states its `reason`; a threshold of an aim counts a deliverable at the date `reached_on` of the milestone named by the threshold, and not at its event `completed` | [decisions and events](../adr/decisions-and-events.md) |
| status | always | computed | the status of the endeavor, read from its last event; a commitment at the planning of the cycle that commits endeavors, the season planning by default, holds until the endeavor is paused, dropped or completed; a paused endeavor is offered again at that planning | [decisions and events](../adr/decisions-and-events.md), [statuses](../kernel/objects/milestone.md#^computed-status) |
| `milestones` | from the commitment | authored | the [roadmap](#^roadmap) of the endeavor, its ordered list of milestones; at the commitment, the template of its [type of endeavor](../kernel/objects/milestone.md#^endeavor-type) supplies the milestones, as the [roadmap](#^roadmap) states; an endeavor record without a type states its own milestones | [milestones and roadmaps](../adr/milestones-and-roadmaps.md), [explicit names](../adr/explicit-names.md) |

The deadline of an endeavor is derived, and no field of the record states it. That deadline is the deadline of the last milestone of the endeavor, when that milestone bears one, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states.

An endeavor counts under the cap `active_max` of the bucket of the outer side that holds it: a one-shot deliverable under the bucket of its role, and an endeavor record under the bucket that holds the standing output named in its `serves`. A standing output takes no place.

The status of an endeavor is computed from its events, and the field `status`, the field `committed_in` and the date `completed` are retired, as the decision on [decisions and events](../adr/decisions-and-events.md) states. An endeavor created and awaiting its commitment has the status `created`, formerly `awaiting-admission`. An endeavor committed and under way has the status `committed` or `started`, formerly `active`, and the cap counts it.

## Deliverable

A deliverable is an output yielded to a party under a role, as the decision on [outputs and capital](../adr/outputs-and-capital.md) states, and one instance of an aim. The deliverable is a [target output](../kernel/objects/output.md#^target-output): the hours of the work packages that name it are charged to it. The deliverable names its aim, from which its deliverable type and its role follow. A deliverable keeps one file, named by its identifier. ^deliverable

A deliverable is one-shot or standing, by the value of `completes`, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states:

- a **one-shot deliverable** states the fields of an [endeavor](#^endeavor), whose `title` forms its identifier, and takes the typical acceptance criteria of its aim in its `acceptance_criteria`. When the deliverable is handed to a party, one criterion is the acceptance by that party;
- a **standing deliverable** states its `title`, which forms its identifier, and the fields of a [standing output](#^standing-output). A standing deliverable never completes, and is declared as an asset is: only its endeavors are committed.

Every deliverable states the fields below:

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `id` | always | authored | the slug of the title, fixed at creation and unique in the plan; it names the file of the record | [file layout](file-layout.md) |
| `aim` | always | authored | the identifier of an aim on a deliverable type among the `aims` of the [agent settings](agent-settings-record.md#^aims) | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) |
| role | always | computed | the single role listed by the aim, the parent through which the hours of the deliverable are charged | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) |
| type | always | computed | the deliverable type of the aim, which supplies the template of the roadmap of a one-shot deliverable | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md), [domain profile record](domain-profile-record.md) |
| `completes` | optional | authored | `true` for a one-shot deliverable, `false` for a standing one; it overrides the value `completes` of the deliverable type, since one type, such as `software`, may hold a script and a maintained library; a deliverable never passes from one kind to the other | [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) |
| `accountable_to` | option external parties | authored | the identifier of the party to whom the agent answers for the deliverable | [accountability](../kernel/objects/external-party.md) |
| `derived_from` | for a deliverable that presents or revises another | authored | the identifier of the deliverable presented or revised, such as the article of a talk or the first edition of a book; a deliverable derived from another may itself be a source, so that chains are admitted; the place of a derived deliverable under the cap `active_max` is stated on the [cap](../kernel/objects/bucket.md#^cap) | [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md), [allocation by target output and direction](../adr/allocation-by-target-output-and-direction.md) |

The fields `phase` and `stages` of a deliverable are retired with the phase and the stage, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states.

## Standing output

A **standing output** is a standing deliverable or an asset: an output that never completes, states a standard of indicators and receives maintaining work, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states. Its bounded efforts are [endeavor records](#^endeavor-record), and it takes no place under a cap. ^standing-output

Every standing output states the fields below, beside the fields of its kind:

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `indicators` | always, unless inherited from the type | authored | the indicators of the output, each keyed by its name, `{description, bound, level, per, alert}`; the output merges them with the default `indicators` of its type key by key, stating only the changed fields of an inherited indicator, adding an indicator under a new key, and removing an inherited indicator with the value `null`, by the [default of a type](../kernel/objects/role-and-aim.md#^standard); `description` states the quantity measured, and the optional `bound`, `level` and `per` state the level declared to hold and, where it applies, its period, such as at least one exchange a year with each active contact; `bound` takes the values of the `bound` of a [bucket](../kernel/objects/bucket.md#^bound), `at_least`, `exact` or `at_most`, with the same meaning; the optional `alert`, on an indicator of the standard and with no default, is a value between the expected value and the declared level, such as `{bound: at_least, level: 0.8, alert: 0.9, per: P1Y}` | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md), [explicit names](../adr/explicit-names.md) |
| `events` | always | authored | the events of the output, in the form of the [events of a task](task-record.md#^events), among `created`, `paused`, `resumed`, `released` and `retired` only, as the [events of a standing output](../kernel/objects/milestone.md#^standing-output-events) state; the event `paused` suspends the maintenance of the output until the event `resumed`; the event `released` records the release of an asset; the event `retired` ends a standing output whose service ends, such as a platform handed over or a tool abandoned after use; the planning of the cycle that commits endeavors, the season planning by default, records these four events | [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md), [decisions and events](../adr/decisions-and-events.md) |

The indicators that state a bound and a level form the [standard](../kernel/objects/role-and-aim.md#^standard) of the output. The kernel note on the standard states the rules that read the direction of a task and the `alert` of an indicator against that standard. The record of a standing output declares its indicators and holds no observed value. The agent records each observed value of an indicator of a standing output in the [log of indicators](log-record.md#^indicator-entry), in an entry that names the output in `declared_by`.

## Asset

An asset is an output kept by the agent to serve its future work, as the decision on [outputs and capital](../adr/outputs-and-capital.md) states, and a [standing output](#^standing-output). The stock of the assets of the agent is its **capital**. An asset is an artifact, such as a tool or a template, or an attainment, such as a competence, of the type `domain-competence`, or a network of contacts. The type of the asset, which follows from the aim that the asset names, states that nature in its field `nature`, as the [domain profile record](domain-profile-record.md) states. The output classes capability and process asset are retired. ^asset

The knowledge that the agent keeps of its field is one asset of the type `field-knowledge`, of the nature attainment, as the [knowledge of a field](../kernel/objects/output.md#^knowledge-of-a-field) states. The published works of others remain external resources.

An asset is a target output beside the roles: its hours are charged to it, and never attributed to a role, as the decision on [stores of actions and life of a task](../adr/stores-of-actions-and-task-life.md) states. When the agent hands an asset to a party, such as a tool released as a framework, the record of the asset stays and changes class, by the [release of an asset](../kernel/objects/output.md#^release): from that release, the output is a standing deliverable of a role. The record keeps its identifier and its events, and moves to `plan/deliverables/<id>.yml`. The moved record takes `_schema: horai:deliverable@1`, states `completes: false`, names in `aim` an aim on a type of standing deliverable, and records the event `released`.

An asset is a plan record, kept in one file named by its identifier, `plan/assets/<id>.yml`, as the [file layout](file-layout.md) states. Its fields are named by the decision on [explicit names](../adr/explicit-names.md). An asset states the fields of a [standing output](#^standing-output), and the fields below:

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `title` | always | authored | the name of the asset | [explicit names](../adr/explicit-names.md) |
| `aim` | always | authored | the identifier of an aim on a type of asset among the `aims` of the [agent settings](agent-settings-record.md#^aims) | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) |
| type | always | computed | the type of asset of the aim, among the types of the domain profile; the field `nature` of the type states whether the asset is an artifact or an attainment, and the buckets of the outer side attach to types of asset | [outputs and capital](../adr/outputs-and-capital.md), [allocation by target output and direction](../adr/allocation-by-target-output-and-direction.md) |

Every asset states its standard, since the third test of class of the decision on [outputs and capital](../adr/outputs-and-capital.md) requires one. An aim on a type of asset bears on that type, never on one asset, and is declared in the [agent settings](agent-settings-record.md#^aims).

Work whose standard belongs to several assets together is charged to an asset that represents their [ensemble](../kernel/objects/output.md#^ensemble), such as `tool-suite`.

## Endeavor record

An **endeavor record** is a bounded effort on one standing output, a standing deliverable or an asset, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states. An endeavor on an asset creates an artifact, such as a first version of a tool, or raises an attainment, such as a new domain of competence. The hours of an endeavor record are charged to the standing output named in its `serves`. The endeavor record replaces the record `plan/investments/<id>.yml`. The [endeavor record](../kernel/objects/output.md#^endeavor-record) of the kernel states that the term "investment" is retired. ^endeavor-record

An endeavor record is an [endeavor](#^endeavor). The endeavor record serves the aim named by its standing output, and the commitment criteria of that aim apply to the endeavor, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states.

An endeavor record is a plan record, kept in one file named by its identifier, `plan/endeavors/<id>.yml`, of type `horai:endeavor@1`, as the [file layout](file-layout.md) states. Its work packages name it in their own `serves`. The cycle that commits the work packages commits the work packages of every endeavor, the endeavor records included.

An endeavor record states the fields of an [endeavor](#^endeavor), among them its `acceptance_criteria`, and the fields below:

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `serves` | always | authored | the identifier of the standing deliverable or of the asset on which the endeavor bears, formerly `asset` of an investment; the side of the endeavor follows from it | [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md), [explicit names](../adr/explicit-names.md) |
| `type` | optional | authored | the key of a [type of endeavor](../kernel/objects/milestone.md#^endeavor-type) among the `endeavors` of the type of the standing output named in `serves`, whose template supplies the milestones at the commitment; without it, the endeavor record states its own milestones | [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) |

## Roadmap

A [milestone](../kernel/objects/milestone.md#^milestone) is a checkable state of an [endeavor](#^endeavor), as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. The [roadmap](../kernel/objects/milestone.md#^roadmap) of an endeavor is its ordered list of milestones, the value of its field `milestones`. The type of a one-shot deliverable gives a template of the list in its own field `milestones`. The type of a standing output declares, in `endeavors`, a template for each type of endeavor on its outputs, as the [domain profile record](domain-profile-record.md) states. The instance holds its own list from its commitment. A loop, such as a second round of revision, appends a repeated milestone to the roadmap of the instance. ^roadmap

Each milestone of a roadmap states these fields, named by the decision on [explicit names](../adr/explicit-names.md):

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `id` | always | authored | the key of the milestone within its roadmap; a work package names it in its field `milestone`, and so does a threshold | [milestones and roadmaps](../adr/milestones-and-roadmaps.md) |
| `acceptance_criteria` | always | authored | the state to check, written by the user, formerly `criterion`, in the form of the acceptance criteria of an [endeavor](#^endeavor) | [milestones and roadmaps](../adr/milestones-and-roadmaps.md), [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) |
| `reached_by` | always | authored | `agent` when the work of the agent reaches the milestone, or the key of a party, such as a journal that decides on a submission; a deliverable resolves a kind of party named in the template of its type, such as `journal`, to one of its declared parties of that kind, among the `party_kinds` of the [domain profile](domain-profile-record.md); `check` reports a milestone of a deliverable whose `reached_by` still names a kind, or names a party of another kind than the kind of its template, as the [milestone](../kernel/objects/milestone.md#^milestone) states | [milestones and roadmaps](../adr/milestones-and-roadmaps.md) |
| `deadline` | optional | authored | the deadline of the milestone, with the fields of a [deadline](#^deadline) | [milestones and roadmaps](../adr/milestones-and-roadmaps.md), [dates and urgency](../adr/dates-and-urgency.md) |
| `scheduled_for` | set only by a planning | authored | the date at which a planning places the milestone, read by the urgency of the work and by the report of a missed date | [dates and urgency](../adr/dates-and-urgency.md) |
| `intended_by` | optional | authored | a date set by the user, as a margin before a deadline or as a commitment to oneself; the planning reads it when it places the work, and the adjustments of the test of feasibility of deadlines never read it | [dates and urgency](../adr/dates-and-urgency.md) |
| `predictability` | optional | authored | `routine` · `exploratory`; it overrides the predictability of the type for the work packages that reach the milestone | [milestones and roadmaps](../adr/milestones-and-roadmaps.md) |
| `estimate` | optional | authored | a duration in ISO 8601, such as `PT20H`: the prior estimate of the work that reaches the milestone; the test of feasibility of deadlines counts it in the work that must be done before each deadline | [milestones and roadmaps](../adr/milestones-and-roadmaps.md) |
| `decides` | optional | authored | the decisions put to the planning when the milestone is reached, among `continue` · `pause` · `reduce` · `drop`, such as `[continue, drop]` for a prototype; the field marks a [gate](../kernel/objects/milestone.md#^gate), and `check` rejects any other value | [milestones and roadmaps](../adr/milestones-and-roadmaps.md), [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md), [explicit names](../adr/explicit-names.md) |
| `reached_on` | once the acceptance criteria hold | authored | the date at which the acceptance criteria hold, empty until then, formerly `reached` | [milestones and roadmaps](../adr/milestones-and-roadmaps.md) |

The roadmap is planned by [rolling waves](../kernel/objects/milestone.md#^rolling-wave): work packages exist only for its next milestone, and the roadmap lists the later milestones with prior estimates of the work that reaches them, in their field `estimate`. The [signal of a stalled roadmap](../kernel/objects/milestone.md#^stall-signal) reads the dates `reached_on`. A [wait](task-record.md#^wait) is open while a party must reach the next milestone.

When a work package names a milestone, its hours add up under that milestone, so that the milestone reads the time spent reaching it against its `estimate`. When a work package names no milestone, such as maintaining work on a standing output, the work package charges its parent directly, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states.

## Work package

A [work package](../kernel/objects/work-package.md) is a set of tasks with one budget, finished within one iteration of the cycle that commits it, the round by default. The work package of an endeavor aims at the next milestone of its roadmap, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. When the work toward a milestone exceeds that iteration, it is cut into several work packages. A work package states an `output`, or a `question` to answer, and a work package that states a question takes an appetite as its budget. A question answered by one action is a question task, as the decision on [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) states. The store of actions of its folder keys each work package by its identifier.

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| key | always | authored | the identifier of the work package, a slug fixed at creation and unique in the plan | [keyed records](../adr/keyed-records-groups-and-requests.md) |
| `output` | unless the work package states a question | authored | the result that the work package delivers, named as a noun phrase or a state, such as `Draft of the article` | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) |
| `question` | in place of `output`, for a work package that states a question | authored | the question that the work package answers, one interrogative sentence ending with a question mark | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md), [milestones and roadmaps](../adr/milestones-and-roadmaps.md) |
| `serves` | when the work package serves one | authored | the deliverable, the endeavor record or the asset that the work package serves, by its identifier, or `overhead`; a work package that names none of them, such as the follow-up of a conference, has no parent | [stores of actions and life of a task](../adr/stores-of-actions-and-task-life.md), [explicit names](../adr/explicit-names.md) |
| `milestone` | for a work package of an endeavor | authored | the `id` of the next milestone of the roadmap of its parent, the milestone aimed at by the work package | [milestones and roadmaps](../adr/milestones-and-roadmaps.md), [explicit names](../adr/explicit-names.md) |
| `acceptance_criteria` | optional | authored | a list of observable states, each checkable, that judge the work package completed, such as the acceptance by a party; each criterion takes the form of the acceptance criteria of an [endeavor](#^endeavor); without the list, the work package is completed once its tasks are closed | [definition of done](../kernel/objects/work-package.md#^definition-of-done) |
| `predictability` | when a planning commits the work package | authored, or assigned by calibration | `routine` · `exploratory`; when absent, the `predictability` of the milestone named in `milestone`, and otherwise the predictability of the type; under the option of calibration, the work package is `exploratory` when the dispersion of the logarithm of the ratios of its class of calibration exceeds the parameter `variance_threshold` | [classes of predictability](../kernel/objects/appetite.md), [milestones and roadmaps](../adr/milestones-and-roadmaps.md) |
| `budget` | when a planning commits the work package | authored, or computed from `estimate` | a duration: the estimate of the agent, recorded raw, or an appetite; a work package that states a question takes an appetite | [appetite](../kernel/objects/appetite.md#^appetite), [fit of work to capacity](../adr/fit-of-work-to-capacity.md) |
| `estimate` | optional, for a routine work package | authored | three durations, `optimistic`, `probable` and `pessimistic`, whose PERT value, $(T_{opt} + 4\,T_{prob} + T_{pess})/6$, is the budget of a work package that states none; a stated `budget` prevails | [buffer](../kernel/objects/deadline.md#^buffer) |
| `consumed` | always | computed | a duration: the time spent on the work package and on its tasks, computed from the clock entries | [log record](log-record.md) |
| `remaining` | with a budget | computed | a duration: the budget less the time consumed since the budget was set, and zero once the budget is consumed. The budget was set by the planning that first committed the work package, named in `in` by its earliest event `committed`. A decision entry that renewed or reduced the budget sets it again at its date. A work package carried into a new iteration without such a decision keeps counting from the budget set by that first planning, and `check` reports it | [worth key](../kernel/processes/task-selection.md#^valuation-key) |
| `overruns` | always | computed | the number of checkpoints passed | [checkpoint](../kernel/objects/appetite.md#^checkpoint) |
| `depends_on` | option graph of work packages | authored | entries `{on, because}`, as for a [task](task-record.md): `on` names a work package, a task, or an output by its key, such as an intermediate output produced by the work package of another deliverable, or an asset that the work package uses; `because`, optional, states why | [graph of work packages](../kernel/objects/dependency.md#^work-package-graph), [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) |
| `successor_work` | option graph of work packages | computed | a duration | [unblocking](../kernel/objects/dependency.md#^graph-uses) |
| `supplied_by` | option external parties | authored | a party, for an external dependency | [external dependency](../kernel/objects/dependency.md#^external-dependency) |
| `non_negotiable_since` | optional | authored | the date at which the agent set the mark; at most one record of the plan bears it; `check` reports a second mark, and a mark left on a closed work package or a completed task | [non-negotiable key](../kernel/processes/task-selection.md#^non-negotiable-key) |
| `rank` | under an ordinal worth, when selected | authored | an integer that orders the work package within its iteration; the selection orders the tasks of a bucket by it, and the planning of the cycle that allocates on the outer side, the round by default, cuts the work packages of lowest rank within a bucket whose budgets exceed its amount | [scales](../kernel/objects/value.md#^scales), [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `value`, `cost_of_delay` | under a cardinal worth | authored | amounts in the unit of the worth, each with its basis | [quantities](../kernel/objects/value.md#^quantities) |
| `events` | always | authored | the events of the work package, in the form of the [events of a task](task-record.md#^events): among them `created`, `committed`, `deferred`, `reduced`, `dropped` and `completed`; each commitment names its entry of the [log of plannings](log-record.md) in `in` | [decisions and events](../adr/decisions-and-events.md), [checkpoint decision](../procedures/checkpoint-decision.md) |
| status | always | computed | the status of the work package, read from its last event; it replaces the field `status`, formerly `open` · `done` · `reduced` · `stopped`, and the field `committed_in` | [decisions and events](../adr/decisions-and-events.md) |
| `origin` | when the work package enters the plan as an imposed commitment or a converted request | authored | `chosen` · `imposed` · `request`; `chosen` when absent | [origin](../kernel/objects/commitment-state.md#^origin) |

The field `stage` of a work package is retired with the stage, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. The exploration is retired as an object of its own, since an exploration is a work package that states a question.

The [target output](../kernel/objects/output.md#^target-output) of a work package is the deliverable or the asset that it names in `serves`. For a work package that names an endeavor record, the target output is the standing output that the endeavor names in its own `serves`. For a work package of the overhead, the target output is its own output, a management output. A work package without a parent has no target output. An intermediate output reused across deliverables is produced in the work package of the deliverable that first requires it, and charged there once; the later work packages state it in `depends_on`, and charge only their own work on it.

A recorded budget is the estimate of the agent. A rule applies the current median ratio of the class of calibration once, when it reads the budget. The class of calibration of a work package is the type of its output and its predictability, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states.

The preparation of an appointment that expects a deliverable is charged to a work package that names that deliverable. The reserve of its budget is stated in the [calendar record](calendar-record.md).
