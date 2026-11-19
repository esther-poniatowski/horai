---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Deadline feasibility
---
# Deadline feasibility

> [!QUESTION] Goal: how are the dates that the agent cannot move tested together, before a new deadline is accepted or proposed, and at each round planning?

The procedure applies the [test of imposed deadlines](../kernel/processes/imposed-deadlines.md). The computations of steps 3 to 5 are done by the tool.

1. **Record.** Record the new deadline on the level that it concerns, with its strictness and the party that relies on it.
2. **Work.** Check that every work package and every exploration under each deadline has a budget. For a deliverable in exploration, state the date at which it must leave that phase, and count its appetite as its demand.
3. **Demand.** For each deadline, compute the demand at the median ratio. A rule applies that ratio once to each recorded budget. Compute the buffer, the margin pooled up to the quantile.
4. **Slack.** Sort the deadlines by date. Compute the cumulative slack first in the bucket of the outer side that holds the final output of each deadline, then over the plan. The decision on [cumulative feasibility](../adr/cumulative-feasibility.md) fixes this order. The capacity of a deadline whose work has no final output remains open in that decision.
5. **Requests.** Compute the latest date of each external request under a deadline.
6. **Adjust.** If the demand exceeds the capacity at some date, in a bucket or over the plan, apply the adjustments in their [order](../kernel/objects/deadline.md#^adjustment-order):
   1. the scope, except for a non-negotiable work package;
   2. the time of the buckets bounded `exact` or `at_most`;
   3. the date or the resource;
   4. last, the time of the buckets bounded `at_least`.

   A deadline never takes the time of the reserve that serves requests or of the overhead, as the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) states. Whether a deadline may borrow the reserve of a preparation remains open in the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md). Record each adjustment in an adjustment entry, with the work or the time that it displaces.
7. **Answer.** Accept the date, accept it with the adjustments, propose another date, or decline. An imposed date that cannot be declined is recorded with its adjustments in the same way.
