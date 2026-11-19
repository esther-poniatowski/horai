---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Week planning
  - Weekly review
---
# Week planning

> [!QUESTION] Goal: how is a week closed and the next week committed, within the duration stated by the declaration of the week?

The week is a default [cycle](../kernel/objects/cycle.md#^default-cycles) of one week, and its planning commits tasks. The time of the week planning is covered by the reserve of the overhead per week.

The week planning follows the seven steps of the [common policy](../kernel/processes/plannings.md#^common-policy). The week declares six operations. The week planning runs five of them, [assess](operations/assess.md), [take in](operations/take-in.md), [allocate](operations/allocate.md) on the inner side, [distribute](operations/distribute.md) and [acknowledge](operations/acknowledge.md), at the steps below. The sixth, [adjust](operations/adjust.md), runs in an [unscheduled planning](../kernel/processes/plannings.md#^unscheduled-planning) of the week, when an event breaks one of its commitments.

1. **Read.** Read the work packages and the explorations committed for the round, and the logs written since the last week planning. Then read the events of the tasks of [members](../kernel/objects/member.md) that await a decision, the first step of the operation [acknowledge](operations/acknowledge.md). Reading the events acknowledges no task.
2. **Review.** Review the ending week on the records below:
   - **Metrics.** Read the [metrics](../kernel/processes/feedback.md#^core-metrics), and the metric of each option turned on.
   - **Buckets.** For each [bucket](../kernel/objects/bucket.md), compare the hours logged over the ending week with its amount, and check each floor of the inner side. Read the hours of each task class. The surplus or the shortfall of each bucket is carried over to the next week. A bucket bounded `exact` is checked over an iteration of the round.
   - **Targets and deadlines.** [Assess](operations/assess.md) each target of an aim whose own period closes with the week, and the deadlines whose buffer is running ahead.
   - **Deviations.** Record each deviation from a policy as a deviation entry, for the [season planning](season-planning.md). A departure from the amounts of the buckets that a non-negotiable mark explains is not a deviation. Change no policy here.
   - **Report.** Read the [weekly report](../kernel/processes/feedback.md#^weekly-report) of the ending week. The checkpoint decisions below enter the next report.
   - **Checkpoints.** List the work packages and the explorations whose budget is consumed or will be within the week, and run a [checkpoint decision](checkpoint-decision.md) for each.
3. **Candidates.** First [take in](operations/take-in.md) the inbox and the waits due. Then take as candidates the tasks whose `proposed_for` is `week`, and the tasks of the ending week left undone, including those entered laterally. Last, draw the other tasks of the round, by rank and dependencies.
4. **Proposals first.** List first, before the other tasks of the round, the tasks proposed for the week and the tasks of the ending week left undone. The order of these two lists remains open in the decision on [plannings across cycles](../adr/plannings-across-cycles.md).
5. **Commit or refuse.** Commit each candidate for the new week, or refuse it.
   - [Allocate](operations/allocate.md) the committed tasks on the inner side.
   - Each committed task must serve a work package or an exploration of the round, or be a [loose task](../kernel/objects/work-hierarchy.md#^loose-tasks). A recurring task is always in the state `week`, and no planning commits it.
   - Clear the `proposed_for` of each refused proposal. The refused task stays in its store.
   - [Decide](operations/acknowledge.md) each task of a member that awaits a decision: acknowledge it, accepting that it must be carried out whoever its assignee, and record the time in its field `acknowledged`; or refuse it in the log entry. A task of a member left undecided waits for a decision, at the week planning at the latest.
   - [Distribute](operations/distribute.md) the work of the week: confirm the calendar of the week, and place the appointments and their preparations.
6. **Log.** Write the entry of this planning in the [log of plannings](../specification/log-record.md), keyed by the date and the cycle `week`. The entry lists under `committed` the tasks committed at step 5, and under `refused` the refused proposals. The entry starts the new week.
7. **Commitments.** Each committed task adds the entry to its `committed_in`, such as `committed_in: [2026-11-18/week]`.
