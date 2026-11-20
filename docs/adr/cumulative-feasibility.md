---
tags:
  - decision
status: accepted
created: 2026-11-11
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Cumulative feasibility of deadlines
---
# Cumulative feasibility of deadlines

> [!QUESTION] Goal: how are several deadlines tested, so that each is not checked against capacity that the others also claim?

The first statement of the extension computed the slack of one deadline against the whole capacity of its stream. Three deadlines in one stream, each needing 60% of it, all passed, although the plan was infeasible.

> [!WARNING] Partly replaced
> The decision on [buckets and capacity allocation](buckets-and-capacity-allocation.md) replaced the capacity per stream, and this decision, amended in place on 2026-11-18, tests the deadlines per bucket.
> The decision on [dates and urgency](dates-and-urgency.md) places a deadline on a milestone or a task only, and a work package and an endeavor derive theirs. That decision runs the test at every planning that declares *assess*, over its horizon, at the grain of the cycle below.

## Decision

The deadlines are tested together. Sorted by date, the demand of every deadline up to the $k$-th, with its buffer, must fit in the capacity available until the $k$-th date, first in the bucket of the outer side that holds the final output of each deadline, then over the plan, as the [slack](../kernel/objects/deadline.md#^slack) and the [feasibility test](../kernel/processes/imposed-deadlines.md#^feasibility-test) state. The demand is planned at the median ratio, and the buffer pools the margin up to the quantile.

## Constraints that decide the test

- **One agent serializes its work.** Its feasibility for a set of deadlines is that of a single resource, for which the cumulative test of earliest-deadline-first scheduling is the exact condition with known work.
- **The margin must be counted once.** The first statement planned at the quantile and added a buffer, which counted the margin twice.
- **A promise must pass the same test as an imposed date,** or the guard against self-set dates leaks through promises.
- **A deadline borrows only in the fixed order of adjustments.** A test over the whole plan alone would count the floors of the other buckets in the capacity of a deadline, before the [order of adjustments](../kernel/objects/deadline.md#^adjustment-order) lets a deadline take them.

## Options weighed

- **Per-deadline slack.** Rejected for the first constraint.
- **A test over the plan only.** Rejected by the author for the fourth constraint.
- **A full schedule by simulation.** Not adopted: the work is estimated, so the precision of a schedule would be false, and the cumulative test gives the same verdict on feasibility.

## Consequences

- A deadline attaches to any level, and its work is the remaining work below it.
- The kind `resource` is added for a date that follows the consumption of a resource.
- The buffer has a defined consumption, which the selection rule reads.
- A failure of the test in a bucket opens the order of adjustments, whose second step is the only recorded transfer of time between buckets.
- The capacity of a deadline whose work has no final output remains open.
