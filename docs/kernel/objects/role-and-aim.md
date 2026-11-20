---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Role
  - Aim
  - Aim on a type of asset
  - Kinds of criterion
  - Threshold of an aim
  - Indicator
  - Standard of an asset
  - Standard of a standing output
  - Side of the deliverables
  - Side of the assets
  - Milestone counted by a threshold
  - Log of indicators
  - Threshold on an indicator
  - Level of alert
  - Deliverable
  - Commitment criteria
  - Acceptance criterion on an indicator
---
# Role and aim

> [!QUESTION] Goal: for which mission, and toward which intention, is the work of the agent done, so that its deliverables and its assets are judged by stated criteria?

## Role

A **role** is a mission assigned to the agent and evaluated by a party through the deliverables required of it, such as the roles of researcher, teacher or administrator. An agent holds one role or several, declared apart from the aims in its agent settings, under `roles: {<id>: {description, evaluated_by}}`. The field `evaluated_by` lists the parties that evaluate the role, as the decision on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md) states. The list holds a single declared party or several, such as the institution and the funders of a principal investigator. `check` rejects an `evaluated_by` that names an undeclared party. The other rules are stated in the decision on [roles, outputs and activities](../../adr/roles-outputs-and-activities.md). ^role

## Aim

An **aim** states an intention of the agent, with its criteria, on the side of the deliverables or on the side of the assets. The side of the deliverables holds the outputs imposed by a role and yielded to a party, and the side of the assets holds the outputs kept by the agent for its future work. The roles are a property of the aims on both sides, as the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) states. The other rules are stated in the decisions on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md) and on [aims and targets](../../adr/aims-and-targets.md). ^aim

The agent settings declare the aims of both sides in one list, each keyed by its identifier, and an aim has no record of its own:

```yaml
aims:
  journal-articles: {type: article, roles: [researcher], thresholds: [...], commitment_criteria: {...}, acceptance_criteria: [...], indicators: {...}}
  analysis-tools: {type: tool, roles: [researcher, teacher], thresholds: [...]}
```

- **Side of the deliverables.** An aim bears on a deliverable type, one-shot or standing, with its characteristic properties and its typical acceptance criteria. Peer-reviewed articles are an aim of the role of researcher, and assessments of students an aim of the role of teacher. The field `roles` of such an aim lists exactly one role: the parent through which the hours of its deliverables are charged.
- **Side of the assets.** An aim bears on a type of [asset](output.md#^capital), such as extending the network of contacts or learning one domain of mathematics a year. The field `roles` of such an aim lists the roles that its assets serve, which the review reads. The hours of its assets stay with the capital, and are never divided among those roles.
- **Types only.** An aim bears on a type, never on one deliverable or one asset. An intention on one output is stated by the acceptance criteria of an [endeavor](milestone.md#^endeavor). A deliverable and an asset each name their aim in their field `aim`, and their type follows from that aim.
- **No state.** An aim carries no state: it exists by its declaration, and is removed when the agent drops it.
- **Check of an aim.** The check of the settings rejects an aim whose deliverables or assets fall in no [bucket](bucket.md#^sides) of the outer side with a positive amount.
- **Deliverable type.** The domain profile declares the deliverable types, as a vocabulary shared by every agent of a domain, and the aims of the agent settings bind them to roles.

An aim, a standard and an endeavor differ. The aim states the change intended, such as extending the network by three groups a season. The [standard](#^standard) of a standing output states the levels to hold. An [endeavor](milestone.md#^endeavor) is one bounded effort that serves an aim, such as contacting three groups of one field.

## Kinds of criterion

A criterion is defined by the rule that reads it and by the time at which that rule reads it. An aim states criteria of four kinds. ^criteria

| Kind | Read on | When | Example |
| --- | --- | --- | --- |
| commitment | one candidate | at its commitment | an existing result for an article |
| acceptance | one instance, which passes or fails | at its completion | the journal accepts the article |
| threshold | a count or an indicator, against a level | at the close of a period | two articles a year |
| indicator | a quantity with a direction, and no level | reported at the review | the impact factor of the venues, as high as feasible |

**Commitment criteria.** An aim may state, in `commitment_criteria`, formerly `admission`, criteria required for the commitment of its [endeavors](milestone.md#^endeavor), beside the [cap](bucket.md#^cap) of their bucket and the test of feasibility. A criterion of readiness, `ready_when`, names a recorded fact that must hold, such as an existing result for an article or an accepted abstract for a talk. A criterion of fit, `active_during`, names a period within which an endeavor of the aim may be active, such as the term of a course. The [commitment of endeavors](../processes/plannings.md#^endeavor-commitment) reads these criteria, for the endeavor records on the standing outputs of an aim as for its one-shot deliverables. The form of a criterion of readiness remains open. ^commitment-criteria

**Acceptance criteria.** Milestones, endeavors and work packages state their acceptance criteria in `acceptance_criteria`, and an aim holds in that field the typical criteria of its instances. An acceptance criterion is either a condition that the agent checks, or an indicator at a level, `{indicator, bound, level}`, read from the log of indicators. For example, an endeavor on the network reaches 20 active collaborations. `check` rejects an attainment whose acceptance criteria are stated conditions only, by the [nature](output.md#^nature) of the output. ^acceptance-on-indicator

## Threshold

A **threshold** is a level that a count of instances or an indicator must reach by the close of a period. A count reads the [flow](output.md#^flow-and-stock) of the endeavors, such as the deliverables accepted within a year. An indicator reads the stock of the standing outputs, such as the active collaborations of the agent at a date. An aim states its thresholds in its field `thresholds`, and may omit them. ^threshold

- **Threshold on deliverables.** A threshold on the deliverables of an aim takes the form `{count, per, milestone}`. Two articles accepted a year are written `{count: 2, per: P1Y, milestone: accepted}`. The threshold counts the deliverables that reach that milestone within its period.
- **Threshold on the endeavors.** A threshold on a count of an aim on a type of standing output counts the endeavors on the outputs of that type, as the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) states. That type is a standing deliverable type or a type of asset. The threshold takes the form `{count, per, milestone, type}`. Its optional field `type` names the [type of endeavor](milestone.md#^endeavor-type) counted, among the `endeavors` of the type of the aim, and its field `milestone` names a milestone of that type of endeavor.
- **Threshold on an indicator.** A threshold on an [indicator](#^indicator) takes the form `{indicator, bound, level, per}`, such as `{indicator: active-collaborations, bound: at_least, level: 20, per: P1Y}`. At the close of each period, the last value of the indicator recorded in the log of indicators must meet the bound. The key `indicator` or `count` distinguishes the two forms of a threshold. On an aim on a type of asset or on a standing type of deliverable, the threshold applies to each output of that type, so that a strong output does not hide a weak one. The rules are stated in the decision on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md).
- **Threshold and standard.** A threshold states a level to reach by a date, read by the operation *assess*. The [standard](#^standard) of a standing output states a level to hold, read by the direction of the work.
- **Reading.** A threshold is read at the planning of a cycle that declares the operation [*assess*](../../procedures/operations/assess.md), held when the period of the threshold closes. By default, that planning is the week planning, the round planning or the season planning.
- **Missed threshold.** A threshold missed at the close of its period records a deviation. The planning of the cycle that commits endeavors, the season planning by default, answers the deviation by protecting the aim or by revising the threshold in a recorded decision.
- **Thresholds, not deadlines.** An aim states thresholds, not deadlines. A deadline is recorded on the milestone or the task that it concerns, as the [placement of a deadline](deadline.md#^deadline-placement) states.

## Indicator

An **indicator** is a quantity declared on a standing output, an aim or an endeavor, such as the impact factor of the venues of the agent. The decision on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md) gives an indicator three uses. Without a level, the indicator is the fourth kind of [criterion](#^criteria). Only the review reports it. The agent may read it to choose among candidates, such as venues. An indicator becomes an acceptance criterion or a threshold once the agent gives it a level. With a level in the [standard](#^standard) of a standing output, the indicator states a level to hold. With a level in a threshold, the indicator states a level to reach by a date. `horai` records the values that the agent states, and computes none. ^indicator

- **Indicators of an aim.** An aim may declare indicators in the same form as a standing output, such as the impact factor of the venues of its deliverables.
- **Indicators of an endeavor.** An endeavor names in its acceptance criteria the indicators declared on the output that it serves, or declares indicators of its own, as the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) states. The endeavor declares them in its field `indicators`, in the form of a standing output. For example, an endeavor that masters one domain of mathematics declares the number of exercises of that domain solved.
- **Log of indicators.** The agent records the observed values of the indicators in the log of indicators. Each entry names in `declared_by` the record that declares the indicator: a standing output, an endeavor or an aim. The [log record](../../specification/log-record.md#^indicator-entry) states the entry.
- **No value in a declaration.** The records of the standing outputs and the settings of the aims declare the indicators, and hold no observed value.

## Standard of a standing output

The **standard** of a [standing output](output.md#^standing), an asset or a standing deliverable, is the set of its indicators that state a bound and a level, such as at least one exchange a year with each active contact. Every standing output states its standard. ^standard

- **Declaration.** A standing output declares its indicators in `indicators: {<key>: {description, bound, level, per}}`. Each indicator is keyed by its name and states its `description`. The fields `bound`, `level` and `per` are optional. The field `per` states the period of the indicator, when the indicator reads a period. When an indicator states a `bound` and a `level`, the indicator belongs to the standard. The field `bound` takes the values of the [bound of a bucket](bucket.md#^bound), `at_least`, `exact` or `at_most`, with the same meaning: a floor, a fixed level or a ceiling.
- **Default of a type.** A standing type, of deliverable or of asset, may declare default `indicators` in the same form, as the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) states. For example, the type `platform` declares the standard held by every platform of a team. An output merges its own `indicators` with those of its type, key by key:
  - an inherited indicator that the output does not name applies unchanged;
  - under the key of an inherited indicator, the output states only the changed fields, such as `uptime: {level: 0.95}`;
  - under a new key, the output adds an indicator;
  - the value `null` under the key of an inherited indicator removes that indicator.
- **Direction.** The [direction](activity.md#^direction) of a task on a standing output is read against that standard. A task maintains when it retains an indicator at its declared level or restores the indicator there, and improves when it raises the level.
- **Level of alert.** An indicator of the standard may state an optional `alert`, a value between its expected value and its declared level, such as `{bound: at_least, level: 0.8, alert: 0.9, per: P1Y}`. When a recorded value crosses the alert, the next planning that reads the log of indicators is due to create a maintaining task, whose [trigger](activity.md#^trigger) is `condition`. Therefore, preventive work starts before the standard is breached, as condition-based maintenance does in the note on [types of maintenance](../../references/maintenance-types.md). The field has no default. ^alert
- **Alert and level.** An alert crossed is a weakness, whereas an indicator below its level is a fault, by the [nature of an issue](activity.md#^fault-and-weakness). The maintaining tasks created when an alert is crossed are one of the sources of planned work that a [floor on maintaining work](bucket.md#^maintenance-band) covers.

## Milestone counted by a threshold

A threshold on the deliverables of an aim counts one [milestone](milestone.md#^milestone), named in its field `milestone`, such as the acceptance or the publication of an article. The date recorded in `reached_on` for that milestone places the deliverable in the period of the threshold. ^counting-milestone

- **Several thresholds.** One aim may state several thresholds on different milestones, such as three articles submitted and two articles accepted a year.
- **No field on the aim.** The aim names no counting milestone of its own, since each threshold names its milestone. The field `milestone` keeps one meaning across the records.
- **Continuation.** A deliverable continues after the milestone counted.

## Deliverable

A **deliverable** is one instance of an aim on a deliverable type, such as one article. The deliverable names its aim in its field `aim`, and its deliverable type and its role follow from that aim. A deliverable is a plan record, and is [one-shot or standing](output.md#^standing). A one-shot deliverable is an [endeavor](milestone.md#^endeavor), with its roadmap and its events, and takes the typical acceptance criteria of its aim. When a one-shot deliverable is handed to a party, one criterion is the acceptance by that party. A standing deliverable states a standard and its events, and never completes. In the [hierarchy of charging](work-hierarchy.md#^levels), a deliverable stands under its aim, whereas the capital and the overhead are roots beside the roles. ^deliverable
