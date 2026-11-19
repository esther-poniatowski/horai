---
tags:
  - profile
  - wip
index: "[Profiles](docs/profiles/_index.md)"
aliases:
  - Consultant profile
---
# Consultant

> [!QUESTION] Goal: which values configure the kernel for an independent consultant, who serves several clients under contractual dates and sells its time at a known price?

> [!WARNING] Sketch
> This profile tests the generality of the kernel. No use has validated its values.

## Roles and aims

- **Consultant.** Each client evaluates this role for its own engagement. The role holds one aim for each type of deliverable below: proposals and engagements.
- **Administrator.** The bucket `accounting` attaches to the types of deliverable of this role. The role and its aims are example values: invoices and accounts.

## Buckets

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) states.

| Bucket | Attachment | Allocation |
| --- | --- | --- |
| `engagements` | outer: the types of deliverable of the role of consultant | a share, `exact` |
| `templates` | outer: the types of process asset, such as templates and processes | a share, `at_most` |
| `upskilling` | outer: the competence of the agent, a capability | a share, `at_least` |
| `accounting` | outer: the types of deliverable of the role of administrator | no amount proposed; the blocks outside the hours of high energy |
| `watch` | inner: the tasks of the activity *watching* | a share, `at_least` |
| `requests` | the reserve that serves requests, without category | a reserve, with the response modes that each contract states |
| `overhead` | the overhead | a reserve of at most `PT2H30M` per week: the default, raised by the time of the options turned on |

The capabilities other than the competence of the agent have no bucket in this sketch, although the shares of the outer side must cover all of its categories.

The engagements sold by time and the meetings with clients are appointments, removed from the plannable time. The blocks of an engagement sold by time are agreed with each client. An appointment may state the type of deliverable expected for it, such as a proposal, and the duration of its preparation. That duration replaces the bound per meeting of the former profile. The budget of a preparation is reserved in the weeks in which its tasks are committed, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states. Its hours count against that reserve, not against the shares. The bucket that receives the hours of an appointment, such as the hours of an engagement sold by time, remains open in the decision on buckets.

## Types of deliverable

| Type | Description | Predictability | Starting phase | Stages |
| --- | --- | --- | --- | --- |
| `proposal` | answers a call for a new engagement | `routine` | delivery | draft · submission |
| `engagement` | delivers the result that a contract sells | `exploratory` | exploration | scoping note · deliverable · acceptance |

## Cadences

| [Cycle](../kernel/objects/cycle.md) | Consultant |
| --- | --- |
| Round | the cadence of the consultant, with the steering meetings of each client as appointments |

## Enabled mechanisms

| Mechanism | Setting |
| --- | --- |
| Reactive work | on, medium to heavy |
| External parties | on: each client is the party to whom the agent is accountable for its engagement (`imposes`, `consumes`, `reviews`, `requests`), with its own latency on a proposal and on an engagement; subcontractors (`delegates`) |
| Imposed deadlines | on, dominant: contractual dates, `hard` where a penalty applies |
| Worth | cardinal: fees for the value, penalties for the cost of delay, the daily rate for the worth per hour |

## Notes specific to the domain

- **Time sold is not a share.** An engagement sold by time removes its blocks, as appointments, from the [plannable capacity](../kernel/objects/availability.md#^plannable-capacity), and the shares apply to what remains. Within a block, the work of the client is ordered by the selection rule, but no appetite bounds the block, whose length the contract fixes.
- **Several parties to whom the agent is accountable.** Each client holds the agent accountable for its own engagement, and the agent alone sees the sum of the commitments. Therefore, the [cumulative test](../kernel/processes/imposed-deadlines.md#^feasibility-test) is run before a new engagement is accepted or a date is promised. The test runs first in the bucket `engagements`, the bucket of every engagement, then over the whole plan.
- **The floors have no price.** An hour sold has an observed value and an hour of upskilling has none. The ninth [commitment](../kernel/foundations/commitments.md#^c-valuation) forbids a reduction of the floors on that ground. The check of the [agent settings](../specification/agent-settings-record.md) that would bound the time sold, by requiring floors on some categories, remains open in the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md).
- **Ordering by the ratio.** Among the work packages of client work that no deadline orders, the [ratio of the cost of delay to the remaining work](../kernel/processes/task-selection.md#^valuation-key) decides.
