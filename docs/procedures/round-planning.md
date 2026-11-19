---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Round planning
  - Cycle planning
---
# Round planning

> [!QUESTION] Goal: how are the [work packages](../kernel/objects/work-package.md) and the explorations of a round selected, and how are their budgets assigned and fitted to the buckets?

The round is a default [cycle](../kernel/objects/cycle.md#^round). Its declaration states a period of four to six weeks, whose last week is its cool-down. Its parent is the season. The round planning commits work packages and explorations. The declaration of the round states how long the round planning lasts. The round reserves that time in the week that holds the planning. That reserve belongs to the overhead, and the task `round-planning` of the overhead holds the planning. The round planning sits in its iteration as the round declares, after a season planning held on the same date, by the [placement](../kernel/objects/cycle.md#^placement) of a planning.

The round planning follows the seven steps of the [common policy](../kernel/processes/plannings.md#^common-policy). The round declares four operations. The round planning runs three of them, [assess](operations/assess.md), [allocate](operations/allocate.md) on the outer side and [distribute](operations/distribute.md) the request windows, at the steps below. The fourth, [adjust](operations/adjust.md), runs in an [unscheduled planning](../kernel/processes/plannings.md#^unscheduled-planning) of the round, when an event breaks one of its commitments.

1. **Read.** Read the deliverables of the season plan, and the logs written since the last round planning. The round planning may read the events of [members](../kernel/objects/member.md) to plan the coming iterations, as the decision on [members and delegation](../adr/members-and-delegation.md) states.
2. **Review.** Review the ending round:
   - **Close.** For each work package of the ending round, record its decision entry if none is recorded yet. Record `done` for a completed work package, and a [checkpoint decision](checkpoint-decision.md) for a work package whose budget was consumed or that remains unfinished. A work package carried into the next round needs a decision `renew` or `reduce`. Without that decision, the work package keeps counting from the budget set by the planning that first committed it, the earliest entry of its `committed_in`. Let the tool recompute the [estimates](../kernel/foundations/parameters.md#^parameter-kinds).
   - **Targets.** [Assess](operations/assess.md) each target of an aim whose own period closes with the round. A missed target records a deviation, for the season planning.
   - **Phases.** Confirm or change the [phase](../kernel/objects/phase.md) of each active deliverable, and record each transition with its reason. Run `horai stages` to create the work packages of the stages that the deliverables have reached, and state the `acceptance_criteria` of each such work package whose stage delivers a result.
3. **Candidates.** Take first the tasks whose `proposed_for` is `round`. Each proposed task prompts the creation or the choice of a work package that will hold it, or its refusal. Then draw the open work packages and explorations, with or without a parent, whose dependencies are done or will be within the round. The phase of each deliverable decides which of its work packages exist.
4. **Proposals first.** List the proposed tasks before the work packages and the explorations drawn from the season plan.
5. **Commit or refuse.** Commit or refuse each candidate, by the steps below:
   - **Classify.** Assign each selected work package its [predictability](../kernel/objects/appetite.md#^predictability-classes), by threshold where the calibration is on.
   - **Budget.** Give an estimate to each `routine` work package, or three durations whose PERT value is its estimate. Record the estimate raw. A rule applies the current median ratio of its [class of calibration](../kernel/processes/uncertainty-control.md#^calibration) once, when it reads the budget, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states. The class of calibration of a work package is the type of its output and its predictability. Give an appetite to each `exploratory` work package and to each exploration. Under a cardinal worth, state the value and the cost of delay of each work package; under an ordinal worth, give each work package its `rank`.
   - **Feasibility.** [Assess](operations/assess.md) the deadlines: run the [deadline feasibility](deadline-feasibility.md) on all deadlines of the plan, with the budgets just set, and apply its adjustments.
   - **Fit.** [Allocate](operations/allocate.md) on the outer side: fit the budgets to each [bucket](../kernel/objects/bucket.md) of the outer side.
   - **Pull.** For each selected work package, list the artifacts that it needs. Open a [tooling request](tooling-request.md) for each artifact that no existing means produces, and an [external request](external-request.md) for each artifact that a party supplies.
   - **Request windows.** [Distribute](operations/distribute.md) the request windows, where reactive work is on.
   - **Refusals.** Clear the `proposed_for` of each refused proposal. The refused task stays in its store.
6. **Log.** Write the entry of this planning in the [log of plannings](../specification/log-record.md), keyed by the date and the cycle `round`. The entry lists the selected work packages and explorations under `committed`, and the refused proposals under `refused`.
7. **Commitments.** Each selected work package and exploration adds the entry to its `committed_in`, such as `committed_in: [2026-11-18/round]`. Then the tasks of a selected work package enter the [state](../kernel/objects/commitment-state.md#^state-rule) `round`.
8. **Archive.** After the log, move to the archive each one-off loose task left uncommitted for `orphan_iterations` iterations of the round, except the tasks spared by the [orphan rule](../kernel/objects/work-hierarchy.md#^orphan-rule). This step is specific to the round, the cycle that commits the work packages.
