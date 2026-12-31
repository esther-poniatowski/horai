---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Round planning
  - Cycle planning
---
# Round planning

> [!QUESTION] Goal: how are the [work packages](../kernel/objects/work-package.md) of a round created and selected, and how are their budgets assigned and fitted to the buckets?

The round is a default [cycle](../kernel/objects/cycle.md#^round). Its declaration states a period of four to six weeks, whose last week is its cool-down. Its parent is the season. The round planning commits work packages. The declaration of the round states how long the round planning lasts. The round reserves that time in the week that holds the planning. That reserve belongs to the overhead, and the task `round-planning` of the overhead holds the planning. The round planning takes place in its iteration as the round declares, after a season planning held on the same date, by the [placement](../kernel/objects/cycle.md#^placement) of a planning.

The round planning follows the seven steps of the [common policy](../kernel/processes/plannings.md#^common-policy). The round declares four operations. The round planning runs three of them, [assess](operations/assess.md), [allocate](operations/allocate.md) on the outer side and [distribute](operations/distribute.md) the request windows, at the steps below. The fourth, [adjust](operations/adjust.md), runs in an [unscheduled planning](../kernel/processes/plannings.md#^unscheduled-planning) of the round, when an event breaks one of its commitments.

1. **Read.** Read the [endeavors](../kernel/objects/milestone.md#^endeavor) of the season plan, and the logs written since the last round planning. The round planning may read the events of [members](../kernel/objects/member.md) to plan the coming iterations, as the decision on [members and delegation](../adr/members-and-delegation.md) states.
2. **Review.** Review the ending round:
   - **Close.** For each work package of the ending round, record its decision entry if none is recorded yet. Record the event `completed` on a completed work package, and a [checkpoint decision](checkpoint-decision.md) for a work package whose budget was consumed or that remains unfinished. A work package carried into the next round needs a decision `renew` or `reduce`. Without that decision, the work package keeps counting from the budget set by the planning that first committed it, named by the earliest of its events `committed`. Let the tool recompute the [estimates](../kernel/foundations/parameters.md#^parameter-kinds).
   - **Thresholds.** [Assess](operations/assess.md) each threshold of an aim whose own period closes with the round. A missed threshold records a deviation, for the season planning.
   - **Milestones.** For each [milestone](../kernel/objects/milestone.md#^milestone) that an active endeavor reached in the ending round, record the date in its field `reached_on`.
   - **Stalled roadmaps.** List each active endeavor that has reached no milestone over `stall_iterations` iterations of the round, and that waits on no party. For each one, record one of four outcomes, as the [signal of a stalled roadmap](../kernel/objects/milestone.md#^stall-signal) states:
     - reconsider its roadmap, or take a checkpoint;
     - focus, by committing work toward its next milestone;
     - pause it, by its event `paused`;
     - drop it, by its event `dropped` with its reason.
   - **Next milestone.** For each active endeavor whose next milestone has no work package, create the work packages of that milestone only, by [rolling-wave planning](../kernel/objects/milestone.md#^rolling-wave). Each work package names the milestone in its field `milestone`, and states its `output` and its `acceptance_criteria`, or a `question` to answer. A work package of an endeavor record names the endeavor in `serves`. While a party must reach the next milestone, the [wait](../adr/wait-records.md) on that party is open.
3. **Candidates.** Take first the tasks whose `proposed_for` is `round`. Each proposed task prompts the creation or the choice of a work package that will hold it, or another of the four decisions. Then draw the open work packages, with or without a parent, whose dependencies are completed or will be within the round.
4. **Proposals first.** List the proposed tasks before the work packages drawn from the season plan.
5. **Decide.** Take one of the [four decisions](../kernel/processes/plannings.md#^four-decisions) on each candidate, commit, defer, delegate or drop, by the steps below:
   - **Classify.** Assign each selected work package its [predictability](../kernel/objects/appetite.md#^predictability-classes): by default the `predictability` of its milestone, or else that of the type, and by `variance_threshold` where the calibration is on.
   - **Budget.** Give an estimate to each `routine` work package, or three durations whose PERT value is its estimate. Record the estimate raw. A rule applies the current median ratio of its [class of calibration](../kernel/processes/uncertainty-control.md#^calibration) once, when it reads the budget, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states. The class of calibration of a work package is the type of its output and its predictability. Give an appetite to each `exploratory` work package and to each work package that states a question. Under a cardinal worth, state the value and the cost of delay of each work package; under an ordinal worth, give each work package its `rank`.
   - **Feasibility.** [Assess](operations/assess.md) the deadlines: run the [deadline feasibility](deadline-feasibility.md) on the deadlines within the horizon of the round, with the budgets just set and the capacity counted by weeks, and apply its adjustments.
   - **Fit.** [Allocate](operations/allocate.md) on the outer side: fit the budgets to each [bucket](../kernel/objects/bucket.md) of the outer side, and change the cap `active_max` of a bucket where the agent decides to.
   - **Floors.** Read the warning of the [check of the floors](../kernel/processes/capacity-allocation.md#^floor-check), reported for each floor of the inner side that the work available cannot meet. The check only warns, and the week planning still enforces the floors.
   - **Pull.** For each selected work package, list the artifacts that it needs. Open a [tooling request](tooling-request.md) for each artifact that no existing means produces, and an [external request](external-request.md) for each artifact that a party supplies.
   - **Request windows.** [Distribute](operations/distribute.md) the request windows, where reactive work is on.
   - **Other decisions.** Defer, delegate or drop each candidate left uncommitted, by the four decisions.
6. **Log.** Write the entry of this planning in the [log of plannings](../specification/log-record.md), keyed by the date and the cycle `round`. The entry lists the candidates by their decision: the selected work packages under `committed`, and the other candidates under `deferred`, `delegated` or `dropped`.
7. **Commitments.** Each decided record adds the event of its decision, whose field `in` names the entry, such as `{event: committed, in: 2026-11-18/round}`. Then the tasks of a selected work package enter the [state](../kernel/objects/commitment-state.md#^state-rule) `round`.
8. **Archive.** After the log, move to the archive each one-off loose task left uncommitted for `orphan_iterations` iterations of the round, except the tasks spared by the [orphan rule](../kernel/objects/work-hierarchy.md#^orphan-rule). This step is specific to the round, the cycle that commits the work packages.
