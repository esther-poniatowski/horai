---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Endeavor
  - Status of an endeavor
  - Completion of an endeavor
  - Milestone
  - Roadmap
  - Template of a roadmap
  - Rolling-wave planning
  - Signal of a stalled roadmap
  - Early milestone on the product
  - Paused endeavor
  - Umbrella milestone
  - Dropped endeavor
  - Phase
---
# Endeavor and milestone

> [!QUESTION] Goal: which bounded efforts are committed and completed, and which checkable states lead each of them to its end, so that each work package is created only once its scope can be stated?

## Endeavor

An **endeavor** is a [deliverable](role-and-aim.md#^deliverable) or an [investment](output.md#^investment): a bounded effort, committed, with acceptance criteria and a roadmap of milestones. The rules shared by deliverables and investments are stated once, on the endeavor, as the decision on [outputs, capital and investments](../../adr/outputs-capital-and-investments.md) states. Two of these rules are stated in other notes, and the others in the sections below: ^endeavor

- **Commitment.** An endeavor becomes active when the planning of the cycle that commits endeavors commits it, by the [commitment of endeavors](../processes/plannings.md#^endeavor-commitment).
- **Cap.** An active endeavor takes a place under the [cap](bucket.md#^cap) of its bucket of the outer side, when that bucket states one.

The charge differs between the two kinds of endeavor. A deliverable is its own target output, whereas an investment charges its hours to its asset, as the [chains of charging](work-hierarchy.md#^chains) state.

## Milestone

A **milestone** is a checkable state of an endeavor, such as an article submitted to a journal or a minimal version of a tool. A milestone is a point and not work: the work toward it is stated in [work packages](work-package.md). The rules are stated in the decision on [milestones and roadmaps](../../adr/milestones-and-roadmaps.md). ^milestone

A milestone states its properties under the field names below:

- `id`, its key within the roadmap;
- `acceptance_criteria`, the state to check, written by the user, in the field that endeavors and work packages also use. A criterion may be an indicator at a level, read from the log of indicators, as the [kinds of criterion](role-and-aim.md#^acceptance-on-indicator) state;
- `reached_by`, the performer that reaches the milestone: `agent` for the work of the agent, or the key of a party, such as a journal that decides on a submission;
- optionally, a [`deadline`](deadline.md#^deadline-placement), a [`scheduled_for` and an `intended_by`](deadline.md#^other-dates);
- optionally, a [`predictability`](appetite.md#^predictability-classes), overriding the predictability of the type for the work packages that reach the milestone;
- optionally, an `estimate`, the prior estimate of the work that reaches the milestone, an ISO 8601 duration. The hours charged [through the milestone](work-hierarchy.md#^milestone-charge) are read against that estimate;
- `reached_on`, formerly `reached`, the date at which the acceptance criteria hold, empty until then.

A deadline shared by several endeavors sits on an **umbrella milestone**. For example, a thesis is a deliverable of its own, whose milestone `submitted` carries the date. That milestone depends on the milestones of the chapters through `depends_on`, so that the test of feasibility sums their remaining estimates. A runway, the date at which a resource is exhausted, sits on the milestone on which the survival of the work depends, such as the first sale of an offer. ^umbrella-milestone

## Roadmap

The **roadmap** of an endeavor is its ordered list of milestones, stated in its field `milestones`. The type of a deliverable, or the type of the asset of an investment, gives a **template** of the roadmap in the same field, and the instance holds its own list from its commitment. A loop, such as a second round of revision, appends a repeated milestone to the roadmap of the instance. The word "roadmap" names the list in prose only. The field takes the plural of its items, as `work_packages` and `tasks` do. ^roadmap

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

An endeavor keeps its history in its list `events`, as every record of the plan does by the [events of a record](work-hierarchy.md#^events). No endeavor stores a status: its status is computed from its last event, as the decision on [decisions and events](../../adr/decisions-and-events.md) states. Four events mark the life of an endeavor: ^computed-status

- **Committed.** The event `committed` makes the endeavor active, for as long as it lasts. Before that event, the endeavor waits for its commitment.
- **Paused.** The event `paused` keeps the milestones of the endeavor and frees its place under the [cap](bucket.md#^cap) of its bucket. The planning of the cycle that commits endeavors, the season planning by default, offers the endeavor again.
- **Dropped.** The event `dropped` ends the endeavor for good, and the endeavor keeps its history. An endeavor is dropped only by a decision of a planning, by the [rule of the drop](../processes/plannings.md#^drop), and the event states its `reason`.
- **Completed.** The event `completed` records that the acceptance criteria of the endeavor hold, and its date `on` dates the completion. The date `completed` of the record is retired.

## Early milestone on the product

The template of each type places an **early milestone on the product** near its start. The acceptance criteria of that milestone check a state of the product itself or a test of its final performance, and not a state of its preparation. ^early-milestone

- The argument plan of an article is an early milestone of the article.
- A first exercise sheet is an early milestone of a course.
- A minimal version of a tool that runs end to end is an early milestone of the investment that creates the tool.
- The first exercises solved in a domain being learned are an early milestone of the investment that raises that competence.

The early milestone follows the [product-first methods](../../references/product-first-methods.md). These methods fix an early, whole state of the product, or a test of it, before the preparatory work. The early milestone bounds the scope of the preparatory work. The budget of that work follows its [predictability](appetite.md#^predictability-classes), as any budget does: an estimate for routine work, and an appetite for exploratory work. A consumed estimate ends in a checkpoint. The signal of a stalled roadmap catches a roadmap that stops advancing.

## Retired phase

The phase of a deliverable is retired, with its values exploration, validation and delivery. The stages of a type, the command `horai stages` and the exploration as an object of its own are retired with it. The uncertainty of the route is stated by the predictability of each work package. The properties of a stage move to the milestone, and an exploration becomes a [work package that states a question](work-package.md#^question-work-package), as the decision on [milestones and roadmaps](../../adr/milestones-and-roadmaps.md) states.
