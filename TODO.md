# Plan of work

The plan of work of horai lists the steps of each increment, with the state of each step. An increment opens with the decisions that it needs, each ratified by the author and recorded in the [accepted decision records](docs/adr/_index.md). An increment closes on an exit criterion measured in use. Each completed step carries the date of its check, and the [handoff](docs/handoff.md) carries the state between sessions.

## Increment 1: read side and clock

- [x] **Gate**: ratify the scope, the constraints, the architecture, the commitments, the ontology, the record formats and the core rules. (2026-11-13)
- [x] **Environment**: create the environment `horai`, with PyYAML, jsonschema and its type stubs. (2026-11-13)
- [x] **Schemas**: write the JSON Schemas of the 19 record types, with the shared definitions in one file. (2026-11-13)
- [x] **Loading**: read YAML with the core types, validate each file, isolate the invalid ones, and resolve the configuration at a configurable path. (2026-11-13)
- [x] **Rules**: compute the commitment state, the time spent, the remaining work and the selection in tiers, and check the references across records. (2026-11-13)
- [x] **Commands**: `check`, `next`, `view week`, `start` and `stop`. (2026-11-13)
- [x] **Tests**: a fixture plan of the research profile, and tests of each rule with planted failures. (2026-11-13)
- [x] **Streams**: identify the streams of the research profile by slugs. (2026-11-13)
- [ ] **Exit criterion**: the plan of the author passes `check`, and `next`, `view week`, `start` and `stop` serve one week of day plannings.

## Integration with Geonexus

- [x] **Assessment**: measure the task lists of Geonexus against the records of horai. (2026-11-13)
- [x] **Gate**: decide the placement of distributed records, the standing parent of each folder, steps, dependencies across parents, the quadrant of importance and urgency within a parent, and due dates as deadlines of the parent. (2026-11-13)
- [x] **Loading**: declare the roots in the configuration, and discover the records of the hierarchy by their key `_schema` under them. (2026-11-13)
- [x] **Records**: add the fields `importance` and `steps` to the task, and admit dependencies across parents in the schema, the checks and the selection. (2026-11-13)
- [x] **Selection**: order the tasks of one parent by quadrant, then by importance, then by the riskiest mark. (2026-11-13)
- [x] **Geonexus rule**: amend the rule on task tracking of Geonexus for the areas that horai covers, under its instructions for agents and its commit gate.
- [x] **Pilot**: draft the central folder `planning/` of Geonexus, and migrate the task list of the CCS 2026 satellite into a standing parent beside it; the original list stays until the author has compared the two. (2026-11-13)
- [x] **Gate**: decide the labels of the streams, the typical week, the exceptions held by the week, the energy hours and the types of deliverable, after the review of the drafted plan. (2026-11-13)
- [x] **Names**: ratify the naming criterion and the renames of the [explicit names](docs/adr/explicit-names.md). (2026-11-13)
- [x] **Formats**: implement the [typical week and the types of deliverable](docs/adr/typical-week-and-deliverable-types.md) and the [explicit names](docs/adr/explicit-names.md) in the schemas, the loader, the checks, the week view, the fixture plan and the specification. (2026-11-13)
- [x] **Terms of the method**: carry the explicit names into the kernel notes, the procedures, the profiles, the modules and the references. (2026-11-13)
- [x] **Names of files and anchors**: rename the notes `regime.md` and `stream.md`, and the anchors that keep the former terms (`^regimes`, `^roles`, `^floors`, `^standing-parent`, `^variance-classes`, `^release-key`, `^principal`), with every link to them. (2026-11-17)
- [x] **Gate**: decide the preparation per appointment, the unplaced appointments, the added and removed blocks, the phase of each stage and the argument plan. (2026-11-13)
- [x] **Gate**: decide the allocation by mode, bound and anchor, the scale of the worth, the declared parties, the retirement of the permanent areas, the milestones without a deliverable, the order of loose tasks, the stream of planning and the energy in the profile. (2026-11-14)
- [x] **Streams, appointments and stages**: implement the [streams, allocation and loose tasks](docs/adr/buckets-and-capacity-allocation.md) and the [appointments and stages](docs/adr/appointments-and-stages.md) in the schemas, the selection, the calendar, the checks, the fixture plan, the specification, the method notes, and the plan of the author in Geonexus. (2026-11-14)
- [x] **Review fixes**: keep the budget of a carried milestone, check the blocks of the preparations, ignore a mark on a closed record, and correct four minor defects found by the adversarial review. (2026-11-14)
- [x] **Gate**: decide the calendar of dates and the review log, the energy of a stream, the overrun by bounds, the appointments in any stream, the recurring tasks and the backlog of loose tasks. (2026-11-14)
- [x] **Dates, reviews and recurrence**: implement the decisions on [properties apart from the trigger](docs/adr/properties-apart-from-the-trigger.md) and on [dates, reviews and recurring tasks](docs/adr/dates-reviews-and-recurring-tasks.md) in the schemas, the loader, the rules, the week view, the fixture plan, the notes, and the plan of the author in Geonexus. (2026-11-14)
- [x] **Request windows and stages**: implement the decision on [request windows and stages](docs/adr/request-windows-and-stages.md), with the command `stages`. (2026-11-14)
- [x] **Uniform selection and recurrence**: implement the decision on [uniform selection and recurrence](docs/adr/uniform-selection-and-recurrence.md). (2026-11-14)
- [x] **Parties and derived deliverables**: implement the decision on [parties, derived deliverables and the lifetimes of the profile](docs/adr/parties-and-derived-deliverables.md), which closes the findings of the adversarial review. (2026-11-14)
- [x] **Settings and yields**: implement the decision on [settings and yields](docs/adr/settings-and-profiles.md): the folder `settings/`, and `yields` as a list of nine values. (2026-11-14)
- [x] **Strategic review and recurrence rules**: write the procedure of the strategic review, and implement the periods and the named rules of `recurs`. (2026-11-14)
- [x] **Stores of actions and life of a task**: implement the decision on [stores of actions and the life of a task](docs/adr/stores-of-actions-and-task-life.md) in the schemas, the loader, the rules, the command `stages`, the fixture plan, the notes, and the plan of the author. (2026-11-15)
- [x] **Redesign of the method**: record the decisions on outputs, activities, task classes, members, plannings across horizons, the fit of work to capacity, waits and cumulative feasibility, name their fields, and restate the notes on them. (2026-11-18)
- [x] **Cycles, horizons and operations**: record the declared cycles, the horizon, the round and the season, the operations of a planning and the cool-down, and restate the notes on them. (2026-11-19)
- [x] **Outputs, aims, milestones and allocation**: record the decisions on [outputs and capital](docs/adr/outputs-and-capital.md), [aims, criteria and thresholds](docs/adr/aims-criteria-and-thresholds.md), [milestones and roadmaps](docs/adr/milestones-and-roadmaps.md) and [allocation by target output and direction](docs/adr/allocation-by-target-output-and-direction.md). Rename the task class workstream, and restate the notes on them. Carry the later ratifications into the same notes. Among them are the direction `maintains`, the register of debt, the knowledge of a field, the endeavor, the chains of charging, the band on maintaining work and the fields of the log of plannings. No question of this round remains open. (2026-11-19)
- [x] **Dates, decisions, events, maintenance and aims**: record the decisions on [dates and urgency](docs/adr/dates-and-urgency.md) and on [decisions and events](docs/adr/decisions-and-events.md). Amend in place the four decisions on workstreams, allocation, aims and milestones, and restate the notes on them. No question of this round remains open. (2026-11-20)
- [x] **Standing outputs and endeavors**: record the decision on [standing outputs and endeavors](docs/adr/standing-outputs-and-endeavors.md), amend in place the decisions named in it, and restate the notes on it. A second pass carries the test of the endeavor, the types of endeavor, the default of `completes` and the declaration of standing outputs. It also carries the planning that records `retired`, the entry of the log of indicators on a standing output, and a research profile without a tool suite. A third pass keys the types of endeavor of the teacher and of the solo founder under `endeavors: {<type>: …}`. A fourth pass carries the unscheduled planning triggered by a gate, the events of a standing output, the release of an asset, the field `type` of a count threshold, the kinds of party in `reached_by`, `attaches_to: none`, `preparation_default` and the signature of *training*. The record of outputs, capital and investments is renamed [outputs and capital](docs/adr/outputs-and-capital.md). The points decided by no record are listed in the [handoff](docs/handoff.md). (2026-11-20)
- [ ] **Implementation of the redesign**: restate the schemas, the loader, the rules, the tests, the [CLI reference](docs/guide/cli-reference.md) and the pilot in Geonexus on the redesign, as the [design overview](docs/design-overview.md) states it. These components still state the streams, the work packages called milestones, the phases, the stages and the statuses. The command `horai stages` is retired in the documentation only, and the code and the guide still provide it. The work packages of the next milestone, created at planning, replace it. The decisions of 2026-11-19 and 2026-11-20 add the following debt:
  - the records: the endeavor record under `plan/endeavors/`, with `serves` naming a standing deliverable or an asset, in place of the investment `horai:investment@1` under `plan/investments/`; the log of indicators `horai:indicator-log@1` under `log/indicators/`, the field `nature` of an output type, the `indicators` of an asset and of an aim, with `bound`, `level`, `per` and `alert`, and the field `aim` of a deliverable and of an asset;
  - the settings: `roles: {<id>: {description}}` and the list `aims: {<id>: {type, roles, thresholds, commitment_criteria, acceptance_criteria, indicators}}`, in place of `roles: {<id>: {aims}}`, `capital: {aims}` and `admission`; the thresholds `{count, per, milestone}` and `{indicator, bound, level, per}`; the cap `active_max` of a bucket in place of `active_deliverables_max`; the buckets of the outer side on roles and types of asset and of the inner side on a direction, with `within`; and the reserve for repairs;
  - the criteria: the acceptance criterion on an indicator, `{indicator, bound, level}`, read from the log of indicators;
  - the roadmaps: the list `milestones` of a type and of an endeavor, with `id`, `acceptance_criteria` in place of `criterion`, `reached_by`, `deadline`, `scheduled_for`, `intended_by`, `predictability`, `estimate`, and `reached_on` in place of `reached`; the field `milestone` of a work package; and the view "Milestones";
  - the dates: `deadline: {due_by, strictness, party}` or `deadline: {due_by, strictness, resource}` on milestones and tasks, in place of `deadline.date`, with `party` or `resource` required; `scheduled_for` in place of `scheduled`; `intended_by`; `ready_from`; `follow_up_on` in place of `follow_up`; `sent_on` in place of `sent` of a request; `received_on` in place of `received` of a wait; `joined_at` and `left_at` in place of `joined` and `left` of a member; `accepted_on` in place of `accepted` of the review of a request; `arrived_at` and `responded_at` in place of `arrived` and `responded` of a request entry; `starts_on` and `ends_on` in place of `start` and `end` of an iteration; and `fallback_by` in place of `fallback` of a request;
  - the decisions and events: `acknowledgement`, empty, `understood` or `needs_clarification`, in place of `acknowledged`; the list `events: [{event, on, at, by, in, reason, link}]`, with the day `on` or the moment `at` of each event, in place of `status`, `committed_in`, the date `completed` and `lifecycle` of a task; the event `dropped` in place of the status `stopped` and of the event `cancelled`, and `completed` in place of the status `done` and of the outcome `done` of a checkpoint; and `drop_overruns` in place of `stop_overruns`;
  - the direction and the maintenance: the field `direction` of an activity in the domain profile, in place of the field `direction` of a task, and the field `trigger` of a maintaining task, `schedule`, `condition`, `debt` or `fault`;
  - the operations: the retirement of the operation *admit*, whose rules apply at the step of commitment of the planning whose cycle commits endeavors, and the test of feasibility of deadlines within *assess*, at every planning that declares it, over its horizon and at the grain of the cycle below;
  - the rules: the charging through the milestone; the signal of a stalled roadmap, with the outcomes reconsider, focus, pause and drop; the order of the candidates of a bucket beyond its cap, by the earliest deadline and then the recorded choice of the agent; the check of the floors at the round; the warning on a floor without a source of planned work, deferred fixes included; the maintaining task due when an indicator crosses its `alert`; the earliest deadline of the tasks of a work package, and the start of an appointment as the deadline of its preparation; the urgency at `scheduled_for` or at the latest start; the report by `check` of a `scheduled_for` later than the latest start; the required budget of a task under a deadline; the skip of a task before its `ready_from`; the decision of an understood task only; the status computed from the last event; and the entry of the register of debt written by a workaround;
  - the log of plannings: the entries `<date>: {<cycle>: {committed, deferred, delegated, dropped, selections}}`, in place of the fields `not_committed` and `not_acknowledged`;
  - the standing outputs, by the decision on [standing outputs and endeavors](docs/adr/standing-outputs-and-endeavors.md): the field `completes` of a type of deliverable, `true` by default, and of a deliverable; the field `endeavors: {<type>: {milestones, predictability, ...}}` of a type of asset and of a type of deliverable, read for its deliverables marked `completes: false`, and the optional field `type` of an endeavor record, beside `title`, `serves`, `acceptance_criteria`, `milestones` and `events`; the entry `{on, output, indicator, value}` of the log of indicators, in place of `{on, asset, indicator, value}`; the `indicators` and the `events` of a standing deliverable and of an asset; the event `retired`, recorded by the season planning by default; the cap that counts the endeavors only; the hours of an endeavor record charged to the output that it serves; `derived_from` with chains, the shared place while the source is active, and the own place of a deliverable derived from a standing deliverable; the thresholds on a count of a standing type, which count its endeavors, with the optional `type` of `{count, per, milestone, type}`; the events of a standing output restricted to `created`, `paused` and `retired`; the unscheduled planning triggered by a reached gate; the record of a released asset, which changes class; a kind of party in `reached_by` of a template, resolved on each deliverable; `attaches_to: none` for the reserves that serve requests and repairs; `preparation_default` in the agent settings, which fills the `preparation` of an appointment; the signature of *training*, which produces `domain-competence`; the check that rejects an attainment whose acceptance criteria are stated conditions only; the asset type `field-knowledge` in the default domain profile; and the report by `check` of a past date in `proposed_for`, read as the next day planning.
- [ ] **Suggested blocks**: compute the blocks of a typical week from the allocation of the buckets, the spans, the appointments and the energy hours, as a proposal that the author edits.
- [ ] **Forms**: publish the schemas of horai as a registry of Kleisis, and pin horai in the schema resources of Geonexus, so that Ekphrasis renders the records.
- [ ] **Migration**: carry the plan of the author in Geonexus to the new formats, and settle the placeholders with the author.

## Alignment with the time-management course

- [x] **Assessment**: compare the operational methods of the course with the mechanisms of horai, in a reference note with the correspondence of each method. (2026-11-13)
- [x] **Gate**: decide the prior margins, the PERT estimate, the retroplanning, the measured overhead and the rule of terms. (2026-11-13)
- [x] **PERT**: three durations of a routine item, whose PERT value is its budget, with their checks. (2026-11-13)
- [x] **Overhead**: the standing parent marked `overhead`, whose time the week view compares with `overhead_budget`. (2026-11-13)

## Increment 2: write side

- [ ] **Commands**: capture into the inbox, mark the day, complete a task, commit the week, and record a decision entry.
- [ ] **Writer**: a round-trip YAML writer that changes only the edited value of a file.
- [ ] **Protocol**: `horai serve --stdio`, the versioned protocol between the core and the plugin.

## Increment 3: forms and plugin

- [ ] **Forms**: bind the schemas of horai to Ekphrasis, so that each record is filled through a form.
- [ ] **Plugin**: the live views of the week and of the milestones, over the protocol.

## Increment 4: round loop

- [ ] **Procedures**: round planning, checkpoint decisions, the commitment of endeavors and the signal of a stalled roadmap, deviation entries.
- [ ] **Views**: the weekly report and the view "Milestones".

## Later increments

- [ ] **Imposed deadlines and calibration**: the deadline key, the feasibility test and the buffers, with the share of a PERT item; the retroplanning, latest starts by default and the full retroplanning on demand; the estimates of the ratios, with the prior margins before calibration.
- [ ] **External parties and delegation**: party and wait records, latencies, the release key.
- [ ] **Tooling control and graph of work packages**: the tooling register, the unblocking key.
- [ ] **Reactive work**: requests, triage and windows.
- [ ] **Quantified valuation and availability model**.
- [ ] **Modules**: bibliography and mathematical mastery, then writing, delegation, meeting preparation, and experiments and simulations.
- [ ] **Package documentation**: build the guide and the API with Sphinx.
