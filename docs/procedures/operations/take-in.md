---
tags:
  - procedure
index: "[Operations](docs/procedures/operations/_index.md)"
aliases:
  - Take in
  - Operation take in
---
# Take in

> [!QUESTION] Goal: how are the unexpected tasks decided, at each planning whose cycle declares the operation?

The operation **take in** decides the unexpected tasks, from the inbox, the [lateral entries](../../kernel/processes/plannings.md#^lateral-entries) and the [test of urgency](../../kernel/processes/plannings.md#^urgency-test). ^take-in

## Cycles

Two default declarations list *take in* among the operations of their planning, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states:

- the week takes in the inbox, and two of the lateral entries: the follow-ups and the fallbacks of the waits;
- the day takes in the tasks proposed for the day by the test of urgency. The committed tasks form the eighth lateral entry.

## Records

- **Read:**
  - the [inbox](../../specification/capture-record.md);
  - the waits of the stores of actions and the requests of the tasks, in the [task record](../../specification/task-record.md);
  - the tasks proposed for the day, and the tasks committed for the week.
- **Written:**
  - the new tasks, in their store of actions, and the new entries of the ideas file;
  - the scheduled follow-ups, and the tasks of each fallback;
  - the event of the decision on each task decided, and its `proposed_for` or its `ready_from` when the task is deferred;
  - the tasks decided, listed by their decision under `committed`, `deferred`, `delegated` or `dropped`, in the entry of the planning in the [log of plannings](../../kernel/processes/plannings.md#^planning-log).

## Steps at the week

1. **Inbox.** The user empties the inbox: each entry becomes a task, becomes an entry of the ideas file, or is discarded, as the decision on the [ratified ontology](../../adr/ratified-ontology.md) states. A new task names its parent by the [parent rule](../../kernel/objects/work-hierarchy.md#^parent-rule).
2. **Scheduled requests.** The user processes each request whose [response mode](../../kernel/processes/reactive-work.md#^response-modes) is `scheduled`.
3. **Waits due.** The tool lists the waits whose `follow_up_on` and the requests whose `fallback_by` fall within the new week (`horai list`, with a filter on the awaited responses), by the rule on [listing](../../adr/tracking-and-planning.md#^listing).
4. **Follow-ups.** For each [wait](../../adr/wait-records.md) whose `follow_up_on` date falls within the week, the user schedules the follow-up. Which planning lists a wait whose `follow_up_on` date has passed remains open in the decision on wait records.
5. **Fallbacks.** The user applies the fallback of each request whose latest date has passed. Without the option of external parties, step 5 is skipped, since the core records no latest date.

## Steps at the day

1. **Test of urgency.** For each task proposed for the day, the user applies the test of urgency: a test of importance, of date or dependency, and of room, as the decision on [members and delegation](../../adr/members-and-delegation.md) states. Urgency is read on recorded facts, such as the importance of the task and its `proposed_for`.
2. **Decision.** The user commits into the week each candidate that passes the test. Otherwise the user defers the candidate, delegates it or drops it, by the [four decisions](../../kernel/processes/plannings.md#^four-decisions). A task authored by a member is decided only once the operation [acknowledge](acknowledge.md) records that the user has understood it.
