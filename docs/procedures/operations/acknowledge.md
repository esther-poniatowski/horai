---
tags:
  - procedure
index: "[Operations](docs/procedures/operations/_index.md)"
aliases:
  - Acknowledge
  - Operation acknowledge
---
# Acknowledge

> [!QUESTION] Goal: how does the user read the events recorded by members, and record whether the user has understood each task of a member, at each planning whose cycle declares the operation?

The operation **acknowledge** reads the events of [members](../../kernel/objects/member.md#^member). The operation then records the [acknowledgement](../../kernel/objects/member.md#^acknowledgement) of each task authored by another than the user: whether the user has understood the task. The acknowledgement takes no decision: the planning decides an understood task at its step of commitment, by one of the [four decisions](../../kernel/processes/plannings.md#^four-decisions). ^acknowledge

## Cycles

Two default declarations list *acknowledge* among the operations of their planning, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. The two plannings read different sets of events, as the decision on [members and delegation](../../adr/members-and-delegation.md) states:

- the day reads the [digest](../../kernel/objects/member.md#^digest) of the events recorded by members since the last day planning;
- the week reads the events of the tasks that await a decision.

Reading the events decides no task. When the day planning leaves a task of a member undecided, the task waits for a decision, at the week planning at the latest. Every planning may read the events of members to plan the coming iterations.

## Records

- **Read:**
  - the `events` and the field `acknowledgement` of each task, in the [task record](../../specification/task-record.md);
  - the entry of the last day planning, in the [log record](../../specification/log-record.md);
  - the members, in the [team record](../../specification/team-record.md).
- **Written:**
  - the field `acknowledgement` of each task processed, `understood` or `needs_clarification`, and the event `acknowledged`, in the task record.

## Steps at the day

1. **Digest.** The user reads the digest of the events recorded by members since the last day planning.
2. **Acknowledgement.** For each task proposed for the day and authored by a member, the user records `understood` when the task is understood. Otherwise, the user records `needs_clarification`, and the task goes back to its author.
3. **Decision.** The operation [take in](take-in.md) decides each understood task proposed for the day, by the [test of urgency](../../kernel/processes/plannings.md#^urgency-test). The other tasks of members wait for a decision.

## Steps at the week

1. **Events.** The user reads the events of the tasks of members that await a decision.
2. **Acknowledgement.** For each such task not yet understood, the user records `understood` or `needs_clarification`, as at the day.
3. **Decision.** The step of commitment of the week planning decides each understood task by one of the four decisions. When a member writes a task for the user to perform, only a planning commits it, by the [limits](../../kernel/objects/member.md#^limits) of a member.

The decision on [members and delegation](../../adr/members-and-delegation.md) leaves two questions of this operation open:

- which events of a member call for a new decision on a task already decided, such as a change of its scope or its closure;
- the time from which the digest of a day planning starts, since the log of plannings dates its entries without a time.
