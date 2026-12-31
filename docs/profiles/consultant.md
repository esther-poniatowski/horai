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

The agent settings declare the roles and the aims in the form stated by the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md). Each role lists its missions in `missions`, the types of deliverable that it delivers in `delivers`, and the types of asset that serve it in `served_by`. The agent declares an aim only to state criteria, and the profile proposes no aim.

- **Consultant.** Each client evaluates this role for its own engagement. The role lists in `evaluated_by` one party of the kind `client` for each current client, such as `evaluated_by: [client-a, client-b]`. The role delivers the types `proposal`, `engagement` and `retainer`. The types of asset of the templates and the processes of the agent, the type `domain-competence` and, as a proposal, the type `field-knowledge` serve the role. The profile proposes the mission "delivers the results that its contracts sell" in `missions`.
- **Administrator.** An authority and the accountant of the agent evaluate this role. The role lists in `evaluated_by` one party of the kind `authority` and one party of the kind `accountant`, such as `evaluated_by: [authority, accountant]`, an example value. The bucket `accounting` attaches to the deliverables of this role. The role and the types that it delivers are example values: invoices and accounts. No type of asset serves the role. The profile proposes the mission "discharges the administrative obligations of the agent" in `missions`.

## Buckets

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md) states.

| Bucket | Attachment | Allocation |
| --- | --- | --- |
| `engagements` | outer: `{deliverables_of: consultant}` | a share, `exact` |
| `templates` | outer: `{asset_types: [...]}`, the types of asset of the nature artifact that hold the templates and the processes of the agent | a share, `at_most` |
| `upskilling` | outer: `{asset_types: [domain-competence]}` | a share, `at_least` |
| `market` | outer, proposed: `{asset_types: [field-knowledge]}`, of the nature attainment, whose standard holds one indicator on the state of the art of the domain of the consultant and one on the needs of its clients | a share, `at_least`; no amount proposed |
| `accounting` | outer: `{deliverables_of: administrator}` | no amount proposed; the blocks outside the hours of high energy |
| `watch` | inner, proposed: `{effect: maintains}`, `within` the bucket `market` | a share, `at_least`, a floor; no amount proposed |
| `maintenance` | inner, proposed: `{effect: maintains}`, over the whole plan | a share, `at_least`, a floor; no amount proposed |
| `requests` | `none`: the reserve that serves requests | a reserve, with the response modes that each contract states |
| `repairs` | `none`: the reserve for repairs, drawn on by the urgent repairs | a reserve, sized from the logged load of the repairs |
| `overhead` | `overhead` | a reserve of at most `PT2H30M` per week: the default, raised by the time of the options turned on |

The other types of asset, such as tools, have no bucket in this sketch, although the shares of the outer side must cover all of its categories.

The floor `maintenance` sets a lower bound on the planned maintaining work, deferred fixes included. That floor is the lower side of the [band on maintaining work](../adr/allocation-by-target-output-and-effect.md) over the whole plan. Its sources include the entries of the [register of debt](../kernel/processes/tooling.md#^debt) on the templates, whose tasks state `trigger: debt`. The sketch proposes no ceiling. An error in a delivered result is a fault, entered as a *fixing* task of `trigger: fault`. The client reports such an error as a request. Its fix is an urgent repair, drawn from the reserve `repairs`, when it cannot wait, and is deferred otherwise. The floor on maintaining work has no default amount, as the decision on allocation states, and the sketch proposes no amount yet.

*Watching* the market maintains the knowledge of its state of the art, and the floor `watch` protects it. The tasks of *watching* recur, with `trigger: schedule`. *Discovering* the needs of the clients improves the indicator of that asset on those needs, and the share of `market` protects it. A first version of a template is an endeavor that names the template in `serves`, and a template no longer used is retired, by the event `retired`.

The engagements sold by time and the meetings with clients are appointments, removed from the plannable time. The blocks of an engagement sold by time are agreed with each client. An appointment may state the type of deliverable expected for it, such as a proposal,, and the work of that deliverable prepares the appointment, as the [preparation of an appointment](../kernel/processes/capacity-allocation.md#^preparation) states. Any other appointment states the duration of its preparation when it needs one. That duration replaces the bound per meeting of the former profile. The budget of a preparation is reserved in the weeks in which its tasks are committed, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states. Its hours count against that reserve, not against the shares. Each task of a preparation reads the start of its appointment as a derived deadline, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states. The bucket that receives the hours of an appointment, such as the hours of an engagement sold by time, remains open in the decision on buckets.

## Types of deliverable

Each type states a [roadmap](../kernel/objects/milestone.md#^roadmap) template, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. The templates below are proposals of the profile. Each template places near its start an [early milestone on the product](../kernel/objects/milestone.md#^early-milestone), reached by the agent. These milestones are the outline of a proposal and the first version of the result of an engagement. A milestone reached by a party names in parentheses the kind of party written in its `reached_by`, which each deliverable resolves to one of its declared parties, as the [milestone](../kernel/objects/milestone.md#^milestone) states. Every other milestone is reached by the agent. The default domain profile ships that kind, `client`. The domain profile proposed by the consultant profile declares in `party_kinds` the kinds `authority` and `accountant` of the parties that evaluate the role of administrator.

| Type | Description | Predictability | Proposed roadmap template |
| --- | --- | --- | --- |
| `proposal` | answers a call for a new engagement | `routine` | outline of the approach and of the price written · draft complete · submitted · decision received (`client`) |
| `engagement` | delivers the result that a contract sells | `exploratory` | scoping note written · scoping note agreed (`client`) · first version of the result complete · first version of the result reviewed (`client`) · result delivered · accepted (`client`) |
| `retainer` | advises one client on request over the term of a contract; standing, `completes: false` | `routine` | none: the standard proposed holds `answer-delay`, the time to answer a request of the client, `{bound: at_most, level: <the time stated by the contract>}` |

## Cadences

| [Cycle](../kernel/objects/cycle.md) | Consultant |
| --- | --- |
| Round | the cadence of the consultant, with the steering meetings of each client as appointments |

## Settings of a typical agent

The profile proposes the values below for the [agent settings](../specification/agent-settings-record.md) of a typical agent, beside the enabled mechanisms of the next section:

- **Worth.** `scale: cardinal`: the fees for the value, the penalties for the cost of delay, and the daily rate for the `worth_per_hour`.
- **Energy.** No span of `energy.high` is proposed, since the hours of high energy differ between agents.
- **Parameters.** No override is proposed: the defaults of the [parameters](../kernel/foundations/parameters.md#^parameter-table) apply.

## Enabled mechanisms

| Mechanism | Setting |
| --- | --- |
| Reactive work | on, medium to heavy |
| External parties | on: each client is the party to whom the agent is accountable for its engagement (`imposes`, `consumes`, `reviews`, `requests`), with its own latency on a proposal and on an engagement; subcontractors (`delegates`) |
| Imposed deadlines | on, dominant: contractual dates, `hard` where a penalty applies, on the milestones of the engagements, whose party is the client |

## Notes specific to the domain

- **Time sold is not a share.** An engagement sold by time removes its blocks, as appointments, from the [plannable capacity](../kernel/objects/availability.md#^plannable-capacity), and the shares apply to what remains. Within a block, the work of the client is ordered by the selection rule, but no appetite bounds the block, whose length the contract fixes.
- **Several parties to whom the agent is accountable.** Each client holds the agent accountable for its own engagement, and the agent alone sees the sum of the commitments. Therefore, the [cumulative test](../kernel/processes/imposed-deadlines.md#^feasibility-test) is run before a new engagement is committed or a date is promised. The test runs first in the bucket `engagements`, the bucket of every engagement, then over the whole plan.
- **The floors have no price.** An hour sold has an observed value and an hour of upskilling has none. The ninth [commitment](../kernel/foundations/commitments.md#^c-valuation) forbids a reduction of the floors on that ground. The check of the [agent settings](../specification/agent-settings-record.md) that would bound the time sold, by requiring floors on some categories, remains open in the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md).
- **A retainer stands until its contract ends.** A retainer is a standing deliverable, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states, and takes no place under a cap. The retainer is retired, by the event `retired`, when its contract ends.
- **Ordering by the ratio.** Among the work packages of client work that no deadline orders, the [ratio of the cost of delay to the remaining work](../kernel/processes/task-selection.md#^valuation-key) decides.
