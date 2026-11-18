---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Strategic planning
  - Strategic review
---
# Strategic planning

> [!QUESTION] Goal: which deliverables are active, and which policies hold, for the coming cycles, within `ritual_durations.strategic_planning`?

The strategic planning is held in a cool-down, before the [cycle planning](cycle-planning.md), when the task `strategic-planning` of the overhead reopens. Its rule of recurrence fixes the cadence, `P2C` by default: every two cycles.

The strategic planning follows the [common policy](../kernel/processes/planning-horizons.md#^common-policy) of every planning. No planning horizon lies above the strategic one, so the first step of that policy reads only the logs written since the last strategic planning. Step 6 lists the proposals first, and step 8 writes the entry of the log of plannings. Whether this planning reads the events of members remains open in the decision on [plannings across horizons](../adr/plannings-across-horizons.md).

1. **Aims.** Read each target of an [aim](../kernel/objects/role-and-aim.md) whose period closes with this planning. A missed target records a deviation. Step 3 answers that deviation, as the decision on [aims and targets](../adr/aims-and-targets.md) states.
2. **Close.** Mark as done each deliverable that was delivered, with the date `completed`. Stop each deliverable whose phase has not advanced over `stall_cycles` cycles without a recorded reason, or whose deadlines no [adjustment](../kernel/objects/deadline.md#^adjustment-order) can meet.
3. **Policies.** Read the deviation entries logged since the last strategic planning. Count the urgent tasks admitted by the day plannings, listed under `committed` in their entries of the [log of plannings](../specification/log-record.md).
   - For each deviation from a policy, either protect the policy, or change it in the settings with its reason. A policy is never changed to match the logs, as the [two kinds of revision](../kernel/processes/feedback.md#^two-revisions) state.
   - For each missed target, either protect the aim, or revise the target in a recorded decision.
4. **Situation.** When the situation of the agent has changed, such as a teaching semester or a new recurring appointment, rewrite the typical week and the agent settings together, and run `horai check`. The agent settings, in `settings/agent-settings.yml`, hold the roles, the aims and the buckets. The check rejects an aim whose deliverable type falls in no bucket of the outer side with a positive amount.
5. **Ideas.** Read the [ideas file](../kernel/objects/work-hierarchy.md#^ideas-file), and mark the ideas ready to become deliverables. No idea is archived.
6. **Proposals.** List first the tasks whose `proposed_for` is `strategic`. Clear the `proposed_for` of each refused proposal. The refused task stays in its store. The effect of committing a task proposed for the strategic planning remains open.
7. **Admission.** Admit deliverables, from those awaiting admission and the ready ideas, as the rule of [admission](../kernel/processes/planning-horizons.md#^admission) states. A deliverable is admitted when three conditions hold:
   - a place is free under `active_deliverables_max`, where a deliverable derived from another shares the place of its source;
   - the deliverable meets the `admission` criteria of its aim, when the aim states them:
     - a criterion of readiness, in `ready_when`, names a recorded fact that must hold, such as an accepted abstract for a talk;
     - the criterion of fit, `active_during`, names the period within which the deliverable may be active;
   - the [deadline feasibility](deadline-feasibility.md) passes with every deadline.

   When the candidates outnumber the free places, admit them in a fixed order. First come the candidates of a bucket of the outer side that holds no active work. Next come the candidates with the earliest deadline. Last comes the choice of the agent, recorded in the log entry of step 8. Give each admitted deliverable its phase and its deadlines. The form of a criterion of readiness remains open in the decision on aims and targets.
8. **Log.** Write the entry of this planning in the log of plannings, keyed by the date and the horizon `strategic`. The entry lists the admitted deliverables under `committed`, and the refused proposals under `refused`. The entry also records the choice of the agent made at step 7; no record names the field that holds that choice. Each committed record names the entry in `committed_by`. The `status` of an admitted deliverable records its admission. The admission holds until the deliverable is stopped or done.
9. **Record.** Complete the task `strategic-planning`. The task reopens when its rule of recurrence counts enough cycles.

> [!NOTE]
> When the option of imposed deadlines is off, step 7 tests no deadline, and step 2 stops a deliverable on its phase alone.
