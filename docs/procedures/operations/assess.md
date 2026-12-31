---
tags:
  - procedure
index: "[Operations](docs/procedures/operations/_index.md)"
aliases:
  - Assess
  - Operation assess
---
# Assess

> [!QUESTION] Goal: how are the thresholds of the aims and the deadlines compared with the recorded work, at each planning whose cycle declares the operation?

The operation **assess** compares the thresholds of the [aims](../../kernel/objects/role-and-aim.md#^aim), and the hard and soft [deadlines](../../kernel/objects/deadline.md#^deadline), with the recorded work. ^assess

## Cycles

The default declarations of the season, the round and the week list *assess* among the operations of their planning, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. The thresholds are assessed by the same steps at each of these cycles. The test of feasibility of the deadlines belongs to this operation, as the decision on [dates and urgency](../../adr/dates-and-urgency.md) states. Each planning tests the deadlines within its own horizon, with the capacity counted at the grain of the cycle below it, as the [feasibility test](../../kernel/processes/imposed-deadlines.md#^feasibility-test) states.

## Records

- **Read:**
  - the thresholds of the aims, in the [agent settings](../../specification/agent-settings-record.md);
  - in the [level records](../../specification/level-records.md):
    - the date `reached_on` of each [milestone](../../kernel/objects/milestone.md#^milestone) of the endeavors, and the event `completed` of each endeavor;
    - the budgets of the work packages;
    - the deadlines, with their computed fields;
  - the values of the indicators of the standing outputs and of the aims, recorded by the agent in the log of indicators, `log/indicators/<year>.yml`;
- **Written:**
  - a deviation entry for each missed threshold, and an adjustment entry for each adjustment of a deadline, in the [log record](../../specification/log-record.md);
  - the maintaining tasks created by an alert, in their store of actions.

## Steps

1. **Thresholds.** The user reads each [threshold](../../kernel/objects/role-and-aim.md#^threshold) of an aim whose own period closes with the ending iteration, on the side of the deliverables or on the side of the assets.
   - A threshold on the deliverables of an aim reads a flow. The threshold states `{count, per, milestone}`, and counts the deliverables that reached its milestone within its period. One aim may state several thresholds, each on its own milestone.
   - A threshold of an aim on a type of asset or on a standing type of deliverable may count the endeavor records on the outputs that name the aim. When the threshold states `type`, in the form `{count, per, milestone, type}`, the user counts only the endeavors of that type of endeavor.
   - A threshold on an indicator reads a stock. The threshold states `{indicator, bound, level, per}`, and the last value of the indicator recorded in the log of indicators at the close of the period must meet its bound. On an aim on a type of asset or on a standing type of deliverable, the user reads the threshold on each output that names the aim.
   - Only the review reports an indicator that has no level.
2. **Missed thresholds.** The user records a deviation entry for each missed threshold. The planning of the cycle that commits endeavors, the season planning by default, answers that deviation. That answer follows the rule on a missed threshold of the [aims](../../kernel/objects/role-and-aim.md#^aim).
3. **Deadlines.** The user assesses the deadlines within the horizon of the planning:
   - The user runs the [deadline feasibility](../deadline-feasibility.md) on those deadlines, with the budgets set by the planning and the capacity counted at the grain of the cycle below, and applies its adjustments. The [feasibility test](../../kernel/processes/imposed-deadlines.md#^feasibility-test) runs per bucket of the outer side that holds the target output of each deadline, then over the plan.
   - At the cycle that allocates on the outer side, the round by default, the user also re-estimates the date of each `hard` deadline set by a resource. The new date follows from the quantity left and its rate of consumption, as the [particular cases](../../kernel/processes/imposed-deadlines.md) of the test state.
   - At a cycle that commits tasks, the week by default, the user also notes each deadline whose [buffer](../../kernel/objects/deadline.md#^buffer-consumption) is running ahead. Then the [selection rule](../../kernel/processes/task-selection.md#^selection-rule) raises it.
   - At the cycle that commits endeavors, the season by default, the user also runs the test on the deadlines of each candidate endeavor, which the [commitment of endeavors](../../kernel/processes/plannings.md#^endeavor-commitment) reads. An endeavor whose deadlines no [adjustment](../../kernel/objects/deadline.md#^adjustment-order) can meet falls under the rule of the [drop](../../kernel/processes/plannings.md#^drop).

   When the option of imposed deadlines is off, step 3 is skipped.
4. **Alerts.** For each indicator of a standard whose value recorded since the last planning crossed its [alert](../../kernel/objects/role-and-aim.md#^alert), the user creates a maintaining task on its asset, whose [trigger](../../kernel/objects/activity.md#^trigger) is `condition`. That task is one of the sources of the [floor on maintaining work](../../kernel/objects/bucket.md#^maintenance-band). The user skips the indicators of a [paused](../../kernel/objects/milestone.md#^standing-output-events) standing output.
