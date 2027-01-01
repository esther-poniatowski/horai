---
tags:
  - decision
status: accepted
created: 2026-11-19
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Milestones and roadmaps
  - Milestone
  - Roadmap
  - Rolling-wave planning
  - Signal of a stalled deliverable
  - Early milestone on the product
---
# Milestones and roadmaps

> [!QUESTION] Goal: how is the way of an endeavor to its end recorded, so that one mechanism plans every kind of work, and work packages are created only when their scope can be stated?

The decisions on [appointments and stages](appointments-and-stages.md) and on [request windows and stages](request-windows-and-stages.md) state the former design. A deliverable carried a [phase](phase-dependent-planning.md): exploration, validation or delivery. Its type listed stages, each with the phase from which the stage exists. A review of the proposals of the author found five defects:

- **Two objects under the name milestone.** A work package was called a milestone toward its parent, and a milestone longer than an iteration was cut into several work packages. "Work package" named a budgeted set of tasks, and lacked the idea of a remarkable step.
- **The phase and the stages stored one progression twice,** and missed the states of the life of a product, such as submitted, under review, published or released.
- **The test of the phase was ambiguous.** "Is the result stated?" mixes whether the target is stated with whether the route is known. The proof of a stated theorem has a stated target and an unknown route, and learning a domain of mathematics establishes results already known to others. The variable read by the rules is the uncertainty of the route. The predictability of a work package already states that uncertainty.
- **Stages were created too early or forbidden.** A stage became a work package when its deliverable entered the phase of the stage, so the revision of an article received a budget before any review fixed its scope. No stage could belong to exploration, although five profiles list exploratory steps, such as a spike and its decision.
- **The stall rule stopped deliverables blindly.** When the phase of a deliverable had not advanced over two rounds, the deliverable was stopped. An article under review for three months keeps its phase, and so does an article that moves from draft to submission over six months.

## Decision

- **Milestone.** A **milestone** is a checkable state of an [endeavor](outputs-and-capital.md): a one-shot deliverable, or an endeavor on a standing output. A milestone states, under these field names:
  - `id`, its key within the roadmap;
  - `acceptance_criteria`, the state to check, written by the user, in the field that endeavors and work packages also use;
  - `reached_by`: `agent` for the work of the agent, or the key of a party, such as a journal that decides on a submission. In a template of a type, `reached_by` may name a kind of party, such as `co-author` or `journal`, which each deliverable resolves to one of its declared parties, as the bullet on the kinds of party states;
  - optionally, a `deadline`, a `scheduled_for` and an `intended_by`, as the decision on [dates and urgency](dates-and-urgency.md) states. The deadline of an endeavor is the deadline of its last milestone, and a work package derives the earliest deadline of its tasks;
  - optionally, a `predictability`, overriding the predictability of the type for the work packages that reach the milestone;
  - optionally, an `estimate`, the prior estimate of the work that reaches the milestone;
  - optionally, `decides`, which marks a [gate](standing-outputs-and-endeavors.md) and lists the decisions that the planning takes when the milestone is reached: `continue`, `pause`, `reduce` or `drop`. A prototype states `[continue, drop]`, and a pilot whose scope may shrink states `[continue, reduce, drop]`; `check` rejects any other value;
  - `reached_on`, the date at which the acceptance criteria hold, empty until then.
- **Kinds of party.** The domain profile declares the kinds of party in `party_kinds`, and a party of the file of the parties may name its `kind`, which `planning` requires on a party that a deliverable resolves from a kind, as the decision on [tracking and planning](tracking-and-planning.md#^party-kind) states. Like every term of the vocabulary, the kinds of the default domain profile and of the profiles merged into a plan are starting points: the domain profile of the plan adds kinds, renames them or removes them. The default domain profile ships exactly the kinds `supervisor`, `team`, `client`, `editor`, `reviewer` and `user`. Each profile adds the kinds of its domain in its own domain profile, such as `student` for a teacher. A kind is named in the singular, since it classifies one party: a party that stands for several persons, such as the co-authors of an article, takes the kind of its members, `co-author`. The check of `planning` rejects a `kind` that names no declared kind. `check` also reports a milestone of a deliverable whose `reached_by` still names a kind, or names a party whose kind differs from the kind of its template.
- **A deadline across several endeavors** is placed on an umbrella milestone. A thesis is a deliverable of its own, whose milestone `submitted` carries the date and depends on the milestones of its chapters through `depends_on`, so that the test of feasibility sums their remaining estimates. A runway, the date at which a resource is exhausted, is placed on the milestone on which the survival of the work depends, such as the first sale of an offer.
- **Roadmap.** The **roadmap** of an endeavor is its ordered list of milestones, stated in its field `milestones`. The type gives a template of the list in the same field, and the instance holds its own list from its commitment. A loop, such as a second round of revision, appends a repeated milestone to the roadmap of the instance. Completion belongs to the endeavors: an endeavor completes when its acceptance criteria hold, whereas a standing output never completes, as the decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) states.
- **Work package.** A **work package** is a set of tasks with one budget, aimed at the next milestone of its parent. The work package names that milestone in its field `milestone`. A work package is finished within one iteration of the cycle that commits it, the round by default. Its budget is an estimate or an [appetite](variance-classes.md), by its predictability. Its acceptance criteria name an output, or a question to answer. When a work package states a question, it takes an appetite.
- **Charging through the milestone.** When a work package names a milestone, its hours add up under that milestone, which then reads the time spent reaching it, against its `estimate`, a duration in ISO 8601. A work package that names no milestone, such as maintaining work on a standing output, charges its parent directly.
- **Budget of preparatory work.** The budget of preparatory work follows its predictability, as any budget does: an estimate for routine work, which ends in a checkpoint when it is consumed, and an appetite for exploratory work. The early milestone on the product bounds the scope of the preparation, and the signal of a stalled roadmap catches a roadmap that stops advancing.
- **Rolling-wave planning.** The work packages of a roadmap are created only for its next milestone. The roadmap lists the later milestones, with prior estimates of the work that reaches them. The test of feasibility of deadlines counts those estimates in the work that must be done before each deadline. The cycles that commit work packages commit the work packages of every endeavor alike.
- **Wait.** A [wait](wait-records.md) is open while a party must reach the next milestone, such as between submission and decision.
- **Retired.** Three objects are retired:
  - the phase of a deliverable, with the distinction between exploration and exploitation;
  - the stage, whose properties move to the milestone;
  - the exploration as an object of its own, since it is a work package that states a question.

  The graph of work packages covers the work packages that exist, without a scope by phase.
- **Signal of a stalled roadmap.** An endeavor is listed for a decision when it has reached no milestone over `stall_iterations` iterations and waits on no party. The planning of the cycle that commits the work packages, the round by default, draws this list. The planning records one of four outcomes:
  - reconsider the roadmap, or take a checkpoint;
  - focus, by committing work toward the next milestone;
  - pause the endeavor;
  - drop the endeavor.

  The user drops an endeavor with the command `drop`, and a planning drops it by a decision, as the rule on the [owner of an event](tracking-and-planning.md#^event-owner) states. When no adjustment can meet the deadlines of an endeavor, the planning of the cycle that commits endeavors, the season by default, decides whether to drop it; when the test of feasibility fails between two such plannings, it triggers an unscheduled planning of that cycle. A paused endeavor keeps its milestones, frees its place under the cap of its bucket, and is offered again at the planning that commits endeavors. Its status, like that of every record, is computed from its events, as the decision on [decisions and events](decisions-and-events.md) states.
- **Early milestone on the product.** The template of each type places a milestone near its start. The acceptance criteria of that milestone check a state of the product itself or a test of its final performance, and not a state of its preparation. Examples of an early milestone on the product are:
  - the argument plan of an article;
  - a first exercise sheet;
  - a minimal version of a tool that runs end to end;
  - the first exercises solved in a domain being learned.

  The work that precedes this milestone is bounded by its budget and by the checkpoint.

## Constraints that decide the design

- **A milestone is a point and not work.** PMI, PRINCE2 and Horizon Europe define a milestone as a significant point or event, whereas a GitHub milestone is a dated container of issues. These definitions are stated from the assessment of the terms, and no reference note documents them yet. The decision follows the first sense, and states the work toward a milestone in work packages.
- **A scope is planned when it can be stated.** Rolling-wave planning details the near work and keeps the later work at a coarse grain (PMBOK, stated from memory and unchecked).
- **The early state of a product directs its preparation.** The paper written first, the walking skeleton and backward design each fix an early, whole state of the product, or a test of it, before the preparatory work. The note on [product-first methods](../references/product-first-methods.md) states this property of the three methods.
- **A rule reads a recorded fact.** The dates at which milestones are reached and the open waits are recorded, whereas the progress of a phase was a judgment.

## Options weighed

- **"Milestone" for the budgeted unit.** Rejected: the references define a milestone as a point, and the budgeted unit keeps its name.
- **Stages as the primitive, each declaring its phase, its gate and its waits.** Rejected: the milestones fix the stretches between them, can be checked, carry the deadlines and are counted by the aims.
- **A field `gate: true`.** Rejected by the author in favour of `decides`, which lists the decisions put to the planning.
- **The kinds of party as examples, or a default list that holds the kinds of every profile.** Rejected by the author: `check` resolves the kinds of the shipped list before the user declares any, and that list keeps the kinds common to every domain.
- **A kind of party read in its singular and its plural forms.** Rejected by the author: `check` would need a rule of plurals, whereas one grammatical form for the kinds keeps exact matching.
- **A span between two milestones as an object.** Rejected: once the properties are placed on the milestone, nothing remains to record on the span.
- **The phase reduced to two values, exploration and exploitation, on each milestone.** Rejected by the author: no rule reads the distinction that predictability does not already read.
- **A drop of the stalled deliverable by rule.** Rejected by the author: the signal calls for a decision, and that decision may also be to focus on the deliverable.
- **A deadline on a work package.** Rejected by the author: a date imposed from outside concerns a checkable state, a milestone, and the feasibility test then reads the deadlines in one place.
- **An appetite on routine preparatory work.** Rejected by the author: an estimate already ends in a checkpoint, and an appetite would replace a calibrated estimate by an arbitrary time box.
- **`roadmap` as the name of the list.** Rejected: the register names a list after its items, such as `work_packages`, `tasks` and `waits`. "Roadmap" names the list in prose.
- **`held` for a deliverable set aside.** Rejected by the author: the term does not say that the deliverable may be resumed.

## Consequences

- The decisions on [phase-dependent planning](phase-dependent-planning.md), on [appointments and stages](appointments-and-stages.md) and on [request windows and stages](request-windows-and-stages.md) are replaced on the phase and the stages.
- The command `horai stages` is retired with the stages; the creation of the work packages of the next milestone is implementation work.
- The type of a deliverable states its roadmap template in place of its starting phase and its stages, in the six profiles.
- The decision on [explicit names](explicit-names.md) records the new names.
- The decisions on [dates and urgency](dates-and-urgency.md) and on [decisions and events](decisions-and-events.md) amend this decision in place: the dates of a milestone, the four outcomes of the signal of a stalled roadmap, and the events.
- The commitment on [planning](../kernel/foundations/commitments.md) that depended on the phase becomes "planning follows the next milestone", as ratified by the author.
- The view of the plan named "Roadmap" is renamed "Milestones", so that the term names one object.
- The decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) amends this decision in place: the milestones and the roadmap belong to the endeavor record, and completion to the endeavors.
- This decision is amended in place on 2026-11-20: the field `decides` of a gate, the shipped list of kinds of party with the rejection by `check` of an undeclared kind, and the singular name of a kind.
