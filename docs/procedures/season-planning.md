---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Season planning
  - Strategic planning
  - Strategic review
---
# Season planning

> [!QUESTION] Goal: which deliverables are active, and which policies hold, for the coming rounds, within the duration stated by the declaration of the season?

The season is the default [cycle](../kernel/objects/cycle.md#^default-cycles) whose period is two rounds, and no default cycle lies above it. The season planning commits deliverables. The season reserves the duration of its planning in the week that holds the planning, and that reserve belongs to the overhead.

The season planning is held when the task `season-planning` of the overhead reopens. By default, that task recurs every two iterations of the round. The decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) leaves open the notation of a rule of recurrence that counts the iterations of a named cycle. Whether the cadence of the planning is the period of the season or that rule of recurrence remains open, as the [cycle](../kernel/objects/cycle.md) states. The season planning sits in its iteration as the season declares, before a [round planning](round-planning.md) held on the same date, by the [placement](../kernel/objects/cycle.md#^placement) of a planning.

The season planning follows the seven steps of the [common policy](../kernel/processes/plannings.md#^common-policy). The season declares three operations. The season planning runs two of them, [assess](operations/assess.md) and [admit](operations/admit.md), at the steps below. The third, [adjust](operations/adjust.md), runs in an [unscheduled planning](../kernel/processes/plannings.md#^unscheduled-planning) of the season, when an event breaks one of its commitments.

1. **Read.** No plan lies above the season, so the planning reads only the logs written since the last season planning. The season planning may read the events of [members](../kernel/objects/member.md) to plan the coming iterations, as the decision on [members and delegation](../adr/members-and-delegation.md) states.
2. **Review.** Review the ending season:
   - **Targets and deadlines.** [Assess](operations/assess.md) each target of an aim whose own period closes with this planning, and the deadlines of the admitted deliverables. A missed target records a deviation, answered under the policies below.
   - **Close.** Mark as done each deliverable that was delivered, with the date `completed`. Stop each deliverable whose phase has not advanced over `stall_iterations` iterations of the round without a recorded reason.
   - **Policies.** Read the deviation entries logged since the last season planning. Count the urgent tasks admitted by the day plannings, listed under `committed` in their entries of the [log of plannings](../specification/log-record.md). For each deviation from a policy, either protect the policy, or change it in the settings with its reason. A policy is never changed to match the logs, as the [two kinds of revision](../kernel/processes/feedback.md#^two-revisions) state. For each missed target, either protect the aim, or revise the target in a recorded decision, as the decision on [aims and targets](../adr/aims-and-targets.md) states.
   - **Situation.** When the situation of the agent has changed, such as a teaching semester or a new recurring appointment, rewrite the typical week and the agent settings together, and run `horai check`. The agent settings, in `settings/agent-settings.yml`, hold the roles, the aims and the buckets. The check rejects an aim whose deliverable type falls in no bucket of the outer side with a positive amount.
   - **Ideas.** Read the [ideas file](../kernel/objects/work-hierarchy.md#^ideas-file), and mark the ideas ready to become deliverables. No idea is archived.
3. **Candidates.** Take first the tasks whose `proposed_for` is `season`, then the deliverables awaiting admission and the ideas marked ready. The effect of committing a task proposed for the season planning remains open. The candidates of the longest cycle remain open in the decision on cycles, horizons and operations, since that cycle has no plan above it to draw from.
4. **Proposals first.** List the proposed tasks before the deliverables.
5. **Commit or refuse.** [Admit](operations/admit.md) the deliverables, from those awaiting admission and the ready ideas, by the rule of [admission](../kernel/processes/plannings.md#^admission). When the candidates outnumber the free places, they are admitted in the fixed order of the operation *admit*, whose last criterion is the choice of the agent. Each admitted deliverable receives its phase and its deadlines. Clear the `proposed_for` of each refused proposal. The refused task stays in its store.
6. **Log.** Write the entry of this planning in the log of plannings, keyed by the date and the cycle `season`. The entry lists the admitted deliverables under `committed`, and the refused proposals under `refused`. The entry also records the choice of the agent made at step 5; no record names the field that holds that choice.
7. **Commitments.** Each committed record adds the entry to its `committed_in`, such as `committed_in: [2026-11-18/season]`. The `status` of an admitted deliverable records its admission. The admission holds until the deliverable is stopped or done.
8. **Record.** After the log, complete the task `season-planning`. The task reopens when its rule of recurrence counts enough iterations of the round.

> [!NOTE]
> When the option of imposed deadlines is off, the season planning tests no deadline, and stops a deliverable on its phase alone.
