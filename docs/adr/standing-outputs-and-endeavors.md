---
tags:
  - decision
status: accepted
created: 2026-11-20
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Standing outputs and endeavors
  - Standing deliverable
  - Obligations
  - Endeavor record
  - Flow and stock
  - Retired
---
# Standing outputs and endeavors

> [!QUESTION] Goal: which outputs stand and which complete, how a bounded effort names the output that it changes, and how the two sides of the model stay parallel?

The decision on [outputs and capital](outputs-and-capital.md) gave the side of the assets a standing output, the asset, and a bounded effort on it, the investment. The side of the deliverables had only bounded deliverables. A review of the platform of a team, kept by an administrator, found four defects:

- **A deliverable could not stand.** The platform is yielded to the team, so it is a deliverable, but it never completes: it keeps a standard, receives maintaining work, and is changed by bounded efforts.
- **The two sides were named by objects that are not parallel.** "The side of the roles" and "the side of the capital" named a mission and a stock, whereas roles are a property of the aims on both sides.
- **Completion was tied to the nature of an output.** The rule that an attainment has no completion fails for the mastery of one domain of mathematics, which completes when its criterion holds.
- **New versions had no consistent form.** A derived deliverable could not derive from another derived deliverable, and improving work on a completed artifact was sent to a new deliverable without a relation to the former one.

## Decision

- **Standing and one-shot deliverables.** A type of deliverable states `completes`. A type with `completes: false` is **standing**: its deliverables never complete, state a standard in the field `indicators`, in the form of the standard of an asset, and receive maintaining work. A standing type, of deliverable or of asset, may declare default `indicators`, which its outputs inherit, override or extend, such as the platform of a team or a course taught each year. A deliverable may override the value of its type, since the type `software` holds both a script and a maintained library. A one-shot deliverable stays one-shot: a new edition is a new one-shot deliverable, and no deliverable passes from one kind to the other.
- **Endeavor record.** Every bounded effort is an **endeavor**, committed under the cap of its bucket, with acceptance criteria, a roadmap of milestones and a completion. An endeavor on a standing output is a record `plan/endeavors/<id>.yml`, of type `horai:endeavor@1`, which states `title`, `serves`, `acceptance_criteria`, `milestones` and `events`; its field `serves` names the standing output, a standing deliverable or an asset, and replaces the former field `asset`. A one-shot deliverable stays a deliverable record, which fuses the output with its single endeavor and carries the fields of an endeavor. The term "investment" is retired: an endeavor on an asset is an endeavor, whose side follows from `serves`.
- **Charge of an endeavor.** The hours of an endeavor that names a standing output are charged to that output.
- **Endeavor or milestone.** A bounded effort is an endeavor when the planning can commit it, pause it or drop it on its own, and when it completes with its own acceptance criteria. Otherwise it is a milestone of the endeavor that it advances. A milestone may be a gate, at which the planning decides to continue the endeavor or to drop it. A prototype built only toward a release is a gate of that release, whereas a spike that decides whether to release is an endeavor of its own. When a gate is reached, it triggers an unscheduled planning of the cycle that commits endeavors, the season by default, which records whether the endeavor continues or is dropped, and runs the operation *adjust* when that decision changes the plan.
- **Types of endeavor.** Every endeavor reads its roadmap template from a type. The type of a one-shot deliverable is also the type of its endeavor. The type of a standing output declares, in `endeavors`, the types of the endeavors on its outputs, each with its template in `milestones`, its predictability and its defaults, where their natures differ, such as the migrations, the new repositories or workflows, the permission schemes and the setup of the meetings of a platform. A type with one kind of endeavor declares that kind, such as the release of a library. An endeavor names its type; an endeavor without a type states its own milestones. A link between two endeavors uses `depends_on` or `derived_from`.
- **Standing outputs are declared, not committed.** A standing deliverable is declared, as an asset is, and its endeavors are committed. The planning whose cycle commits endeavors, the season by default, records the event `retired`. A type states `completes: true` unless it declares `completes: false`.
- **Release of an asset.** When an asset is released to a party, its record stays and changes class: it becomes a standing deliverable from its release. The record keeps its identifier and its events, moves from `plan/assets/` to `plan/deliverables/`, names an aim on a type of standing deliverable, takes the schema `horai:deliverable@1` with `completes: false`, and records the event `released`. A change of class is no change of kind, which concerns one-shot and standing outputs.
- **Derived deliverables and editions.** A deliverable states in `derived_from` the deliverable that it presents or revises, such as the talk of an article or the second edition of a book. Chains of derived deliverables are admitted. A derived deliverable shares the place of its source under the cap while its source is active, and takes its own place otherwise.
- **Two sides named by purpose.** The **side of the deliverables** holds the outputs imposed by a role and yielded to a party; the **side of the assets** holds the outputs kept by the agent for its future work. Roles are a property of the aims on both sides.
- **Flow and stock.** The endeavors form a **flow**, counted over a period; the standing outputs form a **stock**, measured at a date. A threshold on a count reads the flow; a threshold on an indicator, like every standard, reads the stock. The stock of the assets is the **capital**, what the agent holds; the stock of the standing deliverables is the **obligations**, what the agent owes to parties.
- **End of an output and of an effort.** The standing outputs, deliverables and assets, keep a list `events`, which admits `created`, `paused`, `resumed`, `released` and `retired`; commitment and drop apply to their endeavors. The planning of the cycle that commits endeavors, the season by default, records the events `paused`, `resumed`, `released` and `retired`. While a standing output is paused, its maintenance is suspended: no endeavor on it is committed, no maintaining work is planned for it, and its standard and its alerts are not checked; urgent repairs still draw on the reserve for repairs. The event `resumed` ends the pause. A standing output whose service ends, such as a platform handed over or a tool abandoned after use, is **retired**, by the event `retired`. An effort that will not be carried out, started or not, is **dropped**; the event `started` records whether work began.
- **Cap.** The cap of a bucket counts the endeavors only; the standing outputs take no place. A deliverable derived from a standing deliverable takes its own place, since its source holds none.
- **Thresholds and log on standing outputs.** A threshold on a count of an aim on a standing type counts the endeavors on its outputs, in the form `{count, per, milestone, type}`, whose optional `type` names the type of endeavor counted. An entry of the log of indicators names any standing output in `output`, in place of `asset`, or an aim in `aim`.
- **Standard of an asset.** Every asset keeps a standard of declared indicators.
- **Nature and completion are independent.** All four combinations exist: an article is a one-shot artifact, the platform a standing artifact, the mastery of one domain a bounded attainment, which is an endeavor on the competence of the agent, and the network a standing attainment. The nature applies to an output and to the endeavors on it, and decides the form of their criteria. An endeavor names in its criteria the indicators declared on the output that it serves, or declares indicators of its own in `indicators`, in the form of a standing output: an attainment cannot be inspected, so its acceptance criteria and its standard are indicators at a level, and `check` rejects an attainment whose acceptance criteria are stated conditions only. An artifact may also be checked by a stated condition.
- **Knowledge of a field.** The knowledge of the state of the art and the knowledge of needs and open problems merge into one asset type, `field-knowledge`, whose standard holds one indicator for each. *Watching* maintains it, and *surveying* and *discovering* improve it.

## Constraints that decide the design

- **Parallel structures share their depth, fields and rules unless a rule requires a difference.** The two differences kept are required: a role is evaluated by a party, whereas the capital is one stock, and an aim on a type of deliverable lists one role, whereas an aim on a type of asset lists the roles that its assets serve.
- **The references separate the standing output from the bounded effort.** The Flow Framework funds a product over its whole life cycle, including its maintenance, and PMBOK defines a project as a temporary endeavor that creates a product, as the assessment of the names found (the PMBOK definition from a secondary source). Release and version name points, so they are milestones.
- **A distinction exists only if a rule reads it.** No rule read the split of the knowledge of a field, or a name for an endeavor on an asset apart from `serves`.

## Options weighed

- **A one-shot deliverable promoted to standing by a second edition.** Rejected by the author: a work reissued once would become an output that never ends.
- **Every deliverable as a standing output with a separate endeavor.** Rejected: two records for each article, one of them empty.
- **"Investment" kept beside a counterpart for endeavors on standing deliverables.** Rejected by the author: no rule reads either name apart from `serves`.
- **`standing: true` as the marker.** Rejected: "standing" is a retired value of the register.
- **"Product", "service", "portfolio" or "project".** Rejected: "product" names the product of the early milestone, "service" the class of service and the service of maintaining work, "portfolio" blurs with holdings and with portfolios of projects, and "project" names the projects of the user.
- **`dropped` before any work and `retired` after.** Rejected by the author in favour of a distinction by what ends: the event `started` already records whether work began.
- **The field `nature` retired.** Rejected by the author: the nature is independent of completion, and decides the form of the criteria.

## Consequences

- This decision amends in place the decisions on [outputs and capital](outputs-and-capital.md), on [aims, criteria and thresholds](aims-criteria-and-thresholds.md), on [milestones and roadmaps](milestones-and-roadmaps.md), on [allocation by target output and direction](allocation-by-target-output-and-direction.md), on [workstreams and direction](workstreams-and-direction.md) and on [decisions and events](decisions-and-events.md).
- This decision also amends in place the decisions on [dates and urgency](dates-and-urgency.md), for the reading of a past `proposed_for`, and on [cycles, horizons and operations](cycles-horizons-and-operations.md), for the records that a cycle commits.
- The decision on [parties and derived deliverables](parties-and-derived-deliverables.md) is replaced on the relation `derived_from` and on chains.
- The decision on [explicit names](explicit-names.md) records the new names.
