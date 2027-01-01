---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Endeavor
  - Status of an endeavor
  - Completion of an endeavor
  - Milestone
  - Boundary between an endeavor and a milestone
  - Gate
  - Type of an endeavor
  - Roadmap
  - Template of a roadmap
  - Rolling-wave planning
  - Signal of a stalled roadmap
  - Early milestone on the product
  - Paused endeavor
  - Umbrella milestone
  - Dropped endeavor
  - Retired standing output
  - Phase
---
# Endeavor and milestone

> [!QUESTION] Goal: which bounded efforts are committed and completed, and which checkable states lead each of them to its end, so that each work package is created only once its scope can be stated?

## Endeavor

An **endeavor** is a bounded effort, committed, with acceptance criteria, a roadmap of milestones and a completion. An endeavor takes one of two forms, as the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) states: ^endeavor

- a one-shot [deliverable](role-and-aim.md#^deliverable), whose record fuses the output with its single endeavor;
- an [endeavor record](output.md#^endeavor-record), which names a [standing output](output.md#^standing) in `serves`: a standing deliverable or an asset.

The rules shared by both forms are stated once, on the endeavor. Two of these rules are stated in other notes, and the others in the sections below:

- **Commitment.** An endeavor becomes active when the planning of the cycle that commits endeavors commits it, by the [commitment of endeavors](../processes/plannings.md#^endeavor-commitment).
- **Cap.** An active endeavor takes a place under the [cap](bucket.md#^cap) of its bucket of the outer side, when that bucket states one. A standing output takes no place.

The charge differs between the two forms. A one-shot deliverable is its own target output, whereas an endeavor record charges its hours to the standing output served, as the [chains of charging](work-hierarchy.md#^chains) state.

## Endeavor or milestone

The decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) separates an endeavor from a milestone by two conditions. A bounded effort is an endeavor when both conditions hold: ^boundary-test

- the planning can commit the effort, pause it or drop it on its own;
- the effort completes with its own acceptance criteria.

Otherwise, the effort is a milestone of the endeavor that it advances. For example, a prototype built only toward a release is a milestone of that release, whereas a spike that decides whether to release is an endeavor of its own.

A milestone may be a **gate**, at which the planning decides whether the endeavor continues. The field `decides` of the milestone marks a gate. That field lists the decisions put to the planning, among `continue`, `pause`, `reduce` and `drop`, as the decision on [milestones and roadmaps](../../adr/milestones-and-roadmaps.md) states, and `check` rejects any other value. For example, the prototype built toward a release is a gate of that release, and states `decides: [continue, drop]`. A pilot whose scope may shrink states `decides: [continue, reduce, drop]`. When a gate is reached, it triggers an [unscheduled planning](../processes/plannings.md#^unscheduled-planning) of the cycle that commits endeavors, the season by default. That planning records its decision. A decision to pause, to reduce or to drop the endeavor is recorded as the event `paused`, `reduced` or `dropped` of the endeavor. A decision to continue leaves the state of the endeavor unchanged: the entry of the planning in the log of plannings lists the endeavor under `continued`, and the endeavor records no event. When that decision changes the plan, the planning also runs the operation [adjust](../../procedures/operations/adjust.md). ^gate

## Type of an endeavor

Every endeavor reads the template of its [roadmap](#^roadmap) from a type, as the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) states. The type is found by the form of the endeavor: ^endeavor-type

- **One-shot deliverable.** The type of a one-shot deliverable is also the type of its endeavor.
- **Endeavor record.** The type of a standing output, a standing deliverable type or a type of asset, may declare in `endeavors` the types of the endeavors on its outputs, and need not declare any. A type of deliverable may also declare `endeavors` for its deliverables marked `completes: false`, and declares none for its one-shot deliverables. Each type of endeavor states the defaults that a type of deliverable states: its template in `milestones`, its `predictability`, its prior margin and its typical acceptance criteria. A type declares several types of endeavor where its endeavors differ, such as the migrations and the permission schemes of a platform. A type whose endeavors do not differ declares one type of endeavor, such as the release of a library.
- **Choice of the type.** An endeavor record names its type of endeavor in its field `type`. An endeavor record without a type states its own milestones.

A link between two endeavors uses `depends_on` or `derived_from`.

## Milestone

A **milestone** is a checkable state of an endeavor, such as an article submitted to a journal or a minimal version of a tool. A milestone is a point and not work: the work toward it is stated in [work packages](work-package.md). The rules are stated in the decision on [milestones and roadmaps](../../adr/milestones-and-roadmaps.md). ^milestone

A milestone states its properties under the field names below:

- `id`, its key within the roadmap;
- `acceptance_criteria`, the state to check, written by the user, in the field that endeavors and work packages also use. A criterion may be an indicator at a level, read from the log of indicators, as the [kinds of criterion](role-and-aim.md#^acceptance-on-indicator) state;
- `reached_by`, the performer that reaches the milestone: `agent` for the work of the agent, or the key of a party, such as a journal that decides on a submission. `tracking` checks that key as every other key of a party, as the decision on [parties](../../adr/parties-and-derived-deliverables.md) states. In the template of a type, `reached_by` may name a kind of party, such as `co-author` or `journal`. Each deliverable resolves that kind to one of its declared parties. The domain profile declares the kinds of party in `party_kinds`, as the decision on [milestones and roadmaps](../../adr/milestones-and-roadmaps.md) states, and the default kinds are stated in the [domain profile record](../../specification/domain-profile-record.md#^party-kinds). A party may omit its `kind`. The check of `planning` rejects a `kind` that names no declared kind. That check requires a `kind` on a party to which a deliverable resolves a kind, as the decision on [tracking and planning](../../adr/tracking-and-planning.md#^party-kind) states. That check also reports a milestone of a deliverable whose `reached_by` still names a kind, or names a party whose kind differs from the kind written in the template;
- optionally, a [`deadline`](deadline.md#^deadline-placement), a [`scheduled_for` and an `intended_by`](deadline.md#^other-dates);
- optionally, a [`predictability`](appetite.md#^predictability-classes), overriding the predictability of the type for the work packages that reach the milestone;
- optionally, an `estimate`, the prior estimate of the work that reaches the milestone, an ISO 8601 duration. The hours charged [through the milestone](work-hierarchy.md#^milestone-charge) are read against that estimate;
- optionally, `decides`, the decisions put to the planning when the milestone is reached; the field marks a [gate](#^gate);
- `reached_on`, formerly `reached`, the date at which the acceptance criteria hold, empty until then.

The fields `scheduled_for`, `predictability`, `estimate` and `decides` belong to `planning`, and belong to the group `planning` of the milestone. The fields `id`, `acceptance_criteria`, `reached_by`, `deadline`, `intended_by` and `reached_on` belong to `tracking`, as the decision on [tracking and planning](../../adr/tracking-and-planning.md#^owners) states. The owner of the `depends_on` of an umbrella milestone remains open.

A deadline shared by several endeavors is placed on an **umbrella milestone**. For example, a thesis is a deliverable of its own, whose milestone `submitted` carries the date. That milestone depends on the milestones of the chapters through `depends_on`, so that the test of feasibility sums their remaining estimates. A runway, the date at which a resource is exhausted, is placed on the milestone on which the survival of the work depends, such as the first sale of an offer. ^umbrella-milestone

## Roadmap

The **roadmap** of an endeavor is its ordered list of milestones, stated in its field `milestones`. The [type of the endeavor](#^endeavor-type) gives a **template** of the roadmap in the same field, and an endeavor record without a type states its own list. The instance holds its own list from its commitment. A loop, such as a second round of revision, appends a repeated milestone to the roadmap of the instance. The word "roadmap" names the list in prose only. The field takes the plural of its items, as `work_packages` and `tasks` do. ^roadmap

## Rolling-wave planning

Under **rolling-wave planning**, the work packages of a roadmap are created only for its next milestone. Therefore, each work package aims at a state whose scope can already be stated: the work packages that revise an article are created once the review has fixed their scope. ^rolling-wave

- **Prior estimates.** The later milestones may state, in `estimate`, prior estimates of the work that reaches them. The [test of feasibility](../processes/imposed-deadlines.md#^feasibility-test) of deadlines counts these estimates in the work that must be done before each deadline.
- **Every endeavor.** The cycles that commit work packages commit those of every endeavor.

## Wait for a party

When a party must reach the next milestone, such as a journal that must decide on a submitted article, a [wait](external-party.md#^waiting) is open. The open wait exempts the roadmap from the signal of a stalled roadmap.

## Signal of a stalled roadmap

The planning of the cycle that commits the work packages, the [round planning](../../procedures/round-planning.md) by default, lists an endeavor for a decision when two conditions hold. ^stall-signal

- Its roadmap has reached no milestone over `stall_iterations` iterations of that cycle.
- The endeavor waits on no party.

For each listed endeavor, the planning records one of four outcomes:

- **reconsider**: the roadmap is reconsidered, or a [checkpoint](appetite.md#^checkpoint) is taken;
- **focus**: the planning commits work toward the next milestone of the endeavor;
- **pause**: the endeavor is paused;
- **drop**: the endeavor is dropped.

## Events and status

An endeavor keeps its history in its list `events`, as every record of the plan does by the [events of a record](work-hierarchy.md#^events). No endeavor stores a status: its status is computed from its last event, as the decision on [decisions and events](../../adr/decisions-and-events.md) states. Five events mark the life of an endeavor: ^computed-status

- **Committed.** The event `committed` makes the endeavor active, for as long as it lasts. Before that event, the endeavor waits for its commitment.
- **Paused.** The event `paused` keeps the milestones of the endeavor and frees its place under the [cap](bucket.md#^cap) of its bucket. The planning of the cycle that commits endeavors, the season planning by default, offers the endeavor again.
- **Resumed.** The event `resumed` ends the pause, as on every record that admits `paused`. The user records `paused` and `resumed` with the commands of `tracking`, and a planning may record them as well, by the rule on the [owner of an event](../../adr/tracking-and-planning.md#^event-owner).
- **Dropped.** The event `dropped` ends the endeavor permanently, started or not, and the endeavor keeps its history. The event `started` records whether work began. The user drops an endeavor with the command `drop`, or a planning drops it by the [rule of the drop](../processes/plannings.md#^drop), and the event states its `reason`.
- **Completed.** The event `completed` records that the acceptance criteria of the endeavor hold, and its date `on` dates the completion. The date `completed` of the record is retired.

An endeavor ends by `dropped` or by `completed`, and never by `retired`.

A [standing output](output.md#^standing), a standing deliverable or an asset, also keeps a list `events`, which admits only `created`, `paused`, `resumed`, `released` and `retired`, as the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) states. The commitment and the drop apply to the endeavors on the output, and never to the output itself. The user records the events `paused`, `resumed`, `released` and `retired` with the commands of `tracking`, as the decision on [tracking and planning](../../adr/tracking-and-planning.md#^event-owner) states. The planning of the cycle that commits endeavors, the season planning by default, may record them as well. ^standing-output-events

- **Paused.** The event `paused` suspends the maintenance of the output. While the output is paused, no endeavor on it is committed, no maintaining work is planned for it, and its standard and its alerts are not checked. An urgent repair of the output still draws on the [reserve for repairs](bucket.md#^maintenance-band).
- **Resumed.** The event `resumed` ends the pause.
- **Released.** The event `released` records the [release of an asset](output.md#^release), from which the record of the asset is a standing deliverable.
- **Retired.** The event `retired` ends the output when its service ends, such as a platform handed over or a tool abandoned after use.

## Early milestone on the product

The template of each type places an **early milestone on the product** near its start. The acceptance criteria of that milestone check a state of the product itself or a test of its final performance, and not a state of its preparation. ^early-milestone

- The argument plan of an article is an early milestone of the article.
- A first exercise sheet is an early milestone of a course.
- A minimal version of a tool that runs end to end is an early milestone of the endeavor that creates the tool.
- The first exercises solved in a domain being learned are an early milestone of the endeavor that raises that competence.

The early milestone follows the [product-first methods](../../references/product-first-methods.md). These methods fix an early, whole state of the product, or a test of it, before the preparatory work. The early milestone bounds the scope of the preparatory work. The budget of that work follows its [predictability](appetite.md#^predictability-classes), as any budget does: an estimate for routine work, and an appetite for exploratory work. A consumed estimate ends in a checkpoint. The signal of a stalled roadmap catches a roadmap that stops advancing.

## Retired phase

The phase of a deliverable is retired, with its values exploration, validation and delivery. The stages of a type, the command `horai stages` and the exploration as an object of its own are retired with it. The uncertainty of the route is stated by the predictability of each work package. The properties of a stage move to the milestone, and an exploration becomes a [work package that states a question](work-package.md#^question-work-package), as the decision on [milestones and roadmaps](../../adr/milestones-and-roadmaps.md) states.
