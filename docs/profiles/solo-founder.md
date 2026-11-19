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

- **Founder.** The customers and the investors evaluate this role. The role holds one aim for each type of deliverable below, offers and releases, and, as an example value, the updates to investors.
- **Administrator.** The bucket `administration` attaches to the types of deliverable of this role. The role and its aims are example values: accounts and declarations to authorities.

## Buckets

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) states.

| Bucket | Attachment | Allocation |
| --- | --- | --- |
| `product` | outer: the types of deliverable of the role of founder | a share, `exact` |
| `tooling` | outer: the types of capability other than the competence of the agent, such as the internal tools | a share, `at_most` |
| `skills` | outer: the competence of the agent, a capability | a share, `at_least` |
| `administration` | outer: the types of deliverable of the role of administrator | no amount proposed; the blocks outside the hours of high energy |
| `discovery` | inner: the tasks that produce the notes of an interview of customers, a type of output given as an example value | a share, `at_least`, in fixed blocks of interviews |
| `requests` | the reserve that serves requests, without category | a reserve; kinds outage (`immediate`) and question (`windowed`), by response mode |
| `overhead` | the overhead | a reserve per week, of at most `PT1H45M` by default |

The process assets have no bucket in this sketch, although the shares of the outer side must cover all of its categories.

The meetings with investors and partners are appointments, removed from the plannable time. An appointment may state the type of deliverable expected for it and the duration of its preparation. That duration replaces the bound per meeting of the former profile. The budget of a preparation is reserved in the weeks in which its tasks are committed, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states. Its hours count against that reserve, not against the shares. The bucket that receives the hours of an appointment remains open in the decision on buckets.

## Types of deliverable

| Type | Description | Predictability | Starting phase | Stages |
| --- | --- | --- | --- | --- |
| `offer` | tests whether customers want a product | `exploratory` | exploration | interviews · prototype · first sale |
| `release` | delivers a version of the product to its customers | `routine` | validation | build · test · launch |

## Cadences

| [Cycle](../kernel/objects/cycle.md) | Solo founder |
| --- | --- |
| Round | the cadence of the founder, with the updates to investors as deliverables of the role of founder, of a type given as an example value |

## Enabled mechanisms

| Mechanism | Setting |
| --- | --- |
| Reactive work | on, medium |
| External parties | on: customers (`consumes`, `requests`), contractors (`delegates`), investors (`reviews`) |
| Imposed deadlines | on: the end of the funds, an [exhaustion of a resource](../adr/ratified-ontology.md), is a `hard` deadline whose date the agent revises; launches promised to customers are deadlines on deliverables |
| Worth | cardinal: revenue for the value; the worth per hour rises as the funds run out |

## Notes specific to the domain

- **The runway is a hard deadline.** Its date is the funds divided by the burn rate, revised by the agent at each round planning. When the test fails, the third [adjustment](../kernel/objects/deadline.md#^adjustment-order) is to cut the burn or raise funds, levers that lie outside the allocation of attention and are recorded as such. This deadline lay on a purpose, whose record is retired, and the records do not yet state the object that carries it.
- **The phase governs the tooling.** Tooling built during exploration serves a product that may not be wanted. The [pull rule](../kernel/processes/tooling.md#^pull-rule) admits only the tools that an experiment of discovery consumes.
- **Discovery is a floor, not a phase that ends.** The sessions with customers continue during delivery, since building displaces the time of discovery first.
- **The stop by value applies fully.** The [checkpoint](../kernel/processes/uncertainty-control.md#^stop-by-value) compares the expected worth of one more interval with its cost at the current worth per hour.
