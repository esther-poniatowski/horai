---
tags:
  - procedure
index: "[Operations](docs/procedures/operations/_index.md)"
aliases:
  - Acknowledge
  - Operation acknowledge
---
# Acknowledge

> [!QUESTION] Goal: how are the events recorded by members read, and the tasks of members acknowledged, at each planning whose cycle declares the operation?

The operation **acknowledge** reads the events of [members](../../kernel/objects/member.md#^member). The operation then decides each task of a member: it gives the task its [acknowledgement](../../kernel/objects/member.md#^acknowledgement), the acceptance that the task must be carried out whoever its assignee, or it refuses the task. ^acknowledge

## Cycles

Two default declarations list *acknowledge* among the operations of their planning, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. The two plannings read different sets of events, as the decision on [members and delegation](../../adr/members-and-delegation.md) states:

- the day reads the [digest](../../kernel/objects/member.md#^digest) of the events recorded by members since the last day planning;
- the week reads the events of the tasks that await a decision.

Reading the events decides no task. When the day planning leaves a task of a member undecided, the task waits for a decision, at the week planning at the latest. Every planning may read the events of members to plan the coming iterations.

## Records

- **Read:**
  - the events of each task, `{at, by}`, and its time `acknowledged`, in the [task record](../../specification/task-record.md);
  - the entry of the last day planning, in the [log record](../../specification/log-record.md);
  - the members, in the [team record](../../specification/team-record.md).
- **Written:**
  - the time `acknowledged` of each task of a member that the planning acknowledges, in the task record;
  - each refused task, in the entry of the planning in the log of plannings.

## Steps at the day

1. **Digest.** The user reads the digest of the events recorded by members since the last day planning.
2. **Decided candidates.** The operation [take in](take-in.md) admits or refuses each task proposed for the day, by the [test of urgency](../../kernel/processes/plannings.md#^urgency-test). Admitting a task of a member acknowledges it, and the user records the time in the field `acknowledged` of the task; refusing it decides it. The other tasks of members wait for a decision.

## Steps at the week

1. **Events.** The user reads the events of the tasks of members that await a decision.
2. **Decision.** The user decides each such task. To acknowledge it, the user accepts that the task must be carried out, whoever its assignee, and records the time in the field `acknowledged` of the task; a task for the user is acknowledged by its commitment, and a task that a member has already performed and closed is acknowledged after the fact. Otherwise the user refuses the task in the log entry of the planning. When a member writes a task for the user to perform, only a planning commits it, by the [limits](../../kernel/objects/member.md#^limits) of a member.

The decision on [members and delegation](../../adr/members-and-delegation.md) leaves two questions of this operation open:

- which events of a member call for a new decision on a task already decided, such as a change of its scope or its closure;
- the time from which the digest of a day planning starts, since the log of plannings dates its entries without a time.
