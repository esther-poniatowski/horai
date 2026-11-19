---
tags:
  - theory
index: "[Processes](docs/kernel/processes/_index.md)"
aliases:
  - Protection of imposed deadlines
  - Feasibility test
---
# Protection of imposed deadlines

> [!QUESTION] Goal: how are the dates that the agent cannot move tested together for feasibility, and what is adjusted when the test fails?

## Feasibility test

The [cumulative slack](../objects/deadline.md#^slack) of every deadline of the plan is computed at two moments. The first is the acceptance or the proposal of a [deadline](../objects/deadline.md). The second is each planning of the cycle that allocates on the outer side, the round planning by default. All deadlines are tested together against the capacity $C(D)$ that their work receives until each date. The test runs first in the bucket of the outer side that holds the final output of each deadline, then over the plan. ^feasibility-test

A failure of the test opens the adjustments in their fixed order. The adjustments draw on the [buckets](../objects/bucket.md) by their bound:

- a bucket bounded `exact` or `at_most` gives up its time at the second adjustment;
- a bucket bounded `at_least` gives up its time only at the last adjustment;
- the reserve that serves requests and the overhead never give up their time.

The decision on [cumulative feasibility](../../adr/cumulative-feasibility.md) states why the test runs per bucket. A test over the plan alone would count the floors of the other buckets in the capacity of a deadline, before the order of adjustments lets the deadline take them. A failure of the test in a bucket opens the order of adjustments, whose second step is the only recorded transfer of time between buckets. The capacity of a deadline whose work has no final output remains open. Whether a deadline may borrow the reserve of a preparation remains open as well, as the decision on the [fit of work to capacity](../../adr/fit-of-work-to-capacity.md) states.

## Outcomes

| Condition, for every $k$ | Outcome |
| --- | --- |
| $s_k \ge 0$ | accepted |
| $s_k < 0$, but $C(D_k) \ge \sum_{j \le k} W_j$ | accepted with a warning: the buffers are partly unfunded |
| $C(D_k) < \sum_{j \le k} W_j$ | the [adjustments](../objects/deadline.md#^adjustment-order) are opened |

Each adjustment is recorded with what it displaces, so that the cost of the deadline is visible. ^recorded-adjustment

## Particular cases

- **Exploration gives no estimate.** A deliverable in [exploration](../objects/phase.md) has no estimate of its remaining work. Its demand is the appetite of its explorations, and the plan states the date at which it must have left that phase. The test reports the deadline as a risk until then.
- **A deadline set by a resource is re-estimated.** The exhaustion of a resource, such as funds, is a `hard` deadline. The agent re-estimates its date, which no party can move, at each planning of the cycle that allocates on the outer side, from the quantity left and its rate of consumption.
- **External dependencies give latest dates.** The [latest date of each request](external-coordination.md#^three-acts) is computed with the test, and a request whose latest date has passed opens its fallback.

## Guards

- **Only dates that the agent cannot move alone are deadlines.** A date set for oneself [is not one](../objects/deadline.md#^no-self-deadline), which prevents the inflation of dates that the [diagnosis](../foundations/diagnosis.md) describes. A date proposed to a party passes the test first.
- **A deadline does not cancel a checkpoint.** An exploration under a deadline keeps its appetite, which is part of the demand that the test checks.
- **Repeated suspension of the floors is a deviation.** It shows that the commitments accepted exceed the capacity, which the [admission](plannings.md#^admission) corrects.

The steps are given in the [procedure for a deadline](../../procedures/deadline-feasibility.md).
