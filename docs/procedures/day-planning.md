---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Day planning
  - Daily planning
---
# Day planning

> [!QUESTION] Goal: how are the tasks of a day marked, and which tasks proposed for the day enter the week, within the duration stated by the declaration of the day?

The day planning commits only the tasks admitted into the week. The marks of the operation *focus* are not commitments. The time of the day planning is covered by the reserve of the overhead per week.

The steps below carry out the [common policy](../kernel/processes/plannings.md#^common-policy) of every planning:

- reading: step 1 reads the week and the digest of the events of members;
- review: no step reviews the ending day, and no record declares the records examined by the review of the day;
- candidates: step 2 lists the tasks proposed for the day;
- commitment: step 3 admits or refuses each candidate;
- log: step 7 writes the entry of the log of plannings, and records each commitment against it.

The day planning performs three [operations](../kernel/processes/plannings.md#^operations) of the catalog:

- steps 2 and 3 take in the tasks proposed for the day, by the test of urgency;
- step 3 acknowledges each decided candidate, and step 7 writes the watermark `acknowledged`;
- steps 5 and 6 focus the day on a main task and other marks.

1. **Digest.** Read the tasks committed for the week. Then read the digest of the events recorded by [members](../kernel/objects/member.md) since the last watermark `acknowledged`, as the decision on [members and delegation](../adr/members-and-delegation.md) states.
2. **Proposals.** List first the candidates: the tasks whose `proposed_for` is `day`, recorded since the week planning by the user or by a member. Which planning lists a task proposed for a date remains open in the decision on [plannings across cycles](../adr/plannings-across-cycles.md).
3. **Admit or refuse.** Admit a candidate into the week when it passes the [test of urgency](../kernel/processes/plannings.md#^urgency-test): a test of importance, of date or dependency, and of room. Otherwise refuse the candidate and clear its `proposed_for`. The refused task stays in its store.
   - The admitted candidates form the eighth [lateral entry](../kernel/processes/plannings.md#^lateral-entries).
   - Admitting or refusing a candidate acknowledges it.
   - Leave the other events of members in the digest, to be acknowledged at the latest at the [week planning](week-planning.md).
4. **Calendar.** Read the blocks, the request windows and the appointments of the day.
5. **Main task.** For the longest block, apply the [selection rule](../kernel/processes/task-selection.md#^selection-rule), and mark the first task as the main task.
6. **Other marks.** Mark further tasks, one per remaining block, up to `daily_marks`.
7. **Log.** Write the entry of this planning in the [log of plannings](../specification/log-record.md), keyed by the date and the cycle `day`:
   - `committed` lists the admitted candidates, and `refused` lists the refused ones;
   - `marked` lists the marked tasks;
   - `main`, optional, names the main task;
   - `acknowledged`, optional, holds a watermark: every event recorded before its time is acknowledged.

   Each admitted task adds the entry to its `committed_in`, such as `committed_in: [2026-11-18/day]`. The expiry of the commitment of an admitted task remains open.
8. **During a block.** Mark the start of each task worked, and its stop. Record each interruption, idea or defect in the inbox, and return to the task. Serve only a request whose response mode is `immediate`, and log the interruption.
9. **During a request window.** Run the [request triage](request-triage.md) on the requests received, and do the tasks whose request is not sent yet, since sending it starts the delay of a party or the work of a member. Return the unused part of the request window to the next block.
10. **Close.** Assign each span of a block of the day that no clock entry covers, and each task still running, to a task in a clock entry marked `recalled`, or leave it untracked. The [time spent](../specification/log-record.md) is computed from the clock entries.
