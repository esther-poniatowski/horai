---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Cycle planning
---
# Cycle planning

> [!QUESTION] Goal: how are the [work packages](../kernel/objects/work-package.md) and the explorations of a cycle selected, and how are their budgets assigned?

The session lasts `ritual_durations.cycle_planning` and takes place in the cool-down.

1. **Close.** For each work package of the ending cycle, record its decision entry if none is recorded yet. Record `done` for a completed work package, and a [checkpoint decision](checkpoint-decision.md) for a work package whose budget was consumed or that remains unfinished. A work package carried into the next cycle needs a decision `renew` or `reduce`; without it, its budget keeps counting the time spent in the ending cycle. Let the tool recompute the [estimates](../kernel/foundations/parameters.md#^parameter-kinds). Read each target of an [aim](../kernel/objects/role-and-aim.md) whose period closes with the cycle.
2. **Phases.** Confirm or change the [phase](../kernel/objects/phase.md) of each active deliverable, and record each transition with its reason. Run `horai stages` to create the work packages of the stages that the deliverables have reached, and state the `acceptance_criteria` of each such work package whose stage delivers a result.
3. **Select.** List the open work packages and explorations, with or without a parent, whose dependencies are done or will be within the cycle. The phase of each deliverable decides which of its work packages exist.
4. **Classify.** Assign each selected work package its [predictability](../kernel/objects/appetite.md#^predictability-classes), by threshold where the calibration is on.
5. **Budget.** Give an estimate to each `routine` work package, corrected by the median ratio of the `routine` work packages of its [class of calibration](../kernel/processes/uncertainty-control.md#^calibration), or three durations whose PERT value is its estimate. The decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) leaves open the class of calibration on buckets. Give an appetite to each `exploratory` work package and to each exploration. Under a cardinal worth, state the value and the cost of delay of each work package; under an ordinal worth, give each work package its `rank`.
6. **Feasibility.** Run the [deadline feasibility](deadline-feasibility.md) on all deadlines of the plan, with the budgets of step 5 included, and apply its adjustments.
7. **Fit.** Sum the budgets and compare the sum with the capacity of the cycle in the [calendar record](../specification/calendar-record.md). Remove the work packages of lowest rank until the sum fits, never a [non-negotiable](../kernel/foundations/commitments.md#^c-non-negotiable) work package. That decision also leaves open whether the fit holds per bucket.
8. **Pull.** For each selected work package, list the artifacts that it needs. Open a [tooling request](tooling-request.md) for each artifact that no existing means produces, and an [external request](external-request.md) for each artifact that a party supplies.
9. **Reserve.** Where reactive work is on, read the computed length of the request windows, and place them between the blocks, as the time of the reserve that serves requests.
10. **Commit.** Record the cycle on each selected work package, so that its tasks enter the [state](../kernel/objects/commitment-state.md#^state-rule) `cycle`. Move to the archive each one-off loose task that no weekly review has committed for `orphan_cycles` cycle plannings, except the tasks that the [orphan rule](../kernel/objects/work-hierarchy.md#^orphan-rule) spares.

