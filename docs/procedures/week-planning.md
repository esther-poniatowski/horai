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

The week planning commits tasks. The time of the week planning is covered by the reserve of the overhead per week.

The steps below carry out the [common policy](../kernel/processes/plannings.md#^common-policy) of every planning:

- reading and review: steps 3 to 9 review the ending week, from the logs written since the last week planning;
- candidates: step 10 lists first the proposals and the tasks of the ending week left undone, then takes in the other tasks of the round;
- commitment: step 10 commits or refuses each candidate, and step 11 commits the loose tasks of preparation;
- log: step 12 writes the entry of the log of plannings, and records each commitment against it.

The week planning performs five [operations](../kernel/processes/plannings.md#^operations) of the catalog:

- step 1 takes in the unexpected tasks of the inbox;
- step 2 acknowledges the events of members;
- step 4 assesses the targets of the aims, and step 9 assesses the deadlines;
- step 10 allocates the committed tasks on the inner side;
- step 11 distributes the work of the week in time.

1. **Inbox.** Empty the inbox: each entry becomes a task, becomes an entry of the ideas file, or is discarded, as the decision on the [ratified ontology](../adr/ratified-ontology.md) states. A new task names its parent: a work package, the overhead for a loose task of an activity of the overhead, or no parent for any other loose task. Process here each request with the response mode `scheduled`.
2. **Events of members.** Read the events of [members](../kernel/objects/member.md) still unacknowledged, and acknowledge each task whose events were read, as the decision on [members and delegation](../adr/members-and-delegation.md) states.
3. **Metrics.** Read the [metrics](../kernel/processes/feedback.md#^core-metrics), and the metric of each option turned on.
4. **Buckets.** For each [bucket](../kernel/objects/bucket.md), compare the hours logged over the ending week with its amount, and check each floor of the inner side. Read the hours of each task class. The surplus or the shortfall of each bucket is carried over to the next week. A bucket bounded `exact` is checked over the round. Read each target of an [aim](../kernel/objects/role-and-aim.md) whose period closes with the week: a missed target records a deviation at step 5.
5. **Deviations.** Record each deviation from a policy as a deviation entry, for the [season planning](season-planning.md). A departure from the amounts of the buckets that a non-negotiable mark explains is not a deviation. Change no policy here.
6. **Report.** Read the [weekly report](../kernel/processes/feedback.md#^weekly-report) of the ending week. The checkpoint decisions of step 8 enter the next report.
7. **Waits.** For each [wait](../adr/wait-records.md) whose `follow_up` date falls within the week, schedule the follow-up. Apply the `fallback` of each request whose latest date has passed. Which planning lists a wait whose `follow_up` date has passed remains open in the decision on wait records.
8. **Checkpoints.** List the work packages and the explorations whose budget is consumed or will be within the week, and run a [checkpoint decision](checkpoint-decision.md) for each.
9. **Buffers.** For each deadline whose buffer is running ahead, note it: the selection rule will raise it.
10. **Commit.** List first, before the other tasks of the round, the tasks whose `proposed_for` is `week` and the tasks of the ending week left undone, including those entered laterally. The order of these two lists remains open in the decision on [plannings across cycles](../adr/plannings-across-cycles.md). Commit each task for the new week, or refuse it.
    - Commit tasks within the amount of each bucket of the outer side. Commit tasks to meet the floors of the inner side, and report each floor left short, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states.
    - Each committed task must serve a work package or an exploration of the round, or be a [loose task](../kernel/objects/work-hierarchy.md#^loose-tasks). A recurring task is always in the state `week`, and no planning commits it.
    - A task written by a member for the user is committed only after the user acknowledges it. The decision on a proposal that a member recorded acknowledges that proposal.
    - Clear the `proposed_for` of each refused proposal. The refused task stays in its store.
11. **Calendar.** Confirm the blocks, the request windows and the appointments of the week.
    - Enter in the [calendar of dates](../specification/calendar-record.md) each departure from the typical week not recorded yet. A departure is an appointment of one date, a recurring appointment cancelled or moved, an absence, the blocks of a date replaced, or one block added or removed.
    - Place on a date each appointment that the typical week lists as unplaced, as often as its `times` per period require, by an appointment whose field `places` names it.
    - For each appointment of the week that calls for a preparation, fill its `preparation`, a duration, from the allocation by default. Adjust the duration if need be. The default duration remains open in the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md).
    - Charge the preparation to its parent, as that decision states. When the appointment states the `deliverable_type` expected for it, the preparation is charged to a work package that names the deliverable expected, such as the slides of a talk. Otherwise, record a loose task without a parent, such as the reading before a meeting. The loose task names the appointment in `prepares` and takes the duration as its budget. Commit the loose task at this planning.
    - Reserve the budget of the preparation in the weeks in which its tasks are committed, before the shares are divided. The hours spent on the preparation count against that reserve, and not against the shares.
    - Add before the appointment, in `added_blocks`, a block as long as the duration of the preparation, since only a block offers the task to the selection. The decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) leaves open the bucket of that block, with the bucket of an appointment.
    - Keep the fixed blocks at their positions. Check that the planned blocks of the week leave room for the amounts of the buckets bounded `at_least` or `exact`, jointly for the buckets of each side. The check reports a shortfall, unless a recorded adjustment suspends the bucket.
12. **Log.** Write the entry of this planning in the [log of plannings](../specification/log-record.md), keyed by the date and the cycle `week`. The entry lists under `committed` the tasks committed at steps 10 and 11, and under `refused` the refused proposals. The entry starts the new week. Each committed task adds the entry to its `committed_in`, such as `committed_in: [2026-11-18/week]`.

> [!NOTE]
> Step 9 is skipped when the option of imposed deadlines is off. Without the option of external parties, step 7 schedules the follow-ups only, since the core records no latest date.
