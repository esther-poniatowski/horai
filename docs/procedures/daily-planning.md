---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Daily planning
---
# Daily planning

> [!QUESTION] Goal: how are the tasks of a day marked from the committed week, and which urgent tasks enter the week, within `ritual_durations.daily_planning`?

1. **Digest.** Read the digest of the events that [members](../kernel/objects/member.md) recorded since the last watermark `acknowledged`, as the decision on [members and delegation](../adr/members-and-delegation.md) states.
   - The digest lists the urgent candidates first. A candidate is a task recorded since the weekly commitment, by the user or by a member. Each candidate meets one of three conditions: it is important, it holds a date within the week, or a task of a member depends on it.
   - Admit a candidate into the week when the week holds room for it, and otherwise refuse it, as the [test of urgency](../kernel/processes/planning-horizons.md#^urgency-test) states. The admitted candidates form the eighth [lateral entry](../kernel/processes/planning-horizons.md#^lateral-entries). Admitting or refusing a candidate acknowledges it. List the admitted tasks in the entry of the day in the [log of days](../specification/log-record.md).
   - Leave the other events of members in the digest, to be acknowledged at the latest at the [weekly review](weekly-review.md).
2. **Calendar.** Read the blocks, the request windows and the appointments of the day.
3. **Main task.** For the longest block, apply the [selection rule](../kernel/processes/task-selection.md#^selection-rule) and mark the first task as the main task, in the entry of the day.
4. **Other marks.** Mark further tasks in the same entry, one per remaining block, up to `daily_marks`.
5. **During a block.** Mark the start of each task worked, and its stop. Record each interruption, idea or defect in the inbox, and return to the task. Serve only a request whose response mode is `immediate`, and log the interruption.
6. **During a request window.** Run the [request triage](request-triage.md) on the requests received, and do the tasks whose request is not sent yet, since sending it starts the delay of a party or the work of a member. Return the unused part of the request window to the next block.
7. **Close.** Assign each span of a block of the day that no clock entry covers, and each task still running, to a task in a clock entry marked `recalled`, or leave it untracked. The [time spent](../specification/log-record.md) is computed from the clock entries.
