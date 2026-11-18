---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Weekly review
---
# Weekly review

> [!QUESTION] Goal: how is a week closed and the next one committed, within `ritual_durations.weekly_review`?

1. **Inbox.** Empty the inbox: each entry becomes a task, becomes an entry of the ideas file, or is discarded, as the decision on the [ratified ontology](../adr/ratified-ontology.md) states. A new task names its parent: a work package, the overhead for a loose task of an activity of the overhead, or no parent for any other loose task. Process here each request with the response mode `scheduled`.
2. **Events of members.** Read the events of [members](../kernel/objects/member.md) still unacknowledged, and acknowledge each task whose events were read, as the decision on [members and delegation](../adr/members-and-delegation.md) states.
3. **Metrics.** Read the [metrics](../kernel/processes/feedback.md#^core-metrics), and the metric of each option turned on.
4. **Buckets.** For each [bucket](../kernel/objects/bucket.md), compare the hours logged over the ending week with its amount, and check each floor of the inner side. Read the hours of each task class. The surplus or the shortfall of each bucket is carried over to the next week. A bucket bounded `exact` is checked over the cycle. Read each target of an aim whose period closes with the week.
5. **Deviations.** Record each deviation from a policy as a deviation entry, for the strategic review. A departure from the amounts of the buckets that a non-negotiable mark explains is not a deviation. Change no policy here.
6. **Report.** Read the [weekly report](../kernel/processes/feedback.md#^weekly-report) of the ending week. The checkpoint decisions of step 8 enter the next report.
7. **Waits.** Schedule the follow-ups that fall within the week, and apply the fallback of each wait whose latest date has passed.
8. **Checkpoints.** List the work packages and the explorations whose budget is consumed or will be within the week, and run a [checkpoint decision](checkpoint-decision.md) for each.
9. **Buffers.** For each deadline whose buffer is running ahead, note it: the selection rule will raise it.
10. **Commit.** List the tasks of the ending week left undone, including those entered laterally, and decide for each one whether it is committed again. Then log this review in the [review log](../specification/log-record.md), which starts the new week. Mark with its date each task committed for the week, within the amount of each bucket. Each committed task must serve a work package or an exploration of the cycle, or be a [loose task](../kernel/objects/work-hierarchy.md#^loose-tasks); a recurring task needs no mark. A task written by a member for the user is committed only after the user acknowledges it.
11. **Calendar.** Confirm the blocks, the request windows and the appointments of the week.
    - Enter in the [calendar of dates](../specification/calendar-record.md) each departure from the typical week not recorded yet. A departure is an appointment of one date, a recurring appointment cancelled or moved, an absence, the blocks of a date replaced, or one block added or removed.
    - Place on a date each appointment that the typical week lists as unplaced, as often as its `times` per period require, by an appointment whose field `places` names it.
    - For each appointment of the week that calls for a preparation, fill the duration of its preparation from the allocation by default. Adjust the duration if need be. When the appointment expects a deliverable, its preparation is a work package that names that deliverable, budgeted like any work package. Otherwise, record a loose task that names the appointment in `prepares` and takes the duration as its budget. Mark the task with the date of this review.
    - Add before the appointment, in `added_blocks`, a block as long as the duration of the preparation, since only a block offers the task to the selection. The decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) leaves open the bucket of that block, with the bucket of an appointment.
    - Keep the fixed blocks at their positions. Check that the planned blocks of the week leave room for the amounts of the buckets bounded `at_least` or `exact`, jointly for the buckets of each side. The check reports a shortfall, unless a recorded adjustment suspends the bucket.

> [!NOTE]
> Step 9 is skipped when the option of imposed deadlines is off. Without the option of external parties, step 7 schedules the follow-ups only, since the core records no latest date.
