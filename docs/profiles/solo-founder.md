---
tags:
  - profile
  - wip
index: "[Profiles](docs/profiles/_index.md)"
aliases:
  - Solo founder profile
---
# Solo founder

> [!QUESTION] Goal: which values configure the kernel for the founder of an early company, who builds a product, seeks its market and answers to the funds that remain?

> [!WARNING] Sketch
> This profile tests the generality of the kernel. No use has validated its values.

## Roles and aims

The agent settings declare the roles and the aims in the form stated by the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md). Each role lists its missions in `missions`, the types of deliverable that it delivers in `delivers`, and the types of asset that serve it in `served_by`. The agent declares an aim only to state criteria, and the profile proposes no aim.

- **Founder.** The customers and the investors evaluate this role. The role lists in `evaluated_by` parties of the kinds `customer` and `investor`, such as `evaluated_by: [pilot-customer, seed-fund]`. The role delivers the types `offer` and `product`, the product in operation. As an example value, the role also delivers the updates to investors, of a type that the profile leaves unnamed. The types of asset of the internal tools, the type `domain-competence` and, as a proposal, the type `field-knowledge` serve the role. The profile proposes the mission "serves the customers with the product" in `missions`.
- **Administrator.** An authority and the accountant of the agent evaluate this role. The role lists in `evaluated_by` one party of the kind `authority` and one party of the kind `accountant`, such as `evaluated_by: [authority, accountant]`, an example value. The bucket `administration` attaches to the deliverables of this role. The role and the types that it delivers are example values: accounts and declarations to authorities. No type of asset serves the role. The profile proposes the mission "discharges the administrative obligations of the agent" in `missions`.

## Buckets

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md) states.

| Bucket | Attachment | Allocation |
| --- | --- | --- |
| `product` | outer: `{deliverables_of: founder}` | a share, `exact` |
| `tooling` | outer: `{asset_types: [...]}`, the types of asset of the nature artifact that hold the internal tools | a share, `at_most` |
| `skills` | outer: `{asset_types: [domain-competence]}` | a share, `at_least` |
| `market` | outer, proposed: `{asset_types: [field-knowledge]}`, of the nature attainment, whose standard holds one indicator on the needs of the customers and one on the state of the art of the market | a share, `at_least`; no amount proposed |
| `administration` | outer: `{deliverables_of: administrator}` | no amount proposed; the blocks outside the hours of high energy |
| `watch` | inner, proposed: `{effect: maintains}`, `within` the bucket `market` | a share, `at_least`, a floor; no amount proposed |
| `maintenance` | inner, proposed: `{effect: maintains}`, `within` the bucket `product` | a share, `at_least`, a floor; no amount proposed |
| `requests` | `none`: the reserve that serves requests | a reserve; kinds outage (`immediate`), whose fix draws on `repairs`, and question (`windowed`), by response mode |
| `repairs` | `none`: the reserve for repairs, drawn on by the urgent repairs | a reserve, sized from the logged load of the repairs |
| `overhead` | `overhead` | a reserve per week, of at most `PT1H25M` by default |

The other types of asset, such as templates, have no bucket in this sketch, although the shares of the outer side must cover all of its categories.

The floor `maintenance` sets a lower bound on the planned maintaining work on the product, deferred fixes included. That floor is the lower side of the [band on maintaining work](../adr/allocation-by-target-output-and-effect.md) within `product`. Its sources are the recurring updates of dependencies, of `trigger: schedule`, and the entries of the [register of debt](../kernel/processes/tooling.md#^debt), of `trigger: debt`. The sketch proposes no ceiling. An outage is a fault that blocks the use of the product, entered as a *fixing* task of `trigger: fault`. The outage reaches the agent as a request. Its fix cannot wait, so the fix is an urgent repair, drawn from the reserve `repairs`. The floor on maintaining work has no default amount, as the decision on allocation states, and the sketch proposes no amount yet.

The interviews that test an offer serve that offer, so their hours are charged to it under `product`. *Discovering* the needs of the customers continues once building starts, and improves the indicator on those needs of the asset of the type `field-knowledge`. The share `at_least` of `market` protects that time. *Watching* the market maintains the knowledge of its state of the art, and the floor `watch` protects it. The tasks of *watching* recur, with `trigger: schedule`.

The meetings with investors and partners are appointments, removed from the plannable time. An appointment may state the type of deliverable expected for it, and the work of that deliverable prepares the appointment, as the [preparation of an appointment](../kernel/processes/capacity-allocation.md#^preparation) states. Any other appointment states the duration of its preparation when it needs one. That duration replaces the bound per meeting of the former profile. The budget of a preparation is reserved in the weeks in which its tasks are committed, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states. Its hours count against that reserve, not against the shares. Each task of a preparation reads the start of its appointment as a derived deadline, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states. The bucket that receives the hours of an appointment remains open in the decision on buckets.

## Types of deliverable

Each type states a [roadmap](../kernel/objects/milestone.md#^roadmap) template, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. The templates below are proposals of the profile. The first milestone of each template is its [early milestone on the product](../kernel/objects/milestone.md#^early-milestone), and a milestone reached by a party names in parentheses the kind of party written in its `reached_by`, which each deliverable resolves to one of its declared parties, as the [milestone](../kernel/objects/milestone.md#^milestone) states. The domain profile proposed by the solo founder profile declares in `party_kinds` the kinds below:

- `customer`, the kind named in the templates;
- `investor`, the kind of a party that evaluates the role of founder;
- `authority` and `accountant`, the kinds of the parties that evaluate the role of administrator;
- `contractor`, the kind of a party that receives work delegated by the agent.

| Type | Description | Predictability | Proposed roadmap template |
| --- | --- | --- | --- |
| `offer` | tests whether customers want a product | `exploratory` | offer stated with its price and shown to customers · prototype complete · prototype used by a customer (`customer`) · first sale (`customer`) |
| `product` | serves the customers with the product in operation; standing, `completes: false` | `routine`, of the type of endeavor `release` | in `endeavors: {release: {milestones}}`, the template of a release, an endeavor on the product: minimal version running end to end · checks passed · launched |

An offer completes at its first sale. The product in operation is then a new standing deliverable, since no deliverable passes from one-shot to standing, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states. Each release is an endeavor that names the product in `serves`, and its hours are charged to the product. The standard of the product holds indicators, such as its availability to the customers, `{bound: at_least, level: 0.99, per: P1M}`.

## Cadences

| [Cycle](../kernel/objects/cycle.md) | Solo founder |
| --- | --- |
| Round | the cadence of the founder, with the updates to investors as deliverables of the role of founder, of a type given as an example value |

## Settings of a typical agent

The profile proposes the values below for the [agent settings](../specification/agent-settings-record.md) of a typical agent, beside the enabled mechanisms of the next section:

- **Worth.** `scale: cardinal`: the revenue for the value; the `worth_per_hour` rises as the funds run out.
- **Energy.** No span of `energy.high` is proposed, since the hours of high energy differ between agents.
- **Parameters.** No override is proposed: the defaults of the [parameters](../kernel/foundations/parameters.md#^parameter-table) apply.

## Enabled mechanisms

| Mechanism | Setting |
| --- | --- |
| Reactive work | on, medium |
| External parties | on: customers (`consumes`, `requests`), contractors (`delegates`), investors (`reviews`) |
| Imposed deadlines | on: the end of the funds, an [exhaustion of a resource](../adr/ratified-ontology.md), is a `hard` deadline on the milestone `first sale` of an offer, whose date the agent revises; a launch promised to customers is the deadline of the milestone `launched` of the endeavor of its release |

## Notes specific to the domain

- **The runway is a hard deadline.** Its date is the funds divided by the burn rate, revised by the agent at each round planning. The runway is placed on the milestone on which the survival of the company depends, such as the first sale of an offer, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. This deadline names its resource, the funds, in `deadline: {due_by, strictness, resource}`, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states. When the test fails, the third [adjustment](../kernel/objects/deadline.md#^adjustment-order) is to cut the burn or raise funds, levers that lie outside the allocation of attention and are recorded as such. When no adjustment saves the deadline, the planning of the cycle that commits endeavors decides whether to drop the offer. A product whose operation stops is retired, by the event `retired`.
- **The early milestone governs the tooling.** Tooling built before an offer has been shown to customers serves a product that may not be wanted. The [pull rule](../kernel/processes/tooling.md#^pull-rule) admits only the tools that an experiment of discovery consumes.
- **Discovery does not end with the first sale.** The sessions with customers continue while releases are built, since building displaces the time of discovery first. The share `at_least` of the bucket `market`, a proposal of this sketch, protects that time.
- **The drop by value applies fully.** The [checkpoint](../kernel/processes/uncertainty-control.md#^drop-by-value) compares the expected worth of one more interval with its cost at the current worth per hour.
