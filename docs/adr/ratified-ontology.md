---
tags:
  - decision
status: accepted
created: 2026-11-13
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Ratified ontology
  - Objects of horai
---
# Ratified ontology

> [!QUESTION] Goal: which objects does `horai` manipulate, so that the record formats and the code are built on a set that the author has ratified?

> [!WARNING] Partly replaced
> The decision on [decisions and events](decisions-and-events.md) replaces the admission of a deliverable or of a work package into the plan by its commitment.
>
> The decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) replaces the investment by the endeavor. A record `plan/endeavors/<id>.yml` holds each endeavor on a standing output, a standing deliverable or an asset. Its field `serves` names that output.

## Decision

The author ratifies the objects below, with the changes stated for each.

- **Classification.** Work is classified by roles, by the output class and by the workstream, as the decisions on [roles, outputs and activities](roles-outputs-and-activities.md), on [outputs and capital](outputs-and-capital.md) and on [workstreams and direction](workstreams-and-direction.md) state. Work receives its time through buckets, as the decisions on [buckets and capacity allocation](buckets-and-capacity-allocation.md) and on [allocation by target output and direction](allocation-by-target-output-and-direction.md) state. The streams, with their roles and their regimes, are retired. The *cycle* kept its name, until the decision on [cycles, horizons and operations](cycles-horizons-and-operations.md) renamed it the round.
- **Levels of work.** A [role](roles-outputs-and-activities.md), an [aim](aims-criteria-and-thresholds.md), a deliverable, an asset, an [investment](outputs-and-capital.md), a [milestone](milestones-and-roadmaps.md), a work package, and a task. A work package serves the deliverable, the asset or the overhead that it names, or no parent. An *item* is a work package; a work package states an output or, in its place, a question. A task serves one work package, or the [overhead](stores-of-actions-and-task-life.md) for a loose task of an activity of the overhead, or no parent for any other loose task.
- **Time.** The round, the week, the block, the window and the marks of the day. The *block*, formerly the theme, is a contiguous span of a day, and `theme_length` becomes `block_length`. A block is labelled with one bucket of the outer side or with the overhead, or is left general. The reserve that serves requests is placed in request windows between blocks, as the decision on [buckets and capacity allocation](buckets-and-capacity-allocation.md) states.
- **Capture.** The inbox, the ideas file and the archive, as the [capture record](../specification/capture-record.md) states.
  - The week planning empties the inbox: each entry becomes a task, an entry of the ideas file, or nothing. The holding file and the field `held_since` are retired.
  - The ideas file holds the deliverables and work packages not yet admitted, and the readings not yet committed, reviewed at the season planning and never archived.
  - The orphan rule counts iterations of the cycle that commits the work packages, the round by default. At each planning of that cycle, a one-off loose task that no planning has committed for `orphan_iterations` iterations goes to the archive, unless it waits on a party, or another open task depends on it.
- **Observation.** Three entries of the [log record](../specification/log-record.md):
  - the *clock entry*, which replaces the time entry: the tool writes one when the agent marks the start or the stop of a task. The *time spent* per task and per day is computed from the clock entries and stored nowhere, and the close of the day prompts for the spans left unmarked;
  - the *decision entry*, formerly the outcome entry, whose rationale is required except for `done`;
  - the *deviation entry*, formerly the finding entry.

  The evidence note is removed, as redundant with the decision entries. A [weekly report](../kernel/processes/feedback.md#^weekly-report), computed from the decisions and the completed tasks, replaces it for any reader.
- **Appointments.** A dated appointed block is an *appointment*, recorded as soon as it is known. Its preparation is a task linked to it, which draws on a duration stated on the appointment.
- **Configuration.** The profile, and an [availability record](../specification/typical-week-record.md) kept apart from it.
- **Identifiers.** The identifier of a task is the slug of its title, fixed at creation.
- **Options.**
  - **Imposed deadlines:** the kinds `hard` and `soft` only. The exhaustion of a resource is a `hard` deadline whose date the agent revises.
  - **External parties and waits, delegation, reactive work:** ratified as stated.
  - **Tooling control:** ratified without the rule *manual first*, so a means may be built at its first need.
  - **Graph of work packages, formerly the milestone graph, calibration, quantified valuation and the availability model:** ratified as stated.
- **Modules.** The modules [bibliography](../modules/bibliography/_index.md) and [mathematical mastery](../modules/mathematical-mastery/_index.md) are examples, on which no rule of the kernel depends. Four further examples are proposed for the research profile: writing, delegation, meeting preparation, and experiments and simulations.

## Constraints that decide the changes

- **A distinction must change a computation or a behavior.** The regimes `calendar` and `committed` both describe a block fixed by a party with its preparation, and the notes left the duration of a meeting unassigned.
- **A term must name its object.** A theme names a practice, not a span of time. A finding names the result of a check as well as a deviation from a policy. Enablement, sensing, interface and capability name an effect, a metaphor or an attribute, and not the work of their role.
- **A record must not restate another.** A written evidence note restates the rationales of the decisions of its week.

## Options weighed

- **The kind `resource`, with a date computed from a rate of consumption.** Rejected: a date revised by hand serves the same use, with one kind fewer.
- **The rule *manual first*.** Rejected: the count of manual repetitions delays a means that the agent already judges worth building.
- **Evidence note kept as an option.** Rejected for the third constraint.
- **A holding file for tasks without a parent.** Rejected: no step placed its tasks, and its expiry missed the uncommitted loose tasks, which are the tasks that pile up.

## Consequences

- This record supersedes the decision on the [weekly note](weekly-note.md), and the parts of the decisions on [additional dimensions](additional-dimensions.md) and on [cumulative feasibility](cumulative-feasibility.md) that introduced the regime `committed` and the kind `resource`.
- The option *committed capacity* is removed: appointed blocks belong to the core.
- The record formats are decided next, on this set of objects.
