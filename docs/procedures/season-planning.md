---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Season planning
  - Strategic planning
  - Strategic review
  - Commitment of endeavors
---
# Season planning

> [!QUESTION] Goal: which endeavors are active, and which policies hold, for the coming rounds, within the duration stated by the declaration of the season?

The season is the default [cycle](../kernel/objects/cycle.md#^default-cycles) whose period is two rounds, and no default cycle lies above it. The season planning commits [endeavors](../kernel/objects/milestone.md#^endeavor), one-shot deliverables and endeavor records. The standing outputs take no place under a cap. The season reserves the duration of its planning in the week that holds the planning, and that reserve belongs to the overhead.

The season planning is held when the task `season-planning` of the overhead reopens. By default, that task recurs every two iterations of the round. The decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) leaves open the notation of a rule of recurrence that counts the iterations of a named cycle. Whether the cadence of the planning is the period of the season or that rule of recurrence remains open, as the [cycle](../kernel/objects/cycle.md) states. The season planning takes place in its iteration as the season declares, before a [round planning](round-planning.md) held on the same date, by the [placement](../kernel/objects/cycle.md#^placement) of a planning.

The season planning follows the seven steps of the [common policy](../kernel/processes/plannings.md#^common-policy). The season declares two operations. The season planning runs the first, [assess](operations/assess.md), at the step of review. The second, [adjust](operations/adjust.md), runs in an [unscheduled planning](../kernel/processes/plannings.md#^unscheduled-planning) of the season, when an event breaks one of its commitments. The season commits endeavors, so its step of commitment applies the rules of the [commitment of endeavors](../kernel/processes/plannings.md#^endeavor-commitment), formerly the operation *admit*.

1. **Read.** No plan lies above the season, so the planning reads only the logs written since the last season planning. The season planning may read the events of [members](../kernel/objects/member.md) to plan the coming iterations, as the decision on [members and delegation](../adr/members-and-delegation.md) states.
2. **Review.** Review the ending season:
   - **Thresholds and deadlines.** [Assess](operations/assess.md) each threshold of an aim whose own period closes with this planning. Run the [deadline feasibility](deadline-feasibility.md) on the deadlines within the horizon of the season, with the capacity counted by rounds. A missed threshold records a deviation, answered under the policies below.
   - **Close.** Record the event `completed`, with its date `on`, on each endeavor whose acceptance criteria hold. The signal of a stalled roadmap belongs to the [round planning](round-planning.md).
   - **Standing outputs.** Record on each [standing output](../kernel/objects/output.md#^standing) that changes its state the [event](../kernel/objects/milestone.md#^standing-output-events) of that change, `paused`, `resumed`, `released` or `retired`, with its date `on`. Move the record of a released asset to `plan/deliverables/`, by the [release of an asset](../kernel/objects/output.md#^release).
   - **Policies.** Read the deviation entries logged since the last season planning. Count the urgent tasks committed by the day plannings, listed under `committed` in their entries of the [log of plannings](../specification/log-record.md). For each deviation from a policy, either protect the policy, or change it in the settings with its reason. A policy is never changed to match the logs, as the [two kinds of revision](../kernel/processes/feedback.md#^two-revisions) state. For each missed threshold, either protect the aim, or revise the threshold in a recorded decision. The decision on [aims and targets](../adr/aims-and-targets.md) states that rule under the former name of the threshold, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) records.
   - **Situation.** When the situation of the agent has changed, such as a teaching semester or a new recurring appointment, rewrite the typical week and the agent settings together, and run `horai check`. The agent settings, in `settings/agent-settings.yml`, hold the roles, the aims, the buckets, the scale of worth, the hours of high energy, the overrides of the parameters and the enabled mechanisms. The check rejects an aim whose deliverables or assets fall in no bucket of the outer side with a positive amount.
   - **Ideas.** Read the [ideas file](../kernel/objects/work-hierarchy.md#^ideas-file), and mark the ideas ready to become deliverables. No idea is archived.
3. **Candidates.** Take first the tasks whose `proposed_for` is `season`, then the endeavors that await their commitment or are [paused](../kernel/objects/milestone.md#^computed-status), and the ideas marked ready to become deliverables. The effect of committing a task proposed for the season planning remains open. The candidates of the longest cycle remain open in the decision on cycles, horizons and operations, since that cycle has no plan above it to draw from.
4. **Proposals first.** List the proposed tasks before the endeavors.
5. **Decide.** Take one of the [four decisions](../kernel/processes/plannings.md#^four-decisions) on each candidate: commit, defer, delegate or drop. Commit the endeavors by the steps below:
   1. **Places.** For each bucket of the outer side that states a [cap](../kernel/objects/bucket.md#^cap) `active_max`, count the places free under that cap. The agent may first change the cap. The place of a deliverable derived from another, such as the talk of an article, is stated on the [cap](../kernel/objects/bucket.md#^cap). A paused endeavor holds no place, and neither does a standing output. No endeavor on a [paused standing output](../kernel/objects/milestone.md#^standing-output-events) is committed.
   2. **Criteria.** Check each candidate against the [commitment criteria](../kernel/objects/role-and-aim.md#^commitment-criteria) of the aim named by its output, `ready_when` and `active_during`, when that aim states them. The form of a criterion of readiness remains open in the decision on [aims and targets](../adr/aims-and-targets.md).
   3. **Feasibility.** Run the [deadline feasibility](deadline-feasibility.md) with every deadline of each candidate. A candidate for which the test fails is not committed. When the option of imposed deadlines is off, no deadline is tested.
   4. **Order.** When the candidates of a bucket that pass outnumber its free places, commit first the candidate with the earliest deadline, by the [order of commitment](../kernel/processes/plannings.md#^order-of-commitment). Among the others, the agent chooses, and records the choice under `selections` in the log entry of the planning.
   5. **Roadmap.** Give each committed endeavor its [roadmap](../kernel/objects/milestone.md#^roadmap) and the deadlines of its milestones. The [type of the endeavor](../kernel/objects/milestone.md#^endeavor-type) gives the template of its roadmap: the type of a one-shot deliverable, or the type of endeavor named in the field `type` of an endeavor record. An endeavor record without a type states its own milestones. A paused endeavor keeps its roadmap.

   Defer, delegate or drop each other candidate, by the four decisions. A task authored by a member is decided only once its [acknowledgement](../kernel/objects/member.md#^acknowledgement) states that the user has understood it. Last, decide whether to [drop](../kernel/processes/plannings.md#^drop) each active endeavor whose deadlines no adjustment can meet, and state the reason of each drop.
6. **Log.** Write the entry of this planning in the log of plannings, keyed by the date and the cycle `season`. The entry lists the candidates by their decision, under `committed`, `deferred`, `delegated` or `dropped`, and the choices of the agent made at step 5 under `selections`.
7. **Commitments.** Each decided record adds the event of its decision, whose field `in` names the entry, such as `{event: committed, in: 2026-11-18/season}`. The commitment of an endeavor holds until the endeavor is paused, dropped or completed.
8. **Record.** After the log, complete the task `season-planning`. The task reopens when its rule of recurrence counts enough iterations of the round.

> [!NOTE]
> When the option of imposed deadlines is off, the season planning skips the test of the deadlines.
