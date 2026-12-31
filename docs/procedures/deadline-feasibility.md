---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Deadline feasibility
---
# Deadline feasibility

> [!QUESTION] Goal: how are the dates that the agent cannot move tested together, before a new deadline is accepted or proposed, and at each planning that declares the operation *assess*?

The procedure applies the [test of imposed deadlines](../kernel/processes/imposed-deadlines.md). The computations of steps 3 to 5 are done by the tool. At a planning, the procedure tests the deadlines within the horizon of the planning, with the capacity counted at the grain of the cycle below it, as the [feasibility test](../kernel/processes/imposed-deadlines.md#^feasibility-test) states.

1. **Record.** Record the new deadline, `{due_by, strictness, party}` or `{due_by, strictness, resource}`, on the milestone or the task that it concerns, by the [placement of a deadline](../kernel/objects/deadline.md#^deadline-placement). The party that relies on the date, or the resource whose exhaustion fixes it, is required. A deadline shared by several endeavors is placed on an umbrella milestone.
2. **Work.** Check that every work package and every task under each deadline has a budget: an estimate or an appetite for a work package, and a budget for a task. For a deadline beyond the next milestone of a [roadmap](../kernel/objects/milestone.md#^roadmap), add the prior estimates of the work that reaches the later milestones, each stated in the field `estimate` of its [milestone](../kernel/objects/milestone.md#^milestone).
3. **Demand.** For each deadline, compute the demand at the median ratio. A rule applies that ratio once to each recorded budget. Compute the buffer, the margin pooled up to the quantile.
4. **Slack.** Sort the deadlines by date. Compute the cumulative slack first in the bucket of the outer side that holds the target output of each deadline, then over the plan. The decision on [cumulative feasibility](../adr/cumulative-feasibility.md) fixes this order. The capacity of a deadline whose work has no target output remains open in that decision.
5. **Requests.** Compute the latest date of each external request under a deadline.
6. **Adjust.** If the demand exceeds the capacity at some date, in a bucket or over the plan, apply the adjustments in their [order](../kernel/objects/deadline.md#^adjustment-order):
   1. the scope, except for a non-negotiable work package;
   2. the time of the buckets bounded `exact` or `at_most`;
   3. the date or the resource;
   4. last, the time of the buckets bounded `at_least`.

   A deadline never takes the time of the reserve that serves requests or of the overhead, as the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) states. Whether a deadline may borrow the reserve of a preparation remains open in the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md). Record each adjustment in an adjustment entry, with the work or the time that it displaces.
7. **Answer.** Accept the date, accept it with the adjustments, propose another date, or drop the candidate that carries the date. An imposed date that leaves the agent no choice is recorded with its adjustments in the same way. An endeavor whose deadlines no adjustment can meet falls under the rule of the [drop](../kernel/processes/plannings.md#^drop).
