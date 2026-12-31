---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Day planning
  - Daily planning
---
# Day planning

> [!QUESTION] Goal: how are the tasks of a day marked, and which tasks proposed for the day are committed into the week, within the duration stated by the declaration of the day?

The day is a default [cycle](../kernel/objects/cycle.md#^default-cycles) of one day. The day planning commits only the tasks that it takes into the week, and the marks of the day are not commitments. The time of the day planning is covered by the reserve of the overhead per week.

The day planning follows the seven steps of the [common policy](../kernel/processes/plannings.md#^common-policy). The day declares four operations. The day planning runs three of them, [take in](operations/take-in.md), [acknowledge](operations/acknowledge.md) and [focus](operations/focus.md), at the steps below. The fourth, [adjust](operations/adjust.md), runs in an [unscheduled planning](../kernel/processes/plannings.md#^unscheduled-planning) of the day, when an event breaks one of its commitments.

1. **Read.** Read the tasks committed for the week. Then read the [digest](../kernel/objects/member.md#^digest) of the events recorded by members since the last day planning, the first step of the operation [acknowledge](operations/acknowledge.md). Reading the digest decides no task.
2. **Review.** Which records the day examines in its review remains open in the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md).
3. **Candidates.** Take as candidates the tasks whose `proposed_for` is `day`, recorded since the week planning by the user or by a member. Which planning lists a task proposed for a date remains open in the decision on [plannings across cycles](../adr/plannings-across-cycles.md).
4. **Proposals first.** List first the tasks proposed for the day, as the [test of urgency](../kernel/processes/plannings.md#^urgency-test) states.
5. **Decide.** [Acknowledge](operations/acknowledge.md) each candidate authored by a member: record its event `acknowledged`, with `as: understood` or `as: needs_clarification`. Then [take in](operations/take-in.md) each understood candidate by the test of urgency, and take one of the [four decisions](../kernel/processes/plannings.md#^four-decisions) on it: commit it into the week, defer it, delegate it or drop it. The committed candidates form the eighth [lateral entry](../kernel/processes/plannings.md#^lateral-entries).
   - After the decisions, [focus](operations/focus.md) the day on a main task and other marks, up to `daily_marks`. The marks order the work of the day, and are not commitments.
6. **Log.** Write the entry of this planning in the [log of plannings](../specification/log-record.md), keyed by the date and the cycle `day`:
   - `committed`, `deferred`, `delegated` and `dropped` list the candidates by their decision;
   - `marked` lists the marked tasks;
   - `main`, optional, names the main task.
7. **Commitments.** Each decided task adds the event of its decision, whose field `in` names the entry, such as `{event: committed, in: 2026-11-18/day}`. The expiry of the commitment of a task committed by a day planning remains open.

## During the day

The steps below follow the day planning, within the day.

1. **During a block.** Mark the start of each task worked, and its stop. Record each interruption, idea or defect in the inbox, and return to the task. Serve only a request whose response mode is `immediate`, and log the interruption.
2. **During a request window.** Run the [request triage](request-triage.md) on the requests received, and do the tasks whose request is not sent yet, since sending it starts the delay of a party or the work of a member. Return the unused part of the request window to the next block.
3. **Close.** Assign each span of a block of the day that no clock entry covers, and each task still running, to a task in a clock entry marked `recalled`, or leave it untracked. The [time spent](../specification/log-record.md) is computed from the clock entries. ^close
