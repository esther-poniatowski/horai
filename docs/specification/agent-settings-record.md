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

The agent settings describe the situation of one agent, whereas the [domain profile](domain-profile-record.md) declares the vocabulary of a domain, as the decision on [settings, profiles and records](../adr/settings-and-profiles.md) separates them. The agent settings declare the roles of the agent, their aims with their targets, and the buckets. Their file is `settings/agent-settings.yml`, of type `horai:agent-settings@1`, as the decision on [explicit names](../adr/explicit-names.md) fixes. All their fields are authored. The agent rewrites them when its situation changes.

> [!IMPORTANT] Names left open
> The records ratify the characteristic properties and the typical acceptance criteria of an aim, but name no field for them. A field written *open* below holds content that a record ratifies under no name yet.

## Roles and aims

A [role](../kernel/objects/role-and-aim.md) is a mission assigned to the agent and evaluated by a party through the deliverables required of it, such as the roles of researcher, teacher or administrator, as the decision on [roles, outputs and activities](../adr/roles-outputs-and-activities.md) states. An agent holds one role or several. An aim is a deliverable type bound to a role, as the decision on [aims and targets](../adr/aims-and-targets.md) states: peer-reviewed articles are an aim of the role of researcher.

| Field | When it is required | Values | Source |
| --- | --- | --- | --- |
| `roles` | always | one entry per role of the agent, keyed by its identifier, each holding its `aims` | [roles, outputs and activities](../adr/roles-outputs-and-activities.md), [explicit names](../adr/explicit-names.md) |
| `aims` | per role | one entry per aim, keyed by a deliverable type of the domain profile | [aims and targets](../adr/aims-and-targets.md), [explicit names](../adr/explicit-names.md) |
| *open*: the properties and the criteria of an aim | per aim | the characteristic properties of the aim and its typical acceptance criteria, which its deliverables take | [aims and targets](../adr/aims-and-targets.md) |
| `targets` | optional | the quantitative targets of the aim, each a count of deliverables over a period, such as `{count: 2, per: P1Y}` for two articles per year | [aims and targets](../adr/aims-and-targets.md), [explicit names](../adr/explicit-names.md) |
| `admission` | optional | the admission criteria of the aim, `{ready_when, active_during}`: `ready_when` names the recorded facts that must hold, such as an existing result for an article or an accepted abstract for a talk; `active_during` names the period within which a deliverable of the aim may be active, such as the term of a course | [aims and targets](../adr/aims-and-targets.md), [explicit names](../adr/explicit-names.md) |

The form of the roles is `roles: {<id>: {aims: {<deliverable type>: {targets}}}}`. An aim carries no state: it exists by its declaration, and is removed when the agent drops it. An aim states targets, not deadlines.

A target is read when its period closes, at the planning of a cycle that declares the operation *assess*. By default, that planning is the week planning, the round planning or the season planning. A target counts the deliverables of its aim whose `completed` date falls within its period. A target missed at the close of its period records a deviation, as the [log record](log-record.md) states.

The planning of the cycle that admits the deliverables reads the admission criteria of an aim when it admits the deliverables of that aim. That planning, the season planning by default, also applies the cap `active_deliverables_max` and the test of feasibility. When the candidates outnumber the free places, three keys order them. The candidates of a bucket of the outer side that holds no active work come first, and then the candidates with the earliest deadline. Last, the agent chooses, and the entry of that planning in the [log of plannings](log-record.md) records the choice. The form of a criterion of readiness remains open, as the decision on [aims and targets](../adr/aims-and-targets.md) lists.

## Buckets

A [bucket](../kernel/objects/bucket.md) is a named amount of time, as the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) states. Each bucket attaches to one of four objects:

- on the **outer side**, a set of types of [final output](../kernel/objects/output.md), deliverable types or types of asset, such as articles and posters without slides, or tools;
- on the **inner side**, a set of tasks stated by a filter on their task class, their [activity](../kernel/objects/activity.md) and the type of output that they produce, such as maintenance, or the activities *surveying* and *watching*;
- the overhead;
- no category, for the reserve that serves requests.

| Field | When it is required | Values | Source |
| --- | --- | --- | --- |
| key | always | the name of the bucket under `buckets`, by which the blocks and the views name it | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md), [explicit names](../adr/explicit-names.md) |
| `attaches_to` | always | a set of types of final output, a filter on the task class, the activity and the type produced, the overhead, or no category | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md), [explicit names](../adr/explicit-names.md) |
| `mode` | always | `share`, a fraction of the plannable time, or `reserve`, a duration set aside before the shares are divided | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `bound` | always | `at_least`, a floor · `exact`, a fixed amount · `at_most`, a ceiling | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `amount` | always | a fraction for a share, a duration for a reserve | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `per` | optional | the key of a declared [cycle](../kernel/objects/cycle.md), `day` · `week` · `round` · `season` by default; `week` when absent | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |

The buckets of the outer side receive the shares, and the buckets of the inner side receive only floors and ceilings, such as maintenance between 10 % and 20 % of the plannable time. Any bucket may state its amount as a reserve, and the records name four reserves:

- the reserve of the overhead, at most `PT1H25M` per week by default, covers the week planning, the day plannings and the close of each day;
- a cycle longer than the week reserves the duration of its planning in the week that holds that planning. That reserve is set aside before the shares are divided, and belongs to the overhead, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states;
- the reserve that serves requests holds time for work whose category is unknown when the time is set aside. Its amount is a prior, which the logged load replaces;
- the hours of the category without final output are served by a reserve, calibrated from the logged load in the same way.

The bound has one meaning in every rule that reads it:

- an amount bounded `at_least` holds against unrecorded departures, such as an overrun, and against every recorded adjustment until the last one;
- an amount bounded `exact` holds against unrecorded departures, and yields to a recorded adjustment;
- an amount bounded `at_most` bounds the hours of its bucket, and yields to a recorded adjustment.

A bucket states no further property. The request windows, the protection of an amount and the borrowing under a deadline follow from the attachment and the bound of the bucket. A reserve may also be placed in a cool-down, the span at the end of the period of a cycle, and adds only that placement to the form of a bucket. The decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) leaves open the field that places a reserve there.

## Fields whose placement is open

The decision on [settings, profiles and records](../adr/settings-and-profiles.md) leaves open whether the fields below belong to the agent settings or to the domain profile. The [domain profile record](domain-profile-record.md) lists them.

## Checks

- **Aims.** The check rejects an aim whose deliverable type falls in no bucket of the outer side with a positive amount.
- **Disjoint sides.** The buckets of one side are disjoint, so that no hour counts twice on a side. The check rejects two filters of the inner side that admit a common task.
- **Cover of the outer side.** The shares of the outer side cover all of its categories. The buckets of the inner side need not cover every task.
- **Coherent form.** The check rejects an incoherent combination of `mode` and `amount`, such as a share stated as a duration.
- **Poor week.** The floors, the reserves and the shares fit in the [plannable capacity](../kernel/objects/availability.md#^plannable-capacity) of a poor week.
- **Discretion.** The reserves and the appointments leave at least `discretion_min` of the capacity, or the settings state that the agent runs in the [degraded mode](../kernel/foundations/problem-class.md).

The check that replaces the minimums on knowledge and competence, and the categories that receive a lower bound, are open questions of the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md).
