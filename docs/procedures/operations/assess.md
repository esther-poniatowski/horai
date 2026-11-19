---
tags:
  - procedure
index: "[Operations](docs/procedures/operations/_index.md)"
aliases:
  - Assess
  - Operation assess
---
# Assess

> [!QUESTION] Goal: how are the targets of the aims and the deadlines compared with the recorded work, at each planning whose cycle declares the operation?

The operation **assess** compares the targets of the [aims](../../kernel/objects/role-and-aim.md#^aim), and the hard and soft [deadlines](../../kernel/objects/deadline.md#^deadline), with the recorded work. ^assess

## Cycles

The default declarations of the season, the round and the week list *assess* among the operations of their planning, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. The targets are assessed by the same steps at each of these cycles. The deadlines are assessed by one variant per cycle:

- the cycle that allocates on the outer side, the round by default, tests the feasibility of every deadline of the plan;
- a cycle that commits tasks, the week by default, notes the deadlines whose buffer is running ahead;
- the cycle that admits the deliverables, the season by default, stops each deliverable whose deadlines no adjustment can meet.

## Records

- **Read:**
  - the targets of the aims, in the [agent settings](../../specification/agent-settings-record.md);
  - the date `completed` of each deliverable, the budgets of the work packages, and the deadlines with their computed fields, in the [level records](../../specification/level-records.md).
- **Written:**
  - a deviation entry for each missed target, and an adjustment entry for each adjustment of a deadline, in the [log record](../../specification/log-record.md);
  - the `status` of each deliverable stopped on its deadlines.

## Steps

1. **Targets.** The user reads each [target](../../kernel/objects/role-and-aim.md#^target) of an aim whose own period closes with the ending iteration. A target counts the deliverables of its aim done within its period.
2. **Missed targets.** The user records a deviation entry for each missed target. The planning of the cycle that admits the deliverables, the season planning by default, answers that deviation. That answer follows the rule on a missed target of the [aims](../../kernel/objects/role-and-aim.md#^aim).
3. **Deadlines.** The user assesses the deadlines by the variant of the cycle:
   - At the cycle that allocates on the outer side, the user runs the [deadline feasibility](../deadline-feasibility.md) on every deadline of the plan, with the budgets set by the planning, and applies its adjustments. The [feasibility test](../../kernel/processes/imposed-deadlines.md#^feasibility-test) runs per bucket of the outer side that holds the final output of each deadline, then over the plan. The user also re-estimates the date of each `hard` deadline set by a resource. The new date follows from the quantity left and its rate of consumption, as the [particular cases](../../kernel/processes/imposed-deadlines.md) of the test state.
   - At a cycle that commits tasks, the user notes each deadline whose [buffer](../../kernel/objects/deadline.md#^buffer-consumption) is running ahead. Then the [selection rule](../../kernel/processes/task-selection.md#^selection-rule) raises it.
   - At the cycle that admits the deliverables, the user stops each admitted deliverable whose deadlines no [adjustment](../../kernel/objects/deadline.md#^adjustment-order) can meet, by the rule of [admission](../../kernel/processes/plannings.md#^admission). The test of the deadlines of each candidate belongs to the operation [admit](admit.md).

When the option of imposed deadlines is off, step 3 is skipped.
