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

The operation **acknowledge** reads the events of [members](../../kernel/objects/member.md#^member). A planning gives a task of a member its [acknowledgement](../../kernel/objects/member.md#^acknowledgement) when the planning commits or refuses the task. ^acknowledge

## Cycles

Two default declarations list *acknowledge* among the operations of their planning, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. The two plannings read different sets of events, as the decision on [members and delegation](../../adr/members-and-delegation.md) states:

- the day reads the [digest](../../kernel/objects/member.md#^digest) of the events recorded by members since the last day planning;
- the week reads the events still unacknowledged.

Reading the events acknowledges no task. When the day planning leaves a task of a member undecided, the task stays unacknowledged until a planning commits or refuses it, at the week planning at the latest. Every planning may read the events of members to plan the coming iterations.

## Records

- **Read:**
  - the events of each task, `{at, by}`, and its time `acknowledged`, in the [task record](../../specification/task-record.md);
  - the entry of the last day planning, in the [log record](../../specification/log-record.md);
  - the members, in the [team record](../../specification/team-record.md).
- **Written:**
  - the time `acknowledged` of each task of a member, at its commitment or its refusal, in the task record.

## Steps at the day

1. **Digest.** The user reads the digest of the events recorded by members since the last day planning.
2. **Decided candidates.** The operation [take in](take-in.md) commits or refuses each task proposed for the day, by the [test of urgency](../../kernel/processes/plannings.md#^urgency-test). Each such decision on a task of a member acknowledges that task. The user records the time of the decision in the field `acknowledged` of the task. The other tasks of members stay unacknowledged.

## Steps at the week

1. **Events.** The user reads the events of members still unacknowledged.
2. **Acknowledgement.** Each commitment or refusal of a task of a member acknowledges that task. The user records the time of each acknowledgement in the field `acknowledged` of the task. A task of a member left undecided stays unacknowledged until a planning commits or refuses it, at the week planning at the latest. When a member writes a task for the user to perform, the task is committed only after the user acknowledges it, by the [limits](../../kernel/objects/member.md#^limits) of a member.

The decision on [members and delegation](../../adr/members-and-delegation.md) leaves two questions of this operation open:

- how a planning acknowledges the events of a task that it neither commits nor refuses, such as a task that a member performs and closes;
- the time from which the digest of a day planning starts, since the log of plannings dates its entries without a time.
