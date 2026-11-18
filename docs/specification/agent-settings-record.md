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

The agent settings describe the situation of one agent, whereas the [domain profile](domain-profile-record.md) declares the vocabulary of a domain, as the decision on [settings, profiles and records](../adr/settings-and-profiles.md) separates them. The agent settings declare the roles of the agent, their aims with their targets, and the buckets. All their fields are authored. The agent rewrites them when its situation changes.

> [!IMPORTANT] Names left open
> The records fix the content of the agent settings. The file that holds them and most of their field names remain open. A field written *open* below holds content that a record ratifies under no name yet.

## Roles and aims

A [role](../kernel/objects/role-and-aim.md) is a mission assigned to the agent and evaluated by a party through the deliverables required of it, such as the roles of researcher, teacher or administrator, as the decision on [roles, outputs and activities](../adr/roles-outputs-and-activities.md) states. An agent holds one role or several. An aim is a deliverable type bound to a role, as the decision on [aims and targets](../adr/aims-and-targets.md) states: peer-reviewed articles are an aim of the role of researcher.

| Field | When it is required | Values | Source |
| --- | --- | --- | --- |
| *open*: the roles | always | one entry per role of the agent, each holding its aims | [roles, outputs and activities](../adr/roles-outputs-and-activities.md) |
| *open*: the aims of a role | per role | one entry per aim, each naming a deliverable type of the domain profile, with its characteristic properties and its typical acceptance criteria | [aims and targets](../adr/aims-and-targets.md) |
| *open*: the targets of an aim | optional | quantitative targets, each over a period, such as two articles per year | [aims and targets](../adr/aims-and-targets.md) |

A target is read at the review that closes its period: the weekly review, the cycle planning or the strategic review. The strategic review assesses the admission criteria on the aims.

## Buckets

A [bucket](../kernel/objects/bucket.md) is a named amount of time, as the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) states. Each bucket attaches to one of four objects:

- on the **outer side**, a set of types of [final output](../kernel/objects/output.md), deliverable types or types of asset, such as articles and posters without slides, or tools;
- on the **inner side**, a set of tasks stated by a filter on their task class, their [activity](../kernel/objects/activity.md) and the type of output that they produce, such as maintenance, or the activities *surveying* and *watching*;
- the overhead;
- no category, for the reserve that serves requests.

| Field | When it is required | Values | Source |
| --- | --- | --- | --- |
| *open*: the name of the bucket | always | the name by which the blocks and the views name the bucket | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| *open*: the attachment | always | a set of types of final output, a filter on the task class, the activity and the type produced, the overhead, or no category | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `mode` | always | `share`, a fraction of the plannable time, or `reserve`, a duration set aside before the shares are divided | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `bound` | always | `at_least`, a floor · `exact`, a fixed amount · `at_most`, a ceiling | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `amount` | always | a fraction for a share, a duration for a reserve | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |
| `per` | optional | `day` · `week` · `cycle`; `week` when absent | [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |

The buckets of the outer side receive the shares, and the buckets of the inner side receive only floors and ceilings, such as maintenance between 10 % and 20 % of the plannable time. Any bucket may state its amount as a reserve, and the records name three reserves:

- the reserve of the overhead serves the planning rituals, at most `PT1H45M` per week by default;
- the reserve that serves requests holds time for work whose category is unknown when the time is set aside. Its amount is a prior, which the logged load replaces;
- the hours of the category without final output are served by a reserve, calibrated from the logged load in the same way.

The bound has one meaning in every rule that reads it:

- an amount bounded `at_least` holds against unrecorded departures, such as an overrun, and against every recorded adjustment until the last one;
- an amount bounded `exact` holds against unrecorded departures, and yields to a recorded adjustment;
- an amount bounded `at_most` bounds the hours of its bucket, and yields to a recorded adjustment.

A bucket states no further property. The request windows, the protection of an amount and the borrowing under a deadline follow from its attachment and its bound.

## Fields whose placement is open

The decision on [settings, profiles and records](../adr/settings-and-profiles.md) leaves open whether the fields below belong to the agent settings or to the domain profile. The [domain profile record](domain-profile-record.md) lists them.

## Checks

- **Disjoint sides.** The buckets of one side are disjoint, so that no hour counts twice on a side. The check rejects two filters of the inner side that admit a common task.
- **Cover of the outer side.** The shares of the outer side cover all of its categories. The buckets of the inner side need not cover every task.
- **Coherent form.** The check rejects an incoherent combination of `mode` and `amount`, such as a share stated as a duration.
- **Poor week.** The floors, the reserves and the shares fit in the [plannable capacity](../kernel/objects/availability.md#^plannable-capacity) of a poor week.
- **Discretion.** The reserves and the appointments leave at least `discretion_min` of the capacity, or the settings state that the agent runs in the [degraded mode](../kernel/foundations/problem-class.md).

The check that replaces the minimums on knowledge and competence, and the categories that receive a lower bound, are open questions of the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md).
