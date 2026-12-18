---
tags:
  - handoff
index: "[horai documentation](docs/_index.md)"
aliases:
  - Handoff
---
# Handoff

The handoff carries the state of the development of horai from one agent session to the next. Each session reads it first, works on the open step of the [plan of work](../TODO.md), checks the steps that it completes there, and updates this note before ending.

## Task state

- **Method of decision, paused on 2026-11-22.** Every further decision on the framework follows the method of the meta-framework daedala, of which the [fundamental questions](references/questions.md) hold the instance for `horai`: the design questions, their layers, groups and boundaries, the protocol of inclusion, and the mapping of each state of the lifecycle of daedala to its artifact. Daedala retired that method on 2026-11-24 and rebuilds it in its [design workspace](../../daedala/docs/design/_index.md), so the instance states the retired method. The author paused the work so that it restarts from the first state of that lifecycle, with the schemas, templates, checks and commands that daedala is to provide. At the restart, the instance adopts four refinements ratified by the author: a situation record and acceptance questions with pass rules, derived from the scenarios, as durable records; a record of what `horai` takes from each framework; a concordance and decision records in the forms of daedala; and revision by impact sets. Provisional artifacts: the template of a framework note, the five notes of the group of agile and flow, the note on the [search of the frameworks](references/frameworks/search.md), and, in `.agent-tmp/`, the reports on the scenarios and on the frame, the shared brief of the waves, and the prompt `daedala-prompt.md`, which hands four insights of this work to the agent of daedala.
- **Division into two parts.** An architecture review recommends one package with two subpackages: `tracking` holds the recorded work and the time spent on it, and `planning` imports it. On 2026-12-14, the author ruled that this decision proceeds while the method of decision is paused, and that the commands `complete` and `drop` belong to the first release of `tracking`. The author then settled the names of the two parts, the moment at which a task must state its `activity`, and the listing of the backlog. The decision on [tracking and planning](adr/tracking-and-planning.md), ratified on 2026-12-14, records these rulings and assigns each field to one part. The notes that it amends are restated, except the architecture, which changes with the code. The next action is the settlement, with the author, of the open questions of that decision that bind the schemas, then the next steps of the [plan of work](../TODO.md). The review is the file `.agent-work/tool-boundaries/claude/horai-recording-planning-review.md` of the clone of Geonexus, which Git ignores there.
- **Increment 1.** The commands `check`, `next`, `view week`, `start` and `stop` run on a plan in the [file layout](specification/file-layout.md), as the [CLI reference](guide/cli-reference.md) states. The exit criterion, one week of use on the plan of the author, is open.
- **Formats.** The [typical week and the types of deliverable](adr/typical-week-and-deliverable-types.md) and the [explicit names](adr/explicit-names.md) are implemented in the schemas, the loader, the checks, the week view, the fixture plan and the specification notes. The calendar of a date is computed in `src/horai/rules/calendar.py`, and its checks in `src/horai/rules/calendar_checks.py`.
- **Terms of the method.** The kernel notes, the procedures, the profiles, the modules, the references and the specifications are restated on the ratified design; the decision records keep the terms of their time. The notes `stream.md` and `milestone.md` became `output.md` and `work-package.md`, `regime.md` is retired, and the anchors that bore former terms are renamed. In the round of the decisions on outputs and milestones, the note `phase.md` became `milestone.md`. That note now names a checkable state of an endeavor. The method profile is renamed the domain profile in every note, and its record is `domain-profile-record.md`.
- **Pilot in Geonexus.** The configuration `config/tools/horai.yml`, the central folder `planning/` and the store of actions `conferences/2026-08_ccs/TODO.yml` pass `horai check --config config/tools/horai.yml`, run from the root of Geonexus. The author is reviewing their values, which are marked as placeholders. The original task list `conferences/2026-08_ccs/TODO.md` stays beside the record until the author has compared the two. The rules of Geonexus on task tracking, work state, organization and the toolchain are amended to admit records of horai, with an exception for that comparison.
- **Streams, appointments and stages.** The decision on [appointments and stages](adr/appointments-and-stages.md), and the former decision on streams, allocation and loose tasks, now amended in place as [buckets and capacity allocation](adr/buckets-and-capacity-allocation.md), are implemented; the amended version is not. The plan of the author in Geonexus follows them and passes `horai check`, except for warnings on values that the author settles: the energy hours, and the placement of the supervision in the week.
- **Review of the framework.** An adversarial review found fifteen defects, all now settled. Findings 1, 3, 12 and 15 are fixed; findings 2, 4 to 11, 13 and 14 are decided by the decisions on [parties, derived deliverables and the lifetimes of the profile](adr/parties-and-derived-deliverables.md), [properties apart from the trigger](adr/properties-apart-from-the-trigger.md), on [dates, reviews and recurring tasks](adr/dates-reviews-and-recurring-tasks.md), on [request windows and stages](adr/request-windows-and-stages.md) and on [uniform selection and recurrence](adr/uniform-selection-and-recurrence.md).
- **Keyed records, groups and requests.** The decision on [keyed records, groups of fields and requests](adr/keyed-records-groups-and-requests.md) is implemented in the schemas, the loader, the rules, the week view, the command `stages`, the fixture plan, the tests and the specification, kernel and procedure notes. The decision on [answers, decisions and outputs](adr/answers-decisions-and-outputs.md) is implemented in the same places.
- **Version control.** Every change of horai is committed and pushed to GitHub. Geonexus pins an older commit of horai in its configuration of Kleisis, and its committed pilot records follow the shapes of that commit. The working tree of Geonexus holds uncommitted edits of these records toward later shapes, among them the record types `horai:domain-profile@1` and `horai:agent-settings@1`. The schemas of horai define neither type yet.

## Active constraints

- **Accepted decisions.** The records of status `accepted` in the [decision index](adr/_index.md) bind every change. A choice that departs from one of them is put to the author before it is applied.
- **Ratification first.** Each decision is asked to the author through questions that state the alternatives, and is recorded before code is written.
- **Explicit names.** A field name, read with its value in a record, states what the value means without the glossary, as the decision on [explicit names](adr/explicit-names.md) fixes.
- **No consumer yet.** No format of horai is published, so every format keeps the version 1, and no code serves the migration of former formats.
- **Sources of a migration.** A list migrated into records of horai is deleted only on the request of the author.
- **Environment.** Python tools run through `conda run -n horai python -m …`; the bare command `pytest` resolves outside the environment.
- **Link check.** The script `.agent-tmp/check_links.py` checks only the files named as its arguments, and reports `broken: 0` when given none; pass every note, for instance `$(git ls-files --cached --others --exclude-standard '*.md')`. The one known result is the placeholder link of the template of decision records.
- **Geonexus.** A change in Geonexus follows its own [instructions for agents](../../../research/geonexus/AGENTS.md), its rule on task tracking, and its commit gate `elenchos check`. The checked-out tree of Geonexus holds unrelated changes of the author, and another agent session may commit there concurrently.

## Correction ledger

The rule `escalate-repeated-corrections` counts the corrections of each concept or defect class across renames, turns and summaries. A concept at two corrections or more reopens its model before any further local patch. The counts below cover the design rounds of 2026-11-17 to 2026-11-20.

| Concept or defect class | Corrections | State |
| --- | --- | --- |
| classification of outputs (final output, asset, capital, deliverable, form or nature) | 7 | settled by the standing outputs and endeavors |
| progression of a deliverable (phase, stage, span, milestone) | 4 | settled by the milestones and roadmaps |
| maintenance (preventive and corrective, floor, debt, trigger) | 4 | settled by the three axes of maintenance |
| acknowledgement and the decisions of a planning | 3 | settled by the decisions and events |
| dates (deadline placement, self-set dates, field names) | 4 | settled by the dates and urgency |
| aims (nesting, roles, criteria, thresholds) | 3 | settled by the flat list of aims |
| names colliding or misleading (target, state, selections, refused, roadmap view) | 5 | open as a class: scan each name against the register before proposing it |
| identifiers of a plan (streams, buckets, types) | 2 | reopened: one rule per kind of identifier, ratified for the author's plan |

## Open questions

- **Placeholders of the author.** The stream `conferences` with its reserve per cycle of `PT6H`, and the dates of the first cycle, are drafted values marked in their files.
- **Energy warnings.** The author keeps the energy hours `09:00-13:00`; the six warnings of `calendar/energy` on the blocks of `training` and `inquiry` outside them are known and accepted.
- **Stage defaults in Geonexus.** The stage `submission` of the type `article` states `predictability: routine`; the other stages take the predictability of their type, pending the review of the author. The stages are retired in favour of the milestones, so these defaults move to the roadmap template of the type when the pilot is migrated.
- **Overrun rule.** The rule of overrun by bounds is stated in the kernel; no code applies it, since no command extends a block.
- **Gate of Geonexus.** The gate fails on the uncommitted migration to logical targets of another session (the configuration of Anagraphe, the environment, the schema resources), not on the files of horai; a commit in Geonexus waits for that migration.
- **Index of `planning/`.** The amended rule on organization exempts `planning/` from an `_index.md`. The exemption was drafted by an agent and awaits the author.
- **Migration of the pilot.** The records of Geonexus move to new shapes only together with a new pin: raise the pin of Geonexus, regenerate its registry with `kleisis materialize`, then rebuild `conferences/2026-08_ccs/TODO.yml`, `planning/plan/TODO.yml`, the domain profile, the parties and the holding file. Migrating first would fail the gate of Geonexus, which validates the records against the pinned schemas. The keyed shapes and the objects of the [design overview](design-overview.md) enter the pilot in that one rebuild, once the schemas are restated on these objects. Each step waits for the request of the author.
- **Requests to Ekphrasis.** Not yet in its roadmap, whose file another session holds open: a kind of reference, an identifier chosen among the entries of a record type, such as the roles of the agent settings, with its icon and its dropdown; kinds of date and of duration derived from `format: date` and `format: duration`, with their icons; the removal of an optional field once committed, a toggle included; and a reproduction of the report that a cleared `details` stays in the form.
- **Design to implement.** The decisions on [roles, outputs and activities](adr/roles-outputs-and-activities.md), on [workstreams and direction](adr/workstreams-and-direction.md), on the [vocabulary of activities](adr/activity-vocabulary.md), on [aims and targets](adr/aims-and-targets.md) and on [buckets and capacity allocation](adr/buckets-and-capacity-allocation.md) replace the streams, the yields, the triggers, the purposes and the question items. The decisions of 2026-11-18 restate the plannings, the fit of work and the waits; the [design overview](design-overview.md) states the whole. The notes are restated on these objects, and the specifications are marked as the target of the implementation. The schemas, the loader, the rules, the tests, the guide to the commands and the pilot still state the streams. These components will be restated when the author requests the implementation. The implementation debt of the decisions of 2026-11-19 and 2026-11-20 is listed under the step "Implementation of the redesign" of the [plan of work](../TODO.md). The open questions are listed in the consequences of these decisions and of the decision on [settings, profiles and records](adr/settings-and-profiles.md).
- **Decisions of 2026-11-18.** The decisions on [plannings across cycles](adr/plannings-across-cycles.md), on the [fit of work to capacity](adr/fit-of-work-to-capacity.md), on [wait records](adr/wait-records.md) and on [cumulative feasibility](adr/cumulative-feasibility.md), the complexities of the activities and the names of the formerly unnamed fields are recorded and carried into the kernel, the procedures, the specification, the profiles, the modules and the references. The procedures are named `day-planning.md`, `week-planning.md`, `round-planning.md` and `season-planning.md`. Points for the author:
  - the decision on the [three-layer architecture](adr/three-layer-architecture.md) still has the status `proposed`, although it holds the ratified attachment of a module;
  - the records do not say by which field a request names its wait. The bootstrap commits its first endeavors by the step of commitment of the plannings, as the procedure of the [bootstrap](procedures/bootstrap.md) states.
- **Decisions of 2026-11-19.** The decision on [cycles, horizons and operations](adr/cycles-horizons-and-operations.md) generalizes the planning levels into cycles declared by the user, and renames the cycle the round and the strategic level the season. Its open questions include the cadence of the season, stated both as its period and as the recurrence rule of its task, and the notation of a rule of recurrence that counts the iterations of a named cycle. The amendments since generalize the rules and the names per cycle. One occurrence of a cycle is an iteration, and "period" names the length of an iteration. The current state comprises the record `horai:iteration@1` under `calendar/iterations/`, the parameters `stall_iterations` and `orphan_iterations`, the retirement of `cycle_length` and `ritual_durations`, and a weekly overhead reserve of `PT1H25M`. Each operation of a planning has a default procedure among the [procedures of the operations](procedures/operations/_index.md). The procedure of a planning composes the common policy with the procedures of the operations declared by its cycle. The merge of the phase and the stages of a deliverable is settled by the decision on [milestones and roadmaps](adr/milestones-and-roadmaps.md).
- **Outputs, aims, milestones and allocation.** Four decisions are recorded: [outputs and capital](adr/outputs-and-capital.md), [aims, criteria and thresholds](adr/aims-criteria-and-thresholds.md), [milestones and roadmaps](adr/milestones-and-roadmaps.md) and [allocation by target output and direction](adr/allocation-by-target-output-and-direction.md). The decision on [workstreams and direction](adr/workstreams-and-direction.md) is renamed and amended in place. These decisions are carried into the kernel notes, the profiles, the modules, the references and the [design overview](design-overview.md), and their names are recorded in the [explicit names](adr/explicit-names.md). The points that the author ratified afterwards are carried in the same notes:
  - the direction `maintains`, one direction per activity, the register of debt for every output, and the knowledge of a field;
  - the endeavor, with the shared rules stated on it, the aims on types only, and the two chains of charging, through the milestone;
  - the band on maintaining work, the cap `active_max` on endeavors, and the field `selections` of the log of plannings;
  - the budget of preparatory work by its predictability, no default floor on maintaining work, the threshold on an indicator and the `alert` of an indicator.

  The decisions of 2026-11-20 replace the deadlines on milestones only and the fields `not_committed` and `not_acknowledged` of the log of plannings. No question of this round remains open. The implementation debt is listed under the step "Implementation of the redesign" of the [plan of work](../TODO.md). One gap is decided by no record: the [mathematical mastery](modules/mathematical-mastery/_index.md) module attaches to *training* only, whereas the step *Recall* of its session is a task of *recalling*.
- **Decisions of 2026-11-20.** Two decisions are recorded: [dates and urgency](adr/dates-and-urgency.md) and [decisions and events](adr/decisions-and-events.md). The decisions on [workstreams and direction](adr/workstreams-and-direction.md), on [allocation by target output and direction](adr/allocation-by-target-output-and-direction.md), on [aims, criteria and thresholds](adr/aims-criteria-and-thresholds.md) and on [milestones and roadmaps](adr/milestones-and-roadmaps.md) are amended in place, and the [explicit names](adr/explicit-names.md) record their names. The round settles five points:
  - the dates: a deadline on a milestone or a task, naming its party, beside `scheduled_for`, `intended_by` and `ready_from`, the urgency, and the test of feasibility at every planning that declares *assess*;
  - the decisions: the acknowledgement as the understanding of a task, and the four decisions commit, defer, delegate and drop. The verb commit replaces the operation *admit* for endeavors, and the verb drop replaces stop, cancel, refuse and decline;
  - the events: every endeavor, work package and task records its events in `events`, and its status is computed from the last one;
  - the maintenance: the nature of an issue, its arrival in the field `trigger`, and the service of the work, with the reserve for repairs beside the band;
  - the aims: one list `aims` with `roles`, and the acceptance criterion on an indicator.

  These decisions are carried into the notes in the same round. No question of this round remains open. The implementation debt is listed under the step "Implementation of the redesign" of the [plan of work](../TODO.md), with every renamed field and the retired operation *admit*.
- **Standing outputs and endeavors.** The decision on [standing outputs and endeavors](adr/standing-outputs-and-endeavors.md) is recorded. The decision amends eight decisions in place, and replaces the decision on parties and derived deliverables for the field `derived_from` and its chains. Its rules are carried into the kernel, the procedures, the specification, the modules and the [design overview](design-overview.md):
  - the standing and one-shot deliverables, by `completes` on a type and on a deliverable, and the standard of every standing output;
  - the endeavor record `plan/endeavors/<id>.yml`, which names its standing output in `serves` and charges its hours to it, in place of the investment;
  - the side of the deliverables and the side of the assets, the flow of the endeavors and the stock of the standing outputs, the capital and the obligations;
  - the event `retired` of a standing output beside the event `dropped` of an effort, and a cap that counts the endeavors only;
  - the nature independent of completion, with the check of the acceptance criteria of an attainment, and the asset type `field-knowledge`;
  - the chains of derived deliverables, and the place of a derived deliverable while its source is active;
  - the reading of a past date in `proposed_for` as the next day planning, recorded in the decision on [dates and urgency](adr/dates-and-urgency.md).

  A second pass of the same day added six decisions to the record, and carries them into the kernel, the procedures, the specification and the profiles:
  - the test that separates an endeavor from a milestone, and the gate, a milestone at which the planning continues or drops its endeavor, stated on the [endeavor and milestone](kernel/objects/milestone.md#^boundary-test);
  - the types of endeavor, declared in `endeavors` on the type of a standing output and named by an endeavor record in `type`;
  - `completes: true` by default, standing outputs declared and not committed, and the event `retired` recorded by the planning whose cycle commits endeavors;
  - the cap, with the own place of a deliverable derived from a standing deliverable;
  - the count thresholds on a standing type, which count its endeavors, and the entry of the log of indicators, restated by the last pass below;
  - the nature independent of completion, with the mastery of one domain as an endeavor on the competence.

  The record of outputs, capital and investments is renamed [outputs and capital](adr/outputs-and-capital.md), and every link to it is reconciled.

  A third pass carries six amendments ratified by the author into the kernel, the procedures, the specification, the profiles and the design overview:
  - a gate reached triggers an unscheduled planning of the cycle that commits endeavors, stated on the [gate](kernel/objects/milestone.md#^gate);
  - the events of a standing output, stated on the [events of a standing output](kernel/objects/milestone.md#^standing-output-events);
  - a released asset keeps its record, which changes class, stated on the [release of an asset](kernel/objects/output.md#^release);
  - the optional field `type` of a count threshold, `{count, per, milestone, type}`, which names the type of endeavor counted;
  - a kind of party, such as `co-author` or `journal`, in `reached_by` of a template, resolved on each deliverable;
  - `attaches_to: none` for the reserve that serves requests and the reserve for repairs, `preparation_default` in the agent settings, and the signature of *training*, which produces `domain-competence`.

  The template of the type of endeavor `domain` of the research profile states its milestones as indicators at a level, with example values.

  A fourth pass carries the amendments of the author into the kernel, the procedures, the specification, the profiles and the design overview:
  - the pause of a standing output, which suspends its maintenance until the event `resumed`, and the event `released`, stated on the [events of a standing output](kernel/objects/milestone.md#^standing-output-events);
  - the operation *adjust*, run by the planning that a gate triggers when its decision changes the plan, stated on the [gate](kernel/objects/milestone.md#^gate);
  - the record of a released asset, which keeps its identifier and its events, moves to `plan/deliverables/` and names an aim on a type of standing deliverable, stated on the [release of an asset](kernel/objects/output.md#^release);
  - the kinds of party in `party_kinds` of the domain profile, merged as every term of the vocabulary, and the `kind` of each party;
  - the party that evaluates a role, in `evaluated_by`, and the indicators named by the acceptance criteria of an endeavor, stated on the [role](kernel/objects/role-and-aim.md#^role) and the [indicator](kernel/objects/role-and-aim.md#^indicator);
  - the scale of worth, the hours of high energy, the overrides of the parameters and the enabled mechanisms in the [agent settings](specification/agent-settings-record.md), and the values that each profile proposes for them.

  A fifth pass carries the points amended by the author into the kernel, the procedures, the specification, the profiles and the design overview:
  - the events `paused`, `resumed`, `released` and `retired`, recorded by the planning of the cycle that commits endeavors, stated on the [events of a standing output](kernel/objects/milestone.md#^standing-output-events);
  - the schema `horai:deliverable@1` and `completes: false` of a released record, stated on the [release of an asset](kernel/objects/output.md#^release);
  - the field `indicators` of an endeavor, and the default `indicators` of a standing type, stated on the [indicator](kernel/objects/role-and-aim.md#^indicator) and the [standard](kernel/objects/role-and-aim.md#^standard);
  - `evaluated_by` as a list of declared parties, stated on the [role](kernel/objects/role-and-aim.md#^role), with the evaluating parties of every role of the profiles except the roles of administrator;
  - the default kinds of party, in the [domain profile record](specification/domain-profile-record.md), and the two reports of `check` on a milestone resolved from a kind, stated on the [milestone](kernel/objects/milestone.md#^milestone);
  - the blocks of a reserve, among them the request window and the block of repairs, stated on the [blocks of a reserve](kernel/processes/capacity-allocation.md#^reserve-blocks).

  The author then settled the form of `attaches_to`: a key names a role, a set of types of asset or a direction, beside the keywords `overhead` and `none`, as the decision on [allocation by target output and direction](adr/allocation-by-target-output-and-direction.md) states.

  A last pass carries into the notes the amendments of 2026-11-20 to five decision records:
  - the field `decides` of a [gate](kernel/objects/milestone.md#^gate);
  - the entry `{on, declared_by, indicator, value}` of the [log of indicators](specification/log-record.md#^indicator-entry);
  - the merge of the default indicators of a type with those of an output, key by key;
  - the type `domain-competence` of every [competence of the agent](kernel/objects/output.md#^competence);
  - the six kinds of party shipped by the default domain profile, and the rejection by `check` of an undeclared kind and of an undeclared evaluator;
  - the length of a [block of repairs](kernel/processes/capacity-allocation.md#^reserve-blocks);
  - the record of a decision at a [gate](kernel/objects/milestone.md#^gate), an event for a change of state and the list `continued` for a decision to continue;
  - the singular name of a kind of party.

  The kinds declared by each profile, and the evaluators `[authority, accountant]` of the roles of administrator, await the review of the author.

  A batch opened on 2026-11-21 is recorded in the decision records and not yet in the notes:
  - each role lists `missions`, `delivers` and `served_by`, and an aim is optional and states criteria only, as the decision on [aims, criteria and thresholds](adr/aims-criteria-and-thresholds.md) states;
  - the keys `deliverables_of`, `asset_types` and `effect` of `attaches_to`, by the decision on [allocation by target output and direction](adr/allocation-by-target-output-and-direction.md);
  - the field `direction` renamed `effect`, by the decision on [workstreams and direction](adr/workstreams-and-direction.md);
  - the retirement of `preparation_default`, by the decision on the [fit of work to capacity](adr/fit-of-work-to-capacity.md).

  Two models of the batch stay open, and the notes are restated once both settle:
  - the work committed between two plannings, assessed in `.agent-tmp/assessment-entries-between-plannings.md`. The author analyzes models A and B. The term "commitment within an iteration", no condition of importance, and a blocker that inherits the date of delay of the work it blocks are ratified under model A. The attachment of the reserves, now `none`, waits for this model;
  - the allocation of time among the types of a role, assessed in `.agent-tmp/assessment-allocation-by-type.md`.

  The implementation debt is listed under the step "Implementation of the redesign" of the [plan of work](../TODO.md).
- **Members and delegation.** The decision on [members and delegation](adr/members-and-delegation.md) lists twelve open questions.
- **Schema of a task by activity.** The decision on [answers, decisions and outputs](adr/answers-decisions-and-outputs.md) binds groups of fields to activities through the domain profile. Whether Ekphrasis offers such fields from the value of `activity`, or the schema is generated from the profile, is unchecked.
- **Example aim of the teacher.** The aim "assessments of students" of the decision on [aims and targets](adr/aims-and-targets.md) still uses "assess"; the author chooses between "exam papers" and "grade sheets".
- **Dependencies across stores.** A task of horai cannot depend on a line of a task list, nor the reverse; the rule of Geonexus requires moving an action into one store first. A wider integration is deferred.
- **Rule of the minimums.** The profile check of a minimum for the streams that yield knowledge and competence names two values of `yields`, whereas the property it protects is work of deferred payoff that nothing triggers. The author has not decided whether to restate it; the decision on [buckets and capacity allocation](adr/buckets-and-capacity-allocation.md) lists it among its open questions. The decision on allocation retires the floors on activities. In place of the former floors on reading and watching, the decision on [standing outputs and endeavors](adr/standing-outputs-and-endeavors.md) declares the knowledge of a field as one asset type, `field-knowledge`.
- **Types of deliverable of the profiles.** The types and their defaults in the notes of the profiles, beyond the paper and the poster of the research profile, were proposed by an agent and await the review of the author. The roadmap templates of every profile, in place of the starting phases and the stages, also await that review. The values marked as proposals await the same review: the floors and ceilings on maintaining work, the buckets of the knowledge of the field, the caps `active_max` and the `alert` on the network of the research profile. The round of 2026-11-20 adds further proposals:
  - the reserve `repairs` of each profile;
  - the dates on tasks, the `intended_by` and the triggers of the maintaining tasks of the profiles;
  - the four types of endeavor of the platform and their templates, and the direction `improves` of *provisioning*;
  - the type of endeavor `release` of a library and of the type `software`, whose template opens on the gate "prototype running end to end", and the type of endeavor `domain` of the competence;
  - the kinds of party of each profile, such as `team-lead` of the platform, and the worth and the parameters proposed for a typical agent. No profile proposes a span of high energy;
  - the example parties of each `evaluated_by`, the kind `investor` of the solo founder, and the default `indicators` of the types `platform` and `course`.

  The research profile no longer holds the aim on the tools, the buckets `tools` and `tools-maintenance`, or the asset `tool-suite`. The code of a researcher is an intermediate output of the articles, and the freed share of 15% stays free. The types of endeavor of the consultant are not yet keyed in `endeavors`.

  The types of the thesis and of the manuscript carry the umbrella milestones of the research profile and of the sketch of the author, and no profile states them yet.
- **Lint baseline of the tests.** The tests hold 132 findings of pylint: 124 missing docstrings, as the tests are written without them, four long comment or docstring lines, and four others that predate the format change.

## Provenance

- The method: the notes of [docs/](_index.md), and the accepted decision records.
- The task lists of Geonexus, measured by a script of the ignored workspace `.agent-tmp/`, which also holds the proposals and the review sheet that preceded the first ratification.
- The [time-management course](references/time-management-course.md), and the account of the [phases of research](references/research-phases.md).
- The siblings consulted: Ekphrasis for forms built from schemas, Anagraphe for logical targets and generated indexes, Kleisis for the schema registry, Elenchos for the commit gate of Geonexus.

## Decision log

The decisions of the author are recorded in the accepted records of the [decision index](adr/_index.md). The latest are the decisions on [properties apart from the trigger](adr/properties-apart-from-the-trigger.md), on [dates, reviews and recurring tasks](adr/dates-reviews-and-recurring-tasks.md), on [request windows and stages](adr/request-windows-and-stages.md), on [uniform selection and recurrence](adr/uniform-selection-and-recurrence.md), on [parties, derived deliverables and the lifetimes of the profile](adr/parties-and-derived-deliverables.md), on [settings, profiles and records](adr/settings-and-profiles.md), on [the strategic review and the recurrence rules](adr/strategic-review-and-recurrence-rules.md), on [stores of actions and the life of a task](adr/stores-of-actions-and-task-life.md), on [keyed records, groups of fields and requests](adr/keyed-records-groups-and-requests.md), on [answers, decisions and outputs](adr/answers-decisions-and-outputs.md), on [roles, outputs and activities](adr/roles-outputs-and-activities.md), [workstreams and direction](adr/workstreams-and-direction.md), the [vocabulary of activities](adr/activity-vocabulary.md), [aims and targets](adr/aims-and-targets.md), [buckets and capacity allocation](adr/buckets-and-capacity-allocation.md), [members and delegation](adr/members-and-delegation.md), [plannings across cycles](adr/plannings-across-cycles.md), the [fit of work to capacity](adr/fit-of-work-to-capacity.md), [wait records](adr/wait-records.md), [cumulative feasibility](adr/cumulative-feasibility.md), [cycles, horizons and operations](adr/cycles-horizons-and-operations.md), [outputs and capital](adr/outputs-and-capital.md), [aims, criteria and thresholds](adr/aims-criteria-and-thresholds.md), [milestones and roadmaps](adr/milestones-and-roadmaps.md), [allocation by target output and direction](adr/allocation-by-target-output-and-direction.md), [dates and urgency](adr/dates-and-urgency.md), [decisions and events](adr/decisions-and-events.md) and [standing outputs and endeavors](adr/standing-outputs-and-endeavors.md). Each earlier record whose points they replace names them in a callout. For recurring work, the author chose a field `recurs` over clock entries that name a stream; the value `cycle` was added beside `daily` and `weekly` for the cycle planning. Two choices of the same session are recorded where they apply: every format keeps the version 1 until a first publication, and the loader reports a record of an unknown type instead of skipping it, but serves no migration of former formats.
