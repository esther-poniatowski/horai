---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Cycle planning
---
# Cycle planning

> [!QUESTION] Goal: how are the [work packages](../kernel/objects/work-package.md) and the explorations of a cycle selected, and how are their budgets assigned and fitted to the buckets?

The session lasts `ritual_durations.cycle_planning` and takes place in the cool-down, after the [strategic planning](strategic-planning.md) when a strategic planning is held.

The cycle planning follows the [common policy](../kernel/processes/planning-horizons.md#^common-policy) of every planning. Steps 1 and 2 close the ending cycle from its logs and confirm the active deliverables. Step 3 lists the proposals first, and step 11 writes the entry of the log of plannings. Whether this planning reads the events of members remains open in the decision on [plannings across horizons](../adr/plannings-across-horizons.md).

1. **Close.** For each work package of the ending cycle, record its decision entry if none is recorded yet. Record `done` for a completed work package, and a [checkpoint decision](checkpoint-decision.md) for a work package whose budget was consumed or that remains unfinished. A work package carried into the next cycle needs a decision `renew` or `reduce`; without it, its budget keeps counting the time spent in the ending cycle. Let the tool recompute the [estimates](../kernel/foundations/parameters.md#^parameter-kinds). Read each target of an [aim](../kernel/objects/role-and-aim.md) whose period closes with the cycle: a missed target records a deviation, for the strategic planning.
2. **Phases.** Confirm or change the [phase](../kernel/objects/phase.md) of each active deliverable, and record each transition with its reason. Run `horai stages` to create the work packages of the stages that the deliverables have reached, and state the `acceptance_criteria` of each such work package whose stage delivers a result.
3. **Proposals.** List first the tasks whose `proposed_for` is `cycle`. Each proposed task prompts the creation or the choice of a work package that will hold it, or its refusal. Clear the `proposed_for` of each refused proposal. The refused task stays in its store.
4. **Select.** List the open work packages and explorations, with or without a parent, whose dependencies are done or will be within the cycle. The phase of each deliverable decides which of its work packages exist.
5. **Classify.** Assign each selected work package its [predictability](../kernel/objects/appetite.md#^predictability-classes), by threshold where the calibration is on.
6. **Budget.** Give an estimate to each `routine` work package, or three durations whose PERT value is its estimate. Record the estimate raw. A rule applies the current median ratio of its [class of calibration](../kernel/processes/uncertainty-control.md#^calibration) once, when it reads the budget, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states. The class of calibration of a work package is the type of its output and its predictability. Give an appetite to each `exploratory` work package and to each exploration. Under a cardinal worth, state the value and the cost of delay of each work package; under an ordinal worth, give each work package its `rank`.
7. **Feasibility.** Run the [deadline feasibility](deadline-feasibility.md) on all deadlines of the plan, with the budgets of step 6 included, and apply its adjustments. The test runs per bucket of the outer side that holds the final output of each deadline, then over the plan.
8. **Fit.** Fit the budgets to each [bucket](../kernel/objects/bucket.md) of the outer side, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states.
   - Compute the amount of each bucket on types of deliverable on the cycle less its cool-down, from the [calendar record](../specification/calendar-record.md). The capacity of the cool-down serves the work on assets and the overhead.
   - For each bucket of the outer side, sum the budgets of its selected work packages, and compare the sum with the amount of the bucket.
   - When the sum exceeds the amount, remove the work packages of lowest rank within the bucket until the sum fits, never a [non-negotiable](../kernel/foundations/commitments.md#^c-non-negotiable) work package. Split a work package larger than the amount.
   - When the sum falls short of the amount, report the shortfall. Then further work packages of that bucket may be selected. The spare time is not moved to another bucket.
   - On the inner side, check only that the budgets of the work packages that name an asset reach the sum of the floors on maintenance and on capability building. The [week planning](week-planning.md) fits the floors of the inner side.

   The fit of the work packages without a final output and of the overhead against their reserves remains open.
9. **Pull.** For each selected work package, list the artifacts that it needs. Open a [tooling request](tooling-request.md) for each artifact that no existing means produces, and an [external request](external-request.md) for each artifact that a party supplies.
10. **Reserve.** Where reactive work is on, read the computed length of the request windows, and place them between the blocks, as the time of the reserve that serves requests.
11. **Log.** Write the entry of this planning in the [log of plannings](../specification/log-record.md), keyed by the date and the horizon `cycle`. The entry lists the selected work packages and explorations under `committed`, and the refused proposals under `refused`. Each selected work package and exploration names the entry in `committed_by`, such as `committed_by: 2026-11-18/cycle`. Then the tasks of a selected work package enter the [state](../kernel/objects/commitment-state.md#^state-rule) `cycle`.
12. **Archive.** Move to the archive each one-off loose task left uncommitted for `orphan_cycles` cycle plannings, except the tasks spared by the [orphan rule](../kernel/objects/work-hierarchy.md#^orphan-rule).

