---
tags:
  - decision
status: accepted
created: 2026-11-19
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Aims, criteria and thresholds
  - Threshold of an aim
  - Kinds of criterion
  - Indicator
  - Standard of an asset
  - Aim on an asset
---
# Aims, criteria and thresholds

> [!QUESTION] Goal: on which objects does an aim bear, and which kinds of criterion does it state, so that the work on the assets is judged as the work of the roles is?

The decision on [aims and targets](aims-and-targets.md) bound an aim to a deliverable type of a role, with targets counted over a period. A review of the proposals of the author found three gaps:

- **Assets had no aims.** A tool or a competence could reach milestones, but no aim stated what the agent intended for it, so no criterion judged its progress or its quality.
- **One kind of criterion stood for several.** A count over a period could not state a quantity to be maximized without a threshold, such as the impact factor of the venues of the agent. An objective such as extending a network had no form.
- **"Target" named two objects.** The count-over-a-period criterion of an aim was a target, whereas the output charged with the hours of a task is now its [target output](outputs-and-capital.md).

## Decision

- **Aims on both sides.** An aim states an intention, with its criteria, on the side of the deliverables or on the side of the assets:
  - on the side of the deliverables, an aim bears on a deliverable type of a role, as before;
  - on the side of the assets, an aim bears on a type of asset. Examples of such aims are extending the network of contacts of the agent and learning one domain of mathematics a year.

  An aim bears on a type, never on one deliverable or one asset. An intention on one output is stated by the acceptance criteria of an [endeavor](outputs-and-capital.md). The agent settings declare the roles apart, `roles: {<id>: {description}}`, and the aims of both sides in one list, each keyed by its identifier:

  ```yaml
  aims:
    journal-articles: {type: article, roles: [researcher], thresholds: [...], commitment_criteria: {...}, acceptance_criteria: [...], indicators: {...}}
    analysis-tools: {type: tool, roles: [researcher, teacher], thresholds: [...]}
  ```

  Each role names the parties that evaluate it in `evaluated_by`, a list of one or several declared parties: `roles: {<id>: {description, evaluated_by: [<party>, ...]}}`. `check` rejects an `evaluated_by` that names an undeclared party.

  Every aim lists its roles under one key, `roles`. An aim on a deliverable type lists exactly one role, the parent through which the hours of its deliverables are charged. An aim on a type of asset lists the roles that its assets serve, which the review reads, whereas the hours of its assets stay with the capital and are never divided among those roles. A deliverable and an asset both name their `aim`, and their type follows from it.

  The two sides then align level by level, and each level charges its hours to the level above it, by the parent rule:

  | Level | Side of the deliverables | Side of the assets |
  | --- | --- | --- |
  | standing context, with no final state | a role, a mission assigned to the user | the capital, the stock of the assets of the agent |
  | aim, an intention with its criteria | an aim on a deliverable type | an aim on a type of asset |
  | standing target output | a standing deliverable, yielded to a party | an asset, kept by the user |
  | endeavor, bounded and committed, with a roadmap | a one-shot deliverable, its own target output, or an endeavor on a standing deliverable | an [endeavor](outputs-and-capital.md) on one asset |
  | checkable state along the way | a [milestone](milestones-and-roadmaps.md) | a milestone |
  | budgeted work | a work package | a work package |

- **Four kinds of criterion.** A criterion is defined by the rule that reads it and by the time at which the rule reads it:

  | Kind | Read on | When | Example |
  | --- | --- | --- | --- |
  | commitment | one candidate | at its commitment | an existing result for an article |
  | acceptance | one instance, which passes or fails | at its completion | the acceptance of the article by the journal |
  | threshold | a count or an indicator, against a level | at the close of a period | two articles a year |
  | indicator | a quantity with a direction, and no level | reported at the review | the impact factor of the venues, as high as feasible |

- **Threshold.** A **threshold** replaces the target of an aim. A threshold is a level, and a count of instances or an indicator must reach that level by the close of a period. A count reads the flow of the endeavors, such as the deliverables completed in a year. An indicator reads the stock of the standing outputs, such as the active collaborations of the agent at a date.
- **Acceptance criterion on an indicator.** An acceptance criterion is either a condition that the agent checks, or an indicator at a level, `{indicator, bound, level}`, read from the log of indicators, such as an endeavor on the network reaching 20 active collaborations. Milestones, endeavors and work packages state their acceptance criteria in `acceptance_criteria`, and an aim holds there the typical criteria of its instances.
- **One indicator, three uses.** An indicator is a quantity declared on an asset, on a standing deliverable or on an aim. Without a level, it is the fourth kind of criterion, reported at the review. With a level in the standard, it states a level to hold; with a level in a threshold, a level to reach by a date.
- **An indicator decides nothing alone.** An indicator becomes an acceptance criterion or a threshold once the agent gives it a level. Until then, only the review reports it, and the agent may read it to choose among candidates, such as venues. `horai` records the values stated by the agent, and computes none.
- **Standard of a standing output.** Every standing output, a standing deliverable or an asset, states its standard. A standing output declares its indicators in `indicators`, each keyed by its name and stating its `description`. When an indicator also states a `bound`, a `level` and, where it applies, a period `per`, the indicator belongs to the standard. The field `bound` takes the values of the bound of a bucket, `at_least`, `exact` or `at_most`, with the same meaning: a floor, a fixed level or a ceiling. An example of such an indicator is at least one exchange a year with each active contact. The [direction](workstreams-and-direction.md) of a task on a standing output is read against that standard. A task maintains when it retains an indicator at its declared level or restores it there. A task improves when it raises the level.
- **Level of alert.** An indicator of the standard may state an optional `alert`, a value between its expected value and its declared level, such as `{bound: at_least, level: 0.8, alert: 0.9, per: P1Y}`. When a recorded value crosses the alert, the next planning that reads the log of indicators is due to create a maintaining task, so that preventive work starts before the standard is breached, as condition-based maintenance does in the note on [types of maintenance](../references/maintenance-types.md). The field has no default.
- **Situation of the agent and vocabulary of a domain.** The agent settings hold every field that describes one agent: the roles, the aims, the buckets, the scale of `worth`, the spans of high `energy`, the overrides of the `parameters` and the enabled mechanisms. The domain profile holds the vocabulary of a domain only, the types, the activities and the kinds of party, so that the profiles of several roles merge without a conflict on the situation of the agent.
- **Values of an indicator.** An aim may declare indicators in the same form as an asset, such as the impact factor of the venues of its deliverables. The agent records the observed values of an indicator in the log of indicators, `log/indicators/<year>.yml`, of type `horai:indicator-log@1`. Each entry is `{on, declared_by, indicator, value}`, whose field `declared_by` names the record that declares the indicator, as the decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) states: a record of the plan by its identifier, or an aim by `{aim: <key>}`. The records of the standing outputs and the settings of the aims declare the indicators and hold no observed value.
- **Aim, standard and endeavor differ.** An aim states the change intended, such as extending the network by three groups a season. The standard states the levels to hold. An endeavor on an asset is one bounded effort that serves an aim, such as contacting three groups of one field.
- **The rules of an aim apply on both sides.** The operation *assess* reads each threshold when its period closes. A missed threshold records a deviation. The deviation is answered by the planning whose cycle commits endeavors. The commitment criteria of an aim apply to the endeavors on its assets as to its deliverables. The check of an aim requires that its deliverables or its assets fall in a bucket of the outer side with a positive amount.
- **Milestone of a threshold.** A threshold on the deliverables of an aim names the milestone counted, in the form `{count, per, milestone}`, such as `{count: 2, per: P1Y, milestone: accepted}`. The threshold counts the deliverables that reach that milestone within its period. One aim may state several thresholds on different milestones, such as three articles submitted and two articles accepted a year. A threshold of an aim on a type of asset or on a standing type of deliverable counts the endeavors on the outputs of that type, or bounds an indicator of those outputs.
- **Threshold on an indicator.** A threshold on an indicator takes the form `{indicator, bound, level, per}`, such as `{indicator: active-collaborations, bound: at_least, level: 20, per: P1Y}`. At the close of each period, the last value of the indicator recorded in the log must meet the bound. The key `indicator` or `count` distinguishes the two forms of a threshold. The standard states a level to hold, read by the direction of the work, whereas a threshold states a level to reach by a date, read by the operation *assess*. A threshold of an aim on a type of asset or on a standing type of deliverable applies to each output of that type, so that a strong output does not hide a weak one. The aim carries no state, and a deliverable continues after the milestone counted.

## Constraints that decide the design

- **A criterion reads a recorded fact.** A count reads the completion dates of instances, and an indicator reads a value recorded by the agent. When no record holds a quantity, the quantity cannot be read.
- **A flow and a stock are read differently.** The endeavors form a flow, so a count reads instances per period. The standing outputs, deliverables and assets, form a stock, so an indicator reads its level at a date.
- **A level makes a criterion decidable.** The logical framework states each indicator in "quantity, quality and time", as the note on the [logical framework](../references/logical-framework.md) states. Without a level, an indicator can only be reported.

## Options weighed

- **"Target" kept for the criterion, and "cost object" for the output charged.** Rejected by the author: "target output" names the output, and the criterion takes another name.
- **"Objective" for the criterion.** Rejected: the term named the retired record of a purpose.
- **Aims on the side of the deliverables only.** Rejected: the work on the assets would keep milestones without an intention or a criterion that judges them.
- **The extension of a network as a standard.** Rejected by the author: the extension is an intention, an aim, whereas a standard states operational indicators with their levels.
- **An instrumental objective as an object of its own.** Rejected: an aim on an asset, an endeavor on an asset and an indicator together state it.
- **A counting milestone on the aim, `counts_at` or `counting_milestone`.** Rejected: one aim may count several milestones, each in its own threshold, and the field `milestone` keeps one meaning across the records.
- **The indicators and their levels in two maps.** Rejected by the author: each indicator would appear twice.
- **Aims nested under their roles, and the aims of the capital apart.** Rejected by the author: the two sides stood at different depths, and an asset could not name the roles that it serves.
- **Several roles for an aim on a deliverable type.** Rejected: the hours of its deliverables would be counted twice or divided.
- **Aims on one deliverable or one asset.** Rejected by the author: an aim bears on a type, and an intention on one output belongs to the acceptance criteria of an endeavor.
- **The observed values in the record of the asset.** Rejected by the author: a plan record would mix declarations with a log.

## Consequences

- In the decision on [aims and targets](aims-and-targets.md), this decision replaces two elements: the target, by the threshold, and the restriction of aims to deliverable types. That decision keeps its admission criteria, named commitment criteria by the decision on [decisions and events](decisions-and-events.md), and its deadlines, placed by the decision on [dates and urgency](dates-and-urgency.md). Its order of admission is retired by the decision on [allocation by target output and direction](allocation-by-target-output-and-direction.md).
- The decision on [explicit names](explicit-names.md) records the new names.
- The decision on [decisions and events](decisions-and-events.md) amends this decision in place: the criteria of commitment, `commitment_criteria`, and the completion of a deliverable.
- The decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) amends this decision in place: the side of the deliverables and the side of the assets, the standing deliverables in the table of levels, and the endeavors read by a count.
