---
tags:
  - decision
status: accepted
created: 2026-11-13
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Explicit names
  - Naming criterion
---
# Explicit names

> [!QUESTION] Goal: which names do the fields of the records and their values take, so that an author reads a record without the glossary?

The terms "theme", "enablement", "capability", "cycle", "role" and "regime" were each questioned by the author, and the first four were corrected one at a time. The defect is one class in two forms. The first form is a name that states a category of the method instead of the question that the field answers, such as `role: production`, `regime: pulled`, the deadline `kind: hard` or `options`. The second form is an everyday word given a meaning of its own, such as `floor`, `standing`, `held` or `releases`. The defect belongs to the field and not to the word. Therefore, the tables of this decision adopt `role` of a deliverable and `kind` of a party. The value of each names an object declared in the settings: a role of the agent, or a kind of party in the domain profile.

> [!WARNING] Partly replaced
> The decision on [buckets and capacity allocation](buckets-and-capacity-allocation.md) replaces the names `worth: {by}` and `permanent-area`, and the forms of allocation. The decision on [properties apart from the trigger](properties-apart-from-the-trigger.md) replaces the placement of energy by trigger, which justified the removal of `slots`. The decision on [dates, reviews and recurring tasks](dates-reviews-and-recurring-tasks.md) retires the record of the week and its field `starts_on`. The decision on [settings, profiles and records](settings-and-profiles.md) retires `yields`. The decision on [keyed records, groups of fields and requests](keyed-records-groups-and-requests.md) replaces `marked_for`, `main_objective`, `follow_up`, `awaits`, `hands_off` and `riskiest`. The decisions on [roles, outputs and activities](roles-outputs-and-activities.md) and on [buckets and capacity allocation](buckets-and-capacity-allocation.md) retire the names of the stream, `yields` and `triggered_by` included.

## Decision

- **Criterion.** A field name, read with its value in a record, states what the value means without the glossary. The criterion binds the keys and the values alike. It complements the rule of terms of the [alignment with the time-management course](time-management-alignment.md), which takes a term of the references where one exists.
- **Renames.** The names of the tables below replace the current ones. A name absent from the tables is kept, such as `title`, `deadline`, `budget`, `importance`, `steps`, `depends_on`, `prepares`, `non_negotiable` and `overhead`.
- **Instances, types and classes.** The names of outputs and of acts follow one scheme, an instance and its type on each side, and a class on the side of outputs, as the [table of outputs and activities](#outputs-and-activities) states. The workstream of a task is derived from the output class of its target output and from its effect.
- **References.** A value names another record or entry in one of two forms:
  - a record of the plan, by a logical target of Anagraphe that holds its identifier, unique in the plan, as in `serves`, the `on` of `depends_on`, `link` and `derived_from`, by the rule on [references](tracking-and-planning.md#^references);
  - an entry of the settings, under a key that names its map, as in `attaches_to: {deliverables_of: researcher}` and `declared_by: {aim: domain-competence}`.

  The key is required because an entry of the settings may share its name with a record of the plan or with an entry of another map. When every value of a field comes from one map, such as the parties of `evaluated_by`, the field needs no key.
- **Written form of the key `on`.** Each record holds the key `on`, of an event and of an entry of `depends_on`, in the quoted form `'on'`. A reader of YAML 1.1 reads the plain `on` as the boolean true. When a record holds the plain key, its consumers of YAML 1.1 reject it at their schema check. These consumers also skip the targets of its dependencies at their check of targets. On 2027-01-01, the author kept the name `on` rather than renaming the key. A rename requires a new major version of the formats, and it leaves unchecked the other plain words that YAML 1.1 reads as booleans, such as `no` and `off`. Each writer of `horai` quotes such a key or value, and `horai check` warns on a plain one.
- **Category and class of a task.** The workstream and the class of service are always written in full, and "class" alone does not name the class of service.
- **Names kept after weighing.** The author kept `rank`, `appointed` and `predictable`. The author first kept the name "weekly review", the term of Getting Things Done, then named each planning by its cycle, as the decisions on [plannings across cycles](plannings-across-cycles.md) and on [cycles, horizons and operations](cycles-horizons-and-operations.md) state.

### Stream

| Current | New | Question answered |
| --- | --- | --- |
| `role: production` · `tooling` · `survey` · `training` · `exchange` · `upkeep` · `duty` | `yields: results` · `means` · `knowledge` · `competence` · `coordination` · `continuity` · `obligation` | what does the work give the agent? |
| `regime: planned` · `pulled` · `floor` · `batched` · `reactive` · `appointed` | `triggered_by: selection` · `demand` · `calendar` · `accumulation` · `arrival` · `appointment` | what prompts the work? |
| `capacity` | `allocation` | which part of the plannable time does the stream receive? |
| `ceiling: 0.15` · `floor: 0.2` | `at_most: 0.15` · `at_least: 0.2` | which bound holds on its share of time? |
| `slots: true` | removed: a stream triggered by accumulation always takes the low-energy slots | — |
| `share: 0.04, cap: PT3H` of a stream triggered by appointment | `preparation: {share: 0.04, cap_per_appointment: PT3H}` | how much time prepares the appointments? |

### Profile

| Current | New | Question answered |
| --- | --- | --- |
| `options` | `enabled_mechanisms` | which optional mechanisms run? |
| `valuation: {scale: ordinal}`, or `{scale: quantified, unit, cost_of_capacity}` | `worth: {by: rank}`, or `{by: amount, unit, worth_per_hour}` | how is the worth of a milestone stated, and what is one hour of the agent worth in that unit? |

### Items

| Current | New | Question answered |
| --- | --- | --- |
| record type `standing` | `permanent-area` | which permanent parent holds recurring and loose work? |
| `kind: milestone` · `question` | removed: the type of the record already states it | — |
| `done` | `done_when` | which test judges completion? |
| `variance: routine` · `exploratory` | `predictability: routine` · `exploratory` | how predictable is the duration of the work? |
| `consumers` | `consumed_by` | which milestones consume the output of a tooling item? |
| `principal` | `accountable_to` | to which party does the agent answer for the deliverable? |
| `status: waiting-admission` | `status: awaiting-admission`, replaced by the names of [dates, decisions and events](#dates-decisions-and-events) | is the deliverable waiting for the strategic review to admit it? |
| deadline `kind: hard` · `soft` | deadline `strictness: hard` · `soft` | does missing the date lose the result, or only decay its value? |

### Work and aims

The decisions on [aims and targets](aims-and-targets.md), on [answers, decisions and outputs](answers-decisions-and-outputs.md), on [stores of actions and the life of a task](stores-of-actions-and-task-life.md), on [classes of service](classes-of-service.md) and on the [alignment with the time-management course](time-management-alignment.md) adopt the conventional terms below.

| Current | New | Question answered |
| --- | --- | --- |
| record type `purpose` | role and aim, in the agent settings | for which party, and toward which class of deliverables, is the work done? |
| milestone | work package | which group of tasks, with one budget, is finished within one cycle? |
| `objective` of a milestone | `output` of a work package | which result does the work package deliver? |
| `success_criteria` | `acceptance_criteria` | which observable states judge the result done? |
| `consumed_by` | retired: the parent of a task and `depends_on` | under which result are the hours of the task charged, and which outputs does it use? |
| `class_of_service` of a kind of request | `response_mode` | how fast does the agent answer a request of that kind? |
| horizon | planning horizon | at which time scale is a plan stated and reviewed? |

### Outputs and activities

The decisions on [roles, outputs and activities](roles-outputs-and-activities.md), on [workstreams and effect](workstreams-and-effect.md), on the [vocabulary of activities](activity-vocabulary.md) and on [answers, decisions and outputs](answers-decisions-and-outputs.md) adopt the names below.

| Level | Output side | Side of acts |
| --- | --- | --- |
| instance | output | task |
| type | output type | activity, a verb applied to an output type |
| class | output class | none: the workstream is derived from the output class and the effect |

The use of an output belongs to an edge of the graph of production, and the signature and the effect to the activity, from which a task takes its effect.

| Current | New | Question answered |
| --- | --- | --- |
| activity class · task class | workstream | how does the work of the task relate to the capacity of the agent? |
| `produces: result` · `answer` · `decision` | retired: the activity, and `question` in place of `action` | which fields does the task admit? |
| `record` | `output` of a task | which output does the task produce? |
| assessment sheets | grade sheets | which output does grading produce? |
| *planning*, applied to one deliverable | *decomposing* | which work packages reach the next milestone of the target output? |

### Members

The decision on [members and delegation](members-and-delegation.md) adopts the names below.

| Current | New | Question answered |
| --- | --- | --- |
| automated agent, as a party of the relation `delegates` | member, declared in `settings/team.yml` under `members` | which agent run works on the tasks of the plan under the control of the user? |
| — | `name`, `description`, `joined`, `left` of a member | how is the member called, what is it for, and when did it join and leave the team? |
| — | `author` · `assignee` of a task, with `user` reserved for the user | who recorded the task, and who acts on it next? |
| — | `acknowledged` of a task, replaced by the names of [dates, decisions and events](#dates-decisions-and-events) | when did a planning last accept that the task must be carried out? |
| key "Hand-off to a party" | key "Hand-off" | which act starts the work of a party or of a member? |

### Plannings, profiles, waits and logs

The decisions on [plannings across cycles](plannings-across-cycles.md), on [settings, profiles and records](settings-and-profiles.md), on [wait records](wait-records.md) and on the [fit of work to capacity](fit-of-work-to-capacity.md) adopt the names below. The renames of the request field `class` and of the decision field `milestone` are decided in this record.

| Current | New | Question answered |
| --- | --- | --- |
| daily planning · weekly review · strategic review | day planning · week planning · strategic planning | at which planning horizon is the work planned? |
| `planning.committed_week` of a task, `cycle` of a work package | the entry of the log of plannings, named by the committed record | which planning committed the record? |
| a proposed `scheduled` date | `proposed_for`: a date, or `day` · `week` · `cycle` · `strategic` | for which planning does an author propose the task? |
| method profile | domain profile | which file declares the vocabulary of a domain? |
| `expects`, `follow_up` and `received` of a request | the same fields on a wait, under `waits`; `follow_up` and `received` are replaced by the names of [dates, decisions and events](#dates-decisions-and-events) | which response is awaited, when is the party reminded, and when did the response arrive? |
| request entry `class` | `response_mode` | which response mode applied to the request? |
| decision entry `milestone` | `work_package` | on which work package was the checkpoint decision taken? |
| `milestones_open` | retired | — |

### Fields named after the ratification of their content

The author ratified the names below for content that the decisions had ratified under no name.

| Object | Name | Question answered |
| --- | --- | --- |
| file of the agent settings | `settings/agent-settings.yml`, of type `horai:agent-settings@1` | which file declares the roles, the aims and the buckets of the agent? |
| file of the domain profile | `settings/domain-profile.yml`, of type `horai:domain-profile@1`, formerly `settings/profile.yml` | which file adds to or overrides the default domain profile? |
| file of the team | `settings/team.yml`, of type `horai:team@1` | which file declares the members? |
| file of an asset | `plan/assets/<id>.yml`, of type `horai:asset@1` | which record holds one asset? |
| file of the log of plannings | `log/plannings/<month>.yml`, of type `horai:planning-log@1` | where are the plannings held in a month logged? |
| types of output of the domain profile | `output_types: {<id>: {description, output_classes}}` | which types of output does the domain declare, and which output classes do their instances admit? |
| activities of the domain profile | `activities: {<verb>: {...}}` | which activities does the domain declare? |
| signature of an activity | `signature: {consumed: [{type, use}], produced: <type>}` | which types does the activity consume, with which use, and which type does it produce? |
| complexity and direction of an activity | `complexity`, `direction`, formerly `default_direction` | how complex are its tasks, and do they maintain or improve? |
| groups of fields bound to an activity | `field_groups`, such as `[decision]` | which fields do its tasks admit beside the generic ones? |
| an activity named for one use of another | `variant_of`, such as `variant_of: evaluating` for *grading* | of which activity is it the declared name? |
| roles, aims and thresholds | `roles: {<id>: {aims: {<deliverable type>: {thresholds}}}}`, replaced by the names of [dates, decisions and events](#dates-decisions-and-events) | which roles does the agent hold, toward which deliverable types? |
| a threshold on a count | `{count: 2, per: P1Y, milestone: accepted}` | how many deliverables of the aim reach which milestone, over which period? |
| a threshold on an indicator | `{indicator: active-collaborations, bound: at_least, level: 20, per: P1Y}` | which level must the indicator reach by the close of each period? |
| admission criteria of an aim | `admission: {ready_when, active_during}`, replaced by the names of [dates, decisions and events](#dates-decisions-and-events) | which recorded facts must hold, and within which period may a deliverable of the aim be active? |
| name and attachment of a bucket | the key of the bucket under `buckets`, and `attaches_to` | how is the bucket named, and which object does it attach to? |
| role of a deliverable | `role` | which role delivers the deliverable, and receives its hours? |
| completion of a deliverable | `completed`, replaced by the names of [dates, decisions and events](#dates-decisions-and-events) | on which date did the deliverable become done? |
| fields of an asset | `title`, `type`, and `indicators`, whose entries with a level form its standard | what is the asset, of which type, and which standard does it meet? |
| parent of a work package or of a loose task | `serves`: a deliverable, an investment, an asset or `overhead`; the investment is replaced by the names of [standing outputs and endeavors](#standing-outputs-and-endeavors) | which target output does the work serve? |
| work packages of a store | `work_packages`, beside `tasks` and `waits` | which work packages does the store hold? |
| party of a wait that no request opens | `party`, on the wait | from whom is the event awaited? |
| label of a block | `serves`: a bucket or `overhead` | which bucket does the block serve? |
| preparation of an appointment | `deliverable_type`, and `preparation`, a duration | which deliverable does the appointment expect, and how long is its preparation? |
| entry of the log of plannings | `<date>: {<cycle>: {committed, not_committed, not_acknowledged, selections}}`, where `not_committed` replaces `refused`; the entry of a day planning also holds `marked` and `main`; replaced by the names of [dates, decisions and events](#dates-decisions-and-events) | what did a planning commit and refuse? |
| reference of a committed record | `committed_in`, a list of entries, such as `committed_in: [2026-11-18/week]`, formerly `committed_by`, replaced by the names of [dates, decisions and events](#dates-decisions-and-events) | which plannings committed the record? |
| recurring tasks of the overhead | `<key>-planning` after the key of the cycle: `day-planning`, `week-planning`, `round-planning`, `season-planning` by default | which task holds each planning? |

### Cycles, horizons and operations

The decision on [cycles, horizons and operations](cycles-horizons-and-operations.md) adopts the names below. The [fields named after the ratification of their content](#fields-named-after-the-ratification-of-their-content) state the current names of the reference to the commitments and of the tasks of the plannings.

| Current | New | Question answered |
| --- | --- | --- |
| planning horizon, as a level at which a plan is redone | cycle; each occurrence is an iteration, whose length is the period of the cycle | at which recurring period is a plan redone? |
| — | horizon | how far ahead does a planning look? |
| cycle, the level of four to six weeks · cycle planning | round · round planning | which default cycle fits the work packages to the buckets? |
| strategic level · strategic planning | season · season planning | which default cycle commits the endeavors? |
| `proposed_for`: `cycle` · `strategic`; `per: cycle` of a bucket | the key of a declared cycle: `round` · `season` by default | for which cycle is the task proposed, and over which period is the amount of a bucket counted? |
| — | operation | which act does a planning perform? |
| readjust · readjustment | *adjust* · unscheduled planning | which operation restores a plan, and which planning does an event trigger? |
| record of a cycle `horai:cycle@1`, under `calendar/cycles/` | record of an iteration `horai:iteration@1`, under `calendar/iterations/` | which iteration of which declared cycle does the record date? |
| `cycle_length` | retired: the period stated in the declaration of the round | how long is a round? |
| `stall_cycles` · `orphan_cycles` | `stall_iterations` · `orphan_iterations` | over how many iterations of the cycle that commits the work packages does a deliverable stall, or a loose task remain uncommitted? |
| `recurs`: `daily` · `weekly` · `cycle`; the designator `C`, as in `P2C` | the key of a declared cycle, or a count of the iterations of a named cycle | how often does the task come back? |
| commitment state `cycle` | the key of the cycle that commits the record: `round` by default | to which cycle is the record committed? |
| `ritual_durations` with `day_planning`, `week_planning`, `round_planning` and `season_planning` | retired: the duration stated in the declaration of each cycle | how long may each planning last? |

### Outputs, aims, milestones and allocation

Five decisions adopt the names below:

- the decision on [outputs and capital](outputs-and-capital.md);
- the decision on [aims, criteria and thresholds](aims-criteria-and-thresholds.md);
- the decision on [milestones and roadmaps](milestones-and-roadmaps.md);
- the decision on [allocation by target output and effect](allocation-by-target-output-and-effect.md);
- the decision on [workstreams and effect](workstreams-and-effect.md).

| Current | New | Question answered |
| --- | --- | --- |
| final output | target output | to which output are the hours of the task charged? |
| task class | workstream | how does the work of the task relate to the capacity of the agent? |
| output classes capability · process asset | asset; its type states its nature in `nature`: `artifact` · `attainment` | which output does the agent keep for its future work, and is it inspected or measured by indicators? |
| — | capital | which stock do the assets of the agent form? |
| — | investment, a plan record `plan/investments/<id>.yml` of type `horai:investment@1`, with `title`, `asset`, `acceptance_criteria`, `status`, `milestones` and `completed`; its work packages name it in `serves`; `status` and `completed` are replaced by the names of [dates, decisions and events](#dates-decisions-and-events); the investment and its record are replaced by the names of [standing outputs and endeavors](#standing-outputs-and-endeavors) | which bounded effort serves one asset? |
| — | endeavor, a deliverable or an investment, replaced by the names of [standing outputs and endeavors](#standing-outputs-and-endeavors) | which bounded, committed effort do the shared rules of commitment, cap, events and completion govern? |
| — | aims of the capital, `capital: {aims: {<type of asset>: {thresholds, admission}}}`, replaced by the names of [dates, decisions and events](#dates-decisions-and-events) | toward which types of asset does the agent state aims? |
| refusal of a task of a member, recorded in the log entry | `not_acknowledged`, replaced by the names of [dates, decisions and events](#dates-decisions-and-events) | which tasks of members did the planning decide not to accept? |
| choice of the agent among tied candidates | `selections`, records `{bucket, selected, over, reason}` | which endeavors did the agent select, over which, and why? |
| target of an aim, `targets` | threshold, `thresholds`; a threshold on deliverables `{count, per, milestone}` | which level must a count or an indicator reach by the close of a period, and which milestone does a count read? |
| — | indicator, declared in `indicators: {<key>: {description, bound, level, per}}` of an asset, where `bound`, `level` and `per` are optional; the indicators that state a bound and a level form the standard | which quantity is measured, and which level does the standard declare? |
| — | level of alert of an indicator, `alert` | at which value does preventive work become due? |
| — | log of indicators, `log/indicators/<year>.yml`, of type `horai:indicator-log@1`, entries `{on, asset, indicator, value}` or `{on, aim, indicator, value}`; the field `asset` is replaced by the names of [standing outputs and endeavors](#standing-outputs-and-endeavors) | which value did an indicator take, and when? |
| — | milestone, `{id, criterion, reached_by, deadline, predictability, estimate, reached}`, whose `criterion` and `reached` are replaced by the names of [dates, decisions and events](#dates-decisions-and-events); the roadmap, the list `milestones` of a deliverable, an investment or a type, where the investment is replaced by the names of [standing outputs and endeavors](#standing-outputs-and-endeavors); the field `milestone` of a work package | which checkable state comes next, who reaches it, and which milestone does the work package aim at? |
| starting phase and template of stages of a type | template of a roadmap | with which milestones does a deliverable of the type start? |
| phase · stage · exploration | retired: the milestone, and a work package that states a question | — |
| `direction: restores` · `direction: improves` on a task | retired: the direction of the activity, `maintains` · `improves` | does the work retain or restore the standard, or raise it? |
| `active_deliverables_max` | retired: the optional cap of a bucket of the outer side, `active_max` | how many endeavors of the bucket may be active at once? |
| set aside | `paused`, a status of a deliverable or an investment, where the investment is replaced by the names of [standing outputs and endeavors](#standing-outputs-and-endeavors), beside `awaiting-admission`, `active`, `stopped` and `done`; the statuses are replaced by the names of [dates, decisions and events](#dates-decisions-and-events) | is the deliverable or the investment set aside, to be offered again? |
| view "Roadmap" | view "Milestones" | which view lists the milestones of the plan? |
| `stall_iterations`, counted while the phase of a deliverable does not advance | `stall_iterations`, counted while a roadmap reaches no milestone, for a signal that calls for a decision | over how many iterations does a roadmap stall before a decision is called for? |
| bucket of the outer side on types of final output; filter of the inner side on the task class, the activity and the type produced | bucket of the outer side on the deliverables of a role or on types of asset; bucket of the inner side on an effect, `maintains` or `improves`, optionally `within` a bucket of the outer side | which object does the bucket attach to? |

### Dates, decisions and events

The decisions on [dates and urgency](dates-and-urgency.md) and on [decisions and events](decisions-and-events.md), and the amendments of the decisions on [workstreams and effect](workstreams-and-effect.md), on [allocation by target output and effect](allocation-by-target-output-and-effect.md), on [aims, criteria and thresholds](aims-criteria-and-thresholds.md) and on [milestones and roadmaps](milestones-and-roadmaps.md), adopt the names below.

| Current | New | Question answered |
| --- | --- | --- |
| a date field named without a preposition | a participle and a preposition: `on` the exact day, `at` the exact moment with its offset, `for` the day or the period targeted, `by` the latest date, `from` the earliest date | which kind of date does the field hold? |
| `deadline.date` | `deadline: {due_by, strictness, party}` or `deadline: {due_by, strictness, resource}`, on a milestone or a task, with `party` or `resource` required | by which date must the work be completed, how strictly, and for which party or which resource? |
| `scheduled` of a task | `scheduled_for`, set by a planning, on a milestone or a task | for which day or period did a planning schedule the work? |
| — | `intended_by`, set by the user, on a milestone or a task | by which date does the user intend the work to be completed? |
| — | `ready_from` of a task | from which date can the task start? |
| `reached` of a milestone | `reached_on` | on which day did the acceptance criteria of the milestone hold? |
| `follow_up` of a wait | `follow_up_on` | on which day is the party reminded? |
| `sent` of a request | `sent_on` | on which day was the request sent? |
| `received` of a wait | `received_on` | on which day did the response arrive? |
| `joined` · `left` of a member | `joined_at` · `left_at` | at which moment did the member join the team, and at which moment did it leave? |
| `accepted` of the review of a request | `accepted_on` | on which day did the review accept the delegated output? |
| `arrived` · `responded` of a request entry | `arrived_at` · `responded_at` | when did the request arrive, and when was it answered? |
| `start` · `end` of an iteration | `starts_on` · `ends_on` | on which day does the iteration start, and on which day does it end? |
| `fallback` of a request, when the field holds a date | `fallback_by` | on which day does the fallback open? |
| `criterion` of a milestone | `acceptance_criteria`, a condition or `{indicator, bound, level}` read from the log of indicators | which states judge the milestone, the endeavor or the work package reached? |
| `acknowledged` of a task, the acceptance that the task must be carried out | `acknowledgement`: empty, `understood` or `needs_clarification` | has the user understood a task authored by another than the user? |
| admit · refuse · stop · cancel · decline | the decisions commit · defer · delegate · drop, on an endeavor, a work package or a task | which decision does a planning take on a candidate? |
| operation *admit* | retired: its rules apply at the step of commitment of the planning whose cycle commits endeavors | — |
| `not_committed` · `not_acknowledged` of an entry of the log of plannings | `<date>: {<cycle>: {committed, deferred, delegated, dropped, selections}}`; the entry of a day planning also holds `marked` and `main` | which decision did a planning take on each record that it examined? |
| `admission: {ready_when, active_during}` of an aim | `commitment_criteria` | which recorded facts must hold when an endeavor of the aim is committed? |
| outcome "stop" of a checkpoint · `stop_overruns` | outcome "drop" · `drop_overruns` | at which consecutive overrun is the work dropped by default? |
| outcome `done` of a checkpoint | outcome `completed` | did the checkpoint find the work package finished? |
| outcomes of the signal of a stalled roadmap | reconsider · focus · pause · drop | which decision answers a roadmap that reaches no milestone? |
| `status` of an endeavor, `committed_in`, the date `completed`, `lifecycle` of a task | `events: [{event, on, at, by, in, reason, link}]`, where `on` is the day of the event and `at` its moment with its offset, and `event` is `created` · `acknowledged` · `committed` · `started` · `deferred` · `delegated` · `paused` · `reduced` · `dropped` · `completed`; the status is computed from the last event | what happened to the record, on which date, by whom, under which planning, and why? |
| status `stopped` · `done`; event `cancelled` of a task | event `dropped` · `completed` | did the record end without its result, or was it completed? |
| — | `trigger: schedule` · `condition` · `debt` · `fault` of a maintaining task | by which event did the issue become known? |
| — | reserve for repairs | which reserve serves the unplanned maintaining work, the urgent repairs? |
| `roles: {<id>: {aims}}` · `capital: {aims}` | `roles: {<id>: {missions, evaluated_by, delivers, served_by}}`, and the optional `aims: {<id>: {type, thresholds, commitment_criteria, acceptance_criteria, indicators}}` | which roles does the agent hold, which types does each deliver or is served by, and which criteria do the aims state? |
| — | `aim` of a deliverable or an asset, from which its type follows, replaced by the row on the type of an output below | which aim does the output serve? |

### Standing outputs and endeavors

The decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) adopts the names below.

| Current | New | Question answered |
| --- | --- | --- |
| — | `completes` of a type of deliverable, `true` by default, overridable on a deliverable; `completes: false` makes the deliverables of the type standing | does a deliverable of the type complete, or does it stand and receive maintaining work? |
| `milestones` of a type of asset, the template of the endeavors on its assets | `endeavors: {<type>: {milestones, predictability, ...}}` of a type of standing output, a type of asset or a standing type of deliverable; the type of a one-shot deliverable is the type of its endeavor | which types of endeavor change the outputs of the type, and with which template, predictability and defaults? |
| — | `type` of an endeavor record, optional, the key of a type of endeavor among the `endeavors` of the type of the output named in `serves`; an endeavor record without a type states its own milestones | from which type does the endeavor read the template of its roadmap? |
| entry `{on, asset, indicator, value}` of the log of indicators | `{on, output, indicator, value}`, where `output` names a standing deliverable or an asset, beside `{on, aim, indicator, value}` | which standing output does an observed value of an indicator measure? |
| investment, a plan record `plan/investments/<id>.yml` | endeavor on a standing output, a plan record `plan/endeavors/<id>.yml` of type `horai:endeavor@1`, with `title`, `serves`, `acceptance_criteria`, `milestones` and `events`; `serves` replaces `asset`; a one-shot deliverable remains a deliverable record that carries the fields of an endeavor | which record holds one bounded effort? |
| investment, for a bounded effort on an asset | retired: an endeavor on an asset, whose side follows from `serves` | — |
| side of a role · side of the capital | side of the deliverables · side of the assets | is the output yielded to a party, or kept by the agent for its future work? |
| — | flow · stock | does a rule count the endeavors over a period, or measure the standing outputs at a date? |
| — | obligations | which stock do the standing deliverables form, owed by the agent to parties? |
| — | event `retired` of a standing output | on which date did the service of a standing output end? |
| knowledge of the state of the art · knowledge of needs and open problems, two assets | `field-knowledge`, one type of asset whose standard holds one indicator for each | which asset holds the knowledge of the agent about its field? |
| gate of an endeavor | `decides: [continue, drop]` on a milestone, among `continue`, `pause`, `reduce` and `drop` | which decisions does the planning take when the milestone is reached? |
| `output` · `aim` of an entry of the log of indicators, formerly `asset` | `declared_by: {id: <identifier>}`, a logical target · `declared_by: {aim: <key>}` | which record declares the indicator whose value is logged? |
| the competence of the agent, untyped in four profiles | `domain-competence`, one type of asset | which asset holds a competence of the agent, in a domain or in a craft? |
| a kind of party in the plural, such as `co-authors` or `students` | the singular, `co-author` or `student` | which kind classifies one party? |
| — | `continued`, in the entry of a planning triggered by a gate | which endeavors did the planning continue at a gate? |
| `roles` of an aim, then `requires` · `uses` of a role | `delivers` · `served_by` of a role | which types of deliverable does the role deliver, and which types of asset serve it? |
| `description` of a role | `missions`, one clause per mission | which missions does the role hold? |
| `direction` of an activity, `maintains` or `improves` | `effect` | does the work retain or restore the standard of its output, or raise it? |
| `aim` of a deliverable or an asset, from which its type followed | `type`, with `role` when several roles deliver the type, and the optional `aim` | which type is the output, which role is charged, and which criteria read it? |
| `author` · `assignee` · `acknowledgement` of a task | computed from the events `created`, `delegated` and `acknowledged` | who created the task, who performs it, and has the user understood it? |
| — | `to` of the event `delegated` · `as` of the event `acknowledged` | to whom does a delegation pass the task, and with which value is it acknowledged? |
| `completes` of a deliverable, inherited from its type | `completes` stated on the deliverable, `true` when absent | does the deliverable complete, or does it stand? |
| the key of the wait of a request, under no fixed name | `wait: {id: <key>}`, a logical target, in `coordination.request` | which wait holds the response that the request awaits? |
| — | event `reopened` of a recurring task, on the day on which its rule opened it | on which day was the recurring task open again? |
| a reserve attached to no category | `attaches_to: none` | which object does a reserve that serves no category attach to? |
| the object of a bucket, written as a bare name | `attaches_to: {deliverables_of: <role>}` · `{asset_types: [<type of asset>]}` · `{effect: maintains}` · `overhead` · `none` | does the bucket attach to a role, a set of types of asset, an effect, the overhead or no category, and to which one? |
| `preparation_default`, a duration in the agent settings | retired: the work of the deliverable expected, or the `preparation` of the appointment | — |
| — | `type` of a threshold on a count, `{count, per, milestone, type}`, optional | which type of endeavor does the count read? |
| — | a kind of party in `reached_by` of a template, such as `co-author` or `journal`, resolved on each deliverable | which kind of party reaches the milestone of a template? |
| — | events of a standing output: `created`, `paused`, `retired` | which events may a standing output carry? |
| — | events `resumed` and `released` of a standing output | when does the maintenance of a paused output restart, and when does an asset become a deliverable? |
| — | `party_kinds` in the domain profile, and `kind` of a party | which kinds of party may a template name, and of which kind is a party? |
| — | `evaluated_by` of a role | which party evaluates the role? |
| `worth`, `energy`, `parameters` in the domain profile | the same fields in the agent settings, with the enabled mechanisms | which settings describe one agent rather than a domain? |
| `evaluated_by: <party>` | `evaluated_by: [<party>, ...]` | which parties evaluate the role? |
| — | default `indicators` of a standing type, inherited by its outputs | which standard does a standing output of the type hold unless it states otherwise? |
| — | `indicators` of an endeavor | which indicators does an endeavor declare for its own criteria? |
| request window | a block of the typical week labelled with the reserve `requests` | where are the requests of others served? |

### Tasks

| Current | New | Question answered |
| --- | --- | --- |
| `today: 2026-11-16 main` | `marked_for: 2026-11-16`, and `main_objective: true` | for which day is the task marked, and is it the main objective? |
| `held` | `held_since` | since when has the task waited in the holding file? |
| `waiting` | `follow_up` for a date, replaced by the names of [dates, decisions and events](#dates-decisions-and-events), and `awaits` for the identifier of a wait | when is the party reminded, or which wait blocks the task? |
| `releases: true` | `hands_off: true` | does completing the task start the delay of a party? |
| `risk: true` | `riskiest: true` | is it the riskiest task of its parent? |

### Calendar and logs

| Current | New | Question answered |
| --- | --- | --- |
| week `opened` | `starts_on` | on which day does the week start, the day of its weekly review? |
| `windows` | `request_windows` | which spans receive the requests of others? |
| clock entry `assigned: true` | `recalled: true` | was the span stated from memory instead of marked live? |
| decision entry `decision` | `checkpoint_decision` | what was decided when the budget was consumed? |

## Consequences

- The kernel notes, the specification and the procedures adopt the new names in the same change as the schemas. The terms of the method in prose follow the field values: a stream "triggered by the calendar" replaces a "floor stream".
- The format change of the [typical week and the types of deliverable](typical-week-and-deliverable-types.md) applies these renames in the same migration, so that every record is migrated once.
