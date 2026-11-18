---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Deadline feasibility
---
# Deadline feasibility

> [!QUESTION] Goal: how are the dates that the agent cannot move tested together, before a new one is accepted or proposed, and at each cycle?

The procedure applies the [test of imposed deadlines](../kernel/processes/imposed-deadlines.md). The computations of steps 3 to 5 are done by the tool.

1. **Record.** Record the new deadline on the level that it concerns, with its strictness and the party that relies on it.
2. **Work.** Check that every work package and every exploration under each deadline has a budget. For a deliverable in exploration, state the date at which it must leave that phase, and count its appetite as its demand.
3. **Demand.** For each deadline, compute the demand and the buffer from the budgets and the estimates of the ratios.
4. **Slack.** Sort the deadlines by date, and compute the cumulative slack over the plan. The decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) leaves open the feasibility of the deadlines per bucket.
5. **Requests.** Compute the latest date of each external request under a deadline.
6. **Adjust.** If the demand exceeds the capacity at some date, apply the adjustments in their [order](../kernel/objects/deadline.md#^adjustment-order):
   1. the scope, except for a non-negotiable work package;
   2. the time of the buckets bounded `exact` or `at_most`;
   3. the date or the resource;
   4. last, the time of the buckets bounded `at_least`.

   A deadline never takes the time of the reserve that serves requests or of the overhead, as the decision on buckets states. Record each adjustment in an adjustment entry, with the work or the time that it displaces.
7. **Answer.** Accept the date, accept it with the adjustments, propose another date, or decline. An imposed date that cannot be declined is recorded with its adjustments in the same way.
