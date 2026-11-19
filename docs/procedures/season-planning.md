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

The season is the default [cycle](../kernel/objects/cycle.md#^default-cycles) of two rounds, and no default cycle lies above it. The season planning commits deliverables. The season reserves the duration of its planning in the week that holds the planning, and that reserve belongs to the overhead.

The season planning is held when the task `season-planning` of the overhead reopens. By default, that task recurs every two periods of the round. The decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) leaves open the notation of a rule of recurrence that counts the periods of a named cycle. Whether the cadence of the planning is the period of the season or that rule of recurrence remains open, as the [cycle](../kernel/objects/cycle.md) states. The season planning sits in its period as the season declares, before a [round planning](round-planning.md) held on the same date, by the [placement](../kernel/objects/cycle.md#^placement) of a planning.

The steps below carry out the [common policy](../kernel/processes/plannings.md#^common-policy) of every planning:

- reading: no plan lies above the season, so the planning reads only the logs written since the last season planning;
- review: steps 1 and 3 read the targets of the aims and the deviation entries of the ending season, and step 2 closes its deliverables;
- candidates: step 6 lists the proposals first, and step 7 takes in the deliverables awaiting admission and the ideas marked ready;
- commitment: step 7 commits or refuses each candidate;
- log: step 8 writes the entry of the log of plannings, and records each commitment against it.

The season planning performs two [operations](../kernel/processes/plannings.md#^operations) of the catalog:

- step 1 assesses the targets of the aims, and steps 2 and 7 assess the deadlines;
- step 7 admits the deliverables.

The season planning may read the events of [members](../kernel/objects/member.md) to plan the coming periods, as the decision on [members and delegation](../adr/members-and-delegation.md) states.

1. **Aims.** Read each target of an [aim](../kernel/objects/role-and-aim.md) whose period closes with this planning. A missed target records a deviation. Step 3 answers that deviation, as the decision on [aims and targets](../adr/aims-and-targets.md) states.
2. **Close.** Mark as done each deliverable that was delivered, with the date `completed`. Stop each deliverable whose phase has not advanced over `stall_periods` periods of the round without a recorded reason, or whose deadlines no [adjustment](../kernel/objects/deadline.md#^adjustment-order) can meet.
3. **Policies.** Read the deviation entries logged since the last season planning. Count the urgent tasks admitted by the day plannings, listed under `committed` in their entries of the [log of plannings](../specification/log-record.md).
   - For each deviation from a policy, either protect the policy, or change it in the settings with its reason. A policy is never changed to match the logs, as the [two kinds of revision](../kernel/processes/feedback.md#^two-revisions) state.
   - For each missed target, either protect the aim, or revise the target in a recorded decision.
4. **Situation.** When the situation of the agent has changed, such as a teaching semester or a new recurring appointment, rewrite the typical week and the agent settings together, and run `horai check`. The agent settings, in `settings/agent-settings.yml`, hold the roles, the aims and the buckets. The check rejects an aim whose deliverable type falls in no bucket of the outer side with a positive amount.
5. **Ideas.** Read the [ideas file](../kernel/objects/work-hierarchy.md#^ideas-file), and mark the ideas ready to become deliverables. No idea is archived.
6. **Proposals.** List first the tasks whose `proposed_for` is `season`. Clear the `proposed_for` of each refused proposal. The refused task stays in its store. The effect of committing a task proposed for the season planning remains open.
7. **Admission.** Admit deliverables, from those awaiting admission and the ready ideas, as the rule of [admission](../kernel/processes/plannings.md#^admission) states. A deliverable is admitted when three conditions hold:
   - a place is free under `active_deliverables_max`, where a deliverable derived from another shares the place of its source;
   - the deliverable meets the `admission` criteria of its aim, when the aim states them:
     - a criterion of readiness, in `ready_when`, names a recorded fact that must hold, such as an accepted abstract for a talk;
     - the criterion of fit, `active_during`, names the period within which the deliverable may be active;
   - the [deadline feasibility](deadline-feasibility.md) passes with every deadline.

   When the candidates outnumber the free places, admit them in a fixed order. First come the candidates of a bucket of the outer side that holds no active work. Next come the candidates with the earliest deadline. Last comes the choice of the agent, recorded in the log entry of step 8. Give each admitted deliverable its phase and its deadlines. The form of a criterion of readiness remains open in the decision on aims and targets.
8. **Log.** Write the entry of this planning in the log of plannings, keyed by the date and the cycle `season`. The entry lists the admitted deliverables under `committed`, and the refused proposals under `refused`. The entry also records the choice of the agent made at step 7; no record names the field that holds that choice. Each committed record adds the entry to its `committed_in`, such as `committed_in: [2026-11-18/season]`. The `status` of an admitted deliverable records its admission. The admission holds until the deliverable is stopped or done.
9. **Record.** Complete the task `season-planning`. The task reopens when its rule of recurrence counts enough rounds.

> [!NOTE]
> When the option of imposed deadlines is off, step 7 tests no deadline, and step 2 stops a deliverable on its phase alone.
