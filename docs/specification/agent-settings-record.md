---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Agent settings record
  - Agent settings
---
# Agent settings record

> [!QUESTION] Goal: which fields state the situation of one agent, its roles, its aims and its buckets, so that its work is reviewed as its parties evaluate it and each class of work receives its time?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

The agent settings describe the situation of one agent, whereas the [domain profile](domain-profile-record.md) declares the vocabulary of a domain, as the decision on [settings, profiles and records](../adr/settings-and-profiles.md) separates them. The agent settings declare the roles of the agent, its aims with their criteria, and the buckets. The agent settings also hold the scale of worth, the hours of high energy, the overrides of the parameters and the enabled mechanisms, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) places them. Their file is `settings/agent-settings.yml`, of type `horai:agent-settings@1`, as the decision on [explicit names](../adr/explicit-names.md) fixes. All their fields are authored. The agent rewrites them when its situation changes.

> [!IMPORTANT] Names left open
> The records ratify the characteristic properties of an aim, but name no field for them. A field written *open* below holds content that a record ratifies under no name yet.

## Roles and aims

A [role](../kernel/objects/role-and-aim.md) is a mission assigned to the agent and evaluated by a party through the deliverables required of it, such as the roles of researcher, teacher or administrator, as the decision on [roles, outputs and activities](../adr/roles-outputs-and-activities.md) states. An agent holds one role or several.

Each role lists the types of output that it involves under two keys, `delivers` and `served_by`, so that the side of each type reads in the role, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states.

An aim states an intention, with its criteria, on one of two sides, as the same decision states: ^aims

- on the side of the deliverables, an aim bears on a deliverable type, one-shot or standing: an aim on peer-reviewed articles bears on the type `article`, delivered by the role of researcher;
- on the side of the assets, an aim bears on a type of asset: learning one domain of mathematics a year is an aim on `domain-competence`, the type of every [competence of the agent](../kernel/objects/output.md#^competence).

An aim is optional: the agent declares one only to state criteria. An aim bears on a type, never on one deliverable or one asset, and several aims may bear on one type. The result intended for one output is stated by the acceptance criteria of an [endeavor](level-records.md#^endeavor). A deliverable and an asset name their `type`, and belong to an aim only by naming it in their optional field `aim`, as the [level records](level-records.md#^deliverable) state.

| Field | When it is required | Values | Source |
| --- | --- | --- | --- |
| `roles` | always | one entry per role of the agent, keyed by its identifier, `{missions, evaluated_by, delivers, served_by}` | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md), [roles, outputs and activities](../adr/roles-outputs-and-activities.md) |
| `missions` | per role | the list of the missions of the role, each stated in one clause, formerly the field `description` | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md), [explicit names](../adr/explicit-names.md) |
| `evaluated_by` | per role | the list of the keys of the declared [parties](party-record.md) that evaluate the role, one or several, such as `[supervisor]` for a doctoral researcher or `[university, research-council]` for a principal investigator | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md), [explicit names](../adr/explicit-names.md) |
| `delivers` | per role | the types of deliverable of the domain profile that the role delivers to the parties that evaluate it; the hours of their deliverables are charged to the role | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md), [explicit names](../adr/explicit-names.md) |
| `served_by` | per role served by assets | the types of asset of the domain profile that serve the role, read by the review; the hours of their assets count under the capital, and are never divided among the roles | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md), [explicit names](../adr/explicit-names.md) |
| `aims` | optional, for each aim of the agent | one entry per aim, keyed by the identifier of the aim, `{type, thresholds, commitment_criteria, acceptance_criteria, indicators}` | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) |
| `type` | per aim | a deliverable type or a type of asset of the domain profile, on which the aim bears | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) |
| *open*: the properties of an aim | per aim | the characteristic properties of the aim | [aims and targets](../adr/aims-and-targets.md) |
| `thresholds` | optional | the [thresholds](../kernel/objects/role-and-aim.md#^threshold) of the aim, each a level that a count of instances or an indicator must reach by the close of a period; a threshold on the deliverables of the aim takes the form `{count, per, milestone}`, such as `{count: 2, per: P1Y, milestone: accepted}` for two articles accepted per year; on an aim on a type of standing output, a threshold on a count counts the endeavors on the outputs of the type, in the form `{count, per, milestone, type}`, whose optional `type` names the type of endeavor counted; a threshold on an indicator takes the form `{indicator, bound, level, per}`, such as `{indicator: active-collaborations, bound: at_least, level: 20, per: P1Y}`; the key `count` or `indicator` distinguishes the two forms | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md), [explicit names](../adr/explicit-names.md) |
| `commitment_criteria` | optional | the commitment criteria of the aim, formerly `admission`, `{ready_when, active_during}`: `ready_when` names the recorded facts that must hold, such as an existing result for an article or an accepted abstract for a talk; `active_during` names the period within which an endeavor of the aim may be active, such as the term of a course | [decisions and events](../adr/decisions-and-events.md), [aims and targets](../adr/aims-and-targets.md) |
| `acceptance_criteria` | optional | the typical acceptance criteria of the instances of the aim, which its endeavors take, in the form of the acceptance criteria of an [endeavor](level-records.md#^endeavor) | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) |
| `indicators` | optional | the indicators of the aim, in the form of the `indicators` of an [asset](level-records.md#^asset), such as the impact factor of the venues of the deliverables of the aim | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) |

The roles list the types of both sides, and the aims of both sides form one list, in the form below:

```yaml
roles:
  researcher: {missions: [...], evaluated_by: [...], delivers: [article, talk], served_by: [tool, domain-competence]}
  teacher: {missions: [...], evaluated_by: [...], delivers: [course], served_by: [tool]}
aims:
  journal-articles: {type: article, thresholds: [...], commitment_criteria: {...}, acceptance_criteria: [...], indicators: {...}}
  analysis-tools: {type: tool, thresholds: [...]}
```

The fields `capital: {aims}` and `roles: {<id>: {aims}}` are retired, and so are the field `roles` of an aim and the field `description` of a role. An aim carries no state: it exists by its declaration, and is removed when the agent drops it. An aim states thresholds, not deadlines. The field `targets` is renamed `thresholds`, as the decision on [explicit names](../adr/explicit-names.md) states.

An aim states criteria of four kinds, each read by one rule at one time:

- **commitment**, read on one candidate at its commitment, in `commitment_criteria`;
- **acceptance**, read on one instance at its completion, in `acceptance_criteria`;
- **threshold**, read on a count or an indicator at the close of a period, in `thresholds`;
- **indicator**, a quantity with a direction and no level, such as the impact factor of the venues of the agent, reported only at the review.

An indicator becomes an acceptance criterion or a threshold once the agent gives it a level. `horai` records the values stated by the agent, and computes none. The agent records each value of an indicator of a standing output, of an endeavor or of an aim in the [log of indicators](log-record.md#^indicator-entry), as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states.

The note on [thresholds](../kernel/objects/role-and-aim.md#^threshold) states the rules that read a threshold.

The planning of the cycle that commits endeavors, the season planning by default, reads the commitment criteria of an aim when it commits the endeavors of that aim: the one-shot deliverables of an aim, and the [endeavor records](level-records.md#^endeavor-record) on its standing deliverables or on its assets. The operation *admit* is retired, and its rules apply at the step of commitment of that planning, as the decision on [decisions and events](../adr/decisions-and-events.md) states. The cap `active_max`, the order of the candidates of a bucket, and the record of the choice of the agent under `selections` are stated by the [commitment of endeavors](../kernel/processes/plannings.md#^endeavor-commitment). The decision on [aims and targets](../adr/aims-and-targets.md) leaves open the form of a criterion of readiness.

## Buckets

A [bucket](../kernel/objects/bucket.md) is a named amount of time, as the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) states. The decision on [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md) sets the attachments of its two sides. The outer side divides the time along the [target output](../kernel/objects/output.md#^target-output) of the work, and the inner side bounds the time along its [effect](../kernel/objects/activity.md#^effect). Each bucket attaches to one of four objects:

- on the **outer side**, the deliverables of one role, written `attaches_to: {deliverables_of: researcher}`, or a set of types of asset, written `attaches_to: {asset_types: [tool, workspace]}`;
- on the **inner side**, an effect, written `attaches_to: {effect: maintains}` or `{effect: improves}`, optionally within one bucket of the outer side;
- the overhead, written `attaches_to: overhead`;
- no category, written `attaches_to: none`, for the reserve that serves requests and for the reserve for repairs.

The key of a value of `attaches_to` follows the bullet "References" of the decision on [explicit names](../adr/explicit-names.md).

| Field | When it is required | Values | Source |
| --- | --- | --- | --- |
| key | always | the name of the bucket under `buckets`, by which the blocks and the views name it | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md), [explicit names](../adr/explicit-names.md) |
| `attaches_to` | always | `{deliverables_of: <role>}`, the deliverables of one role · `{asset_types: [<type of asset>, …]}`, a set of types of asset · `{effect: maintains}` or `{effect: improves}` · `overhead` · `none`, no category | [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md), [explicit names](../adr/explicit-names.md) |
| `within` | optional, for a bucket of the inner side | the key of one bucket of the outer side; with `within`, the amount bounds the share of the effect among the hours logged in that bucket | [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md), [explicit names](../adr/explicit-names.md) |
| `active_max` | optional, for a bucket of the outer side | the number of the [endeavors](level-records.md#^endeavor) of the bucket, one-shot deliverables or endeavor records, that may be active at once, with no default, as the [cap](../kernel/objects/bucket.md#^cap) states; the standing outputs take no place; the place of a derived deliverable is stated on the cap; the planning of the cycle that commits endeavors, the season by default, and the planning of the cycle that allocates on the outer side, the round by default, may change it | [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md), [explicit names](../adr/explicit-names.md) |
| `mode` | always | `share`, a fraction of the plannable time, or `reserve`, a duration set aside before the shares are divided | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `bound` | always | `at_least`, a floor · `exact`, a fixed amount · `at_most`, a ceiling | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `amount` | always | a fraction for a share, a duration for a reserve | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `per` | optional | the key of a declared [cycle](../kernel/objects/cycle.md), `day` · `week` · `round` · `season` by default; `week` when absent | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |

The buckets of the outer side receive the shares. The buckets of the inner side receive only floors and ceilings, such as at least 20 % of the hours of the deliverables of the researcher spent maintaining, stated `within` the bucket of those deliverables.

Maintaining work is **planned** when a planning commits it before its iteration. Maintaining work is **unplanned** when it enters laterally because it cannot wait, as the decision on [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md) states. The planned maintaining work, deferred fixes included, is bounded by a band: a floor and a ceiling on `{effect: maintains}`, optionally `within` a bucket of the outer side, as the [bucket](../kernel/objects/bucket.md#^maintenance-band) states. The unplanned maintaining work, the urgent repairs, draws on the reserve for repairs. No rule of allocation reads the labels preventive and corrective.

Two kinds of bucket are retired:

- the buckets of the outer side on sets of deliverable types, such as articles or slides;
- the filters of the inner side on the task class, the activity or the type of output produced.

The [workstreams](../kernel/objects/activity.md#^workstream) are the cells of the grid formed by the two sides, and are reported, not allocated.

Any bucket may state its amount as a reserve, and the records name five reserves:

- the reserve of the overhead, at most `PT1H25M` per week by default, covers the week planning, the day plannings and the close of each day;
- a cycle longer than the week reserves the duration of its planning in the week that holds that planning. That reserve is set aside before the shares are divided, and belongs to the overhead, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states;
- the reserve that serves requests holds time for work whose category is unknown when the time is set aside. Its amount is a prior, which the logged load replaces;
- the reserve for repairs serves the unplanned maintaining work, the urgent repairs, beside the reserve that serves requests. The reserve for repairs states `attaches_to: none` and belongs to the core of the method. Its amount starts as a prior, and the logged load of the repairs replaces that prior;
- the hours of the category without target output are served by a reserve, calibrated from the logged load in the same way.

The bound has one meaning in every rule that reads it:

- an amount bounded `at_least` holds against unrecorded departures, such as an overrun, and against every recorded adjustment until the last one;
- an amount bounded `exact` holds against unrecorded departures, and yields to a recorded adjustment;
- an amount bounded `at_most` bounds the hours of its bucket, and yields to a recorded adjustment.

Beside its key, a bucket states only `attaches_to`, `within`, `active_max`, `mode`, `bound`, `amount` and `per`. The request windows, the protection of an amount and the borrowing under a deadline follow from the attachment and the bound of the bucket. A reserve may also be placed in a [cool-down](../kernel/objects/cycle.md#^cool-down), and adds only that placement to the form of a bucket. The decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) leaves open the field that places a reserve there.

## Preparation of an appointment

The agent settings state no default duration of the [preparation of an appointment](../kernel/processes/capacity-allocation.md#^preparation), since the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) retires the field `preparation_default`. An appointment states its own `preparation` in the [calendar record](calendar-record.md) when it needs one.

## Worth, energy, parameters and mechanisms

The scale of worth, the hours of high energy, the overrides of the parameters and the enabled mechanisms describe one agent. Therefore, the agent settings hold them, and the domain profile no longer does, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states. Consequently, the profiles of several roles merge without a conflict on the situation of the agent.

| Field | Values | Source |
| --- | --- | --- |
| `worth` | `scale: ordinal`, under which the work packages are ordered by their `rank`, or `scale: cardinal`, with the `unit` and the `worth_per_hour`, the worth of one hour of the agent in that unit | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md), [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) |
| `energy.high` | the spans of high energy, as a list for every day or as a list per weekday | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md), [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) |
| `parameters` | overrides of the [policies](../kernel/foundations/parameters.md#^parameter-table), each with its reason, among which the parameters of calibration and the lengths | [parameters](../kernel/foundations/parameters.md), [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) |
| `enabled_mechanisms` | the [optional mechanisms](../kernel/foundations/core-and-options.md#^options) that run beside the core | [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md), [explicit names](../adr/explicit-names.md) |

## Fields whose placement is open

The decision on [settings, profiles and records](../adr/settings-and-profiles.md) leaves open whether the fields below belong to the agent settings or to the domain profile. The [domain profile record](domain-profile-record.md) lists them.

## Checks

- **Types of a role.** The check rejects a type in `delivers` that is no type of deliverable, and a type in `served_by` that is no type of asset.
- **Aims.** The check rejects an aim whose deliverables or assets fall in no bucket of the outer side with a positive amount.
- **Evaluators.** The check rejects an `evaluated_by` that names an undeclared party, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states.
- **Disjoint sides.** The buckets of the outer side are disjoint, and so are the buckets of the inner side without `within`, so that each hour counts at most once on a side. The check rejects two such buckets of one side that admit a common hour. A bucket of the inner side that names a bucket in `within` may overlap another bucket of the inner side on the same effect.
- **Cover of the outer side.** The shares of the outer side cover every category that holds a target output. The buckets of the inner side need not cover every task.
- **Coherent form.** The check rejects an incoherent combination of `mode` and `amount`, such as a share stated as a duration.
- **Poor week.** The floors, the reserves and the shares fit in the [plannable capacity](../kernel/objects/availability.md#^plannable-capacity) of a poor week.
- **Discretion.** The reserves and the appointments leave at least `discretion_min` of the capacity, or the settings state that the agent runs in the [degraded mode](../kernel/foundations/problem-class.md).
- **Sources of a floor on maintaining work.** The check warns when a floor on maintaining work covers no source of planned work: recurring tasks, the register of debt, the tasks created when an alert is crossed, or deferred fixes. Such a floor could only be met by work invented for it.

The floors of the inner side are also checked at the planning of the cycle that allocates on the outer side, the round by default, by the [check of the floors](../kernel/processes/capacity-allocation.md#^floor-check) that the capacity allocation states.

The decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) leaves open the check of the settings that replaces the minimums on knowledge and competence. The floor on maintaining work has no default amount, as the decision on [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md) states: a floor suits only planned demand that exists, and each profile proposes its own value.

The knowledge of a field is one asset type, `field-knowledge`, to which a bucket of the outer side attaches as to any other type of asset, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states and the [level records](level-records.md#^asset) describe.
