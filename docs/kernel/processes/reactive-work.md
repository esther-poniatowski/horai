---
tags:
  - theory
index: "[Processes](docs/kernel/processes/_index.md)"
aliases:
  - Reactive work
  - Response mode
  - Reserve
  - Triage
  - Repairs
---
# Reactive work

> [!QUESTION] Goal: how are unplanned requests served within their expected time of response, without displacing the planned work at the moment of their arrival?

A **request** is a demand that an [external party](../objects/external-party.md) sends at a time that the plan did not fix, with an expected time of response. The requests answered in request windows are served by the reserve that serves requests. That reserve is a [bucket](../objects/bucket.md) attached to no category, since the category of a request is unknown when its time is set aside. Each request has a **kind**, which the domain profile declares, such as a defect report or a question. ^request

## Response modes

The **response mode** of a kind of request states how fast the agent answers a request of that kind. Each kind of request states its default response mode, and `check` rejects a kind without one, as the decision on [classes of service](../../adr/classes-of-service.md) states. The record of the parties, `parties.yml`, may state a response mode per kind of request for each party. The decision on [parties, derived deliverables and the lifetimes of the profile](../../adr/parties-and-derived-deliverables.md) records this field. Three response modes are distinguished. ^response-modes

| Response mode | Served | Effect on the plan |
| --- | --- | --- |
| `immediate` | at once | interrupts the current block; the interruption is logged and counted in the reactive load |
| `windowed` | in the next [request window](../objects/cycle.md#^window) | none on the blocks |
| `scheduled` | as planned work | enters the inbox, then a plan through the week planning |

The response mode `immediate` is the one exception to the seventh [commitment](../foundations/commitments.md#^c-reserve). That response mode is kept for the requests whose delay harms a party beyond repair within a day. The response times of the response modes remain open, since the decision on [settings, profiles and records](../../adr/settings-and-profiles.md) leaves their placement open.

A response mode differs from a class of service. The class of service of a task is one of the four classes of Kanban, computed from the fields of the task, as the decision on [classes of service](../../adr/classes-of-service.md) states.

## Reserve

The reserve that serves requests is spent in the request windows, placed between blocks. The agent settings state it as a duration per day or per week. That duration is a prior, which the logged load replaces. A person who serves requests only in request windows is not a queue with continuous service. The time of response is dominated by the gap between two request windows. The question is therefore how often the load of one request window exceeds its length. ^reserve

- **Length of a request window.** A request window lasts the quantile `window_quantile` of the logged reactive load per request window, so that the load of a request window exceeds its length on a known fraction of days. *Example*: with five requests a day of ten minutes each, arriving at random, a daily request window sized on the mean (50 minutes) overflows on about half of the days, and one sized on the 0.9 quantile (80 minutes) on about 7%.
- **Placement.** The request windows are placed so that the gap between two request windows is shorter than the time of response of the response mode `windowed`.
- **Stability.** The weekly reserve $r$ exceeds the mean weekly load $\ell$, so that $\rho = \ell / r < 1$. Above it, the backlog of requests grows without bound, as [queueing theory](../../references/queueing-and-reactive-work.md) shows. This is a necessary condition, not a rule of sizing.
- **An unused request window returns to the plan.** The reserve is therefore a bound and not a cost. Its time also serves the tasks whose request is not sent yet, as the [key of the hand-off](task-selection.md#^hand-off-key) states.
- **Protected from deadlines.** A deadline never takes the time of the reserve that serves requests, as the [allocation of capacity](capacity-allocation.md) states.
- **Discretion.** When the reserve and the blocks of the appointments leave less than `discretion_min` of the capacity, the method degrades as the [boundaries of the class](../foundations/problem-class.md) state.

## Triage

Each request receives exactly one of four outcomes. ^triage

1. **Respond**, within its response mode, when the response fits in a request window.
2. **Convert**, when the response exceeds a request window: the request becomes a task or a work package, and enters a plan with the origin `request`. Its hours count in the buckets of its categories, as the hours of any task do. When conversions persist over an iteration of the cycle that allocates on the outer side, the round by default, they are recorded as a deviation. That deviation is submitted to the planning of the cycle that commits endeavors, the season planning by default, which may change the allocation.
3. **Redirect**, to the party that can serve it.
4. **Drop**, with the reason stated to the requester.

- **No request is served at once for its brevity.** The rule 2-20-2-2 of the [time-management course](../../references/time-management-course.md) serves a request of two minutes at once. The triage departs from that first step, since each interruption restarts the build-up of concentration that the course itself states; only the response mode `immediate` interrupts a block. The later steps of the rule, to negotiate a deadline or a priority, are the conversion and its feasibility test.
- **The count of the hours served from a reserve remains open,** as the decision on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md) lists among its amendments.

## Repairs

An urgent repair is unplanned maintaining work: it enters the plan as the ninth [lateral entry](plannings.md#^lateral-entries), because the fault that it fixes blocks work and cannot wait. The repair draws on the [reserve for repairs](../objects/bucket.md#^maintenance-band), and not on the reserve that serves requests, as the decision on [allocation by target output and effect](../../adr/allocation-by-target-output-and-effect.md) states. The reserve for repairs belongs to the core of the method, and not to the option of reactive work. A fix that can wait is deferred, and counts in the band on maintaining work. A block of repairs is sized as a request window, on the logged load of the repairs, as the [blocks of a reserve](capacity-allocation.md#^reserve-blocks) state. ^repairs

## Recurrence

A kind of request that reaches `recurrence_threshold` occurrences pulls [tooling](tooling.md#^pull-rule): a documented answer, a template or an automated response. Reactive load is thereby the one source of work that the method aims to reduce.

The steps are given in the [triage procedure](../../procedures/request-triage.md).
