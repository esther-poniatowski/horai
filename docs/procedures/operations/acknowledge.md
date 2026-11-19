---
tags:
  - procedure
index: "[Operations](docs/procedures/operations/_index.md)"
aliases:
  - Acknowledge
  - Operation acknowledge
---
# Acknowledge

> [!QUESTION] Goal: how are the events recorded by members read and acknowledged, at each planning whose cycle declares the operation?

The operation **acknowledge** reads and acknowledges the events of [members](../../kernel/objects/member.md#^member). ^acknowledge

## Cycles

Two default declarations list *acknowledge* among the operations of their planning, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. The two plannings read different sets of events, as the decision on [members and delegation](../../adr/members-and-delegation.md) states:

- the day reads a digest of the events recorded since the last watermark `acknowledged`;
- the week reads the events still unacknowledged.

Every planning may read the events of members to plan the coming iterations.

## Records

- **Read:**
  - the events of each task, `{at, by}`, and its time `acknowledged`, in the [task record](../../specification/task-record.md);
  - the latest watermark `acknowledged` of a day planning, in the [log record](../../specification/log-record.md);
  - the members, in the [team record](../../specification/team-record.md).
- **Written:**
  - the acknowledgement of each task whose events were read;
  - the watermark `acknowledged`, in the entry of a day planning.

## Steps at the day

1. **Digest.** The user reads the digest of the events recorded by members since the last watermark `acknowledged`, by the rule of [acknowledgement](../../kernel/objects/member.md#^acknowledgement).
2. **Decided candidates.** The decision of the operation [take in](take-in.md) on each task proposed for the day acknowledges that task, as the [test of urgency](../../kernel/processes/plannings.md#^urgency-test) states. The user leaves the other events in the digest, to be acknowledged at the latest at the week planning.
3. **Watermark.** The user writes, optionally, the watermark `acknowledged` in the entry of the day planning: every event recorded before its time is acknowledged.

## Steps at the week

1. **Events.** The user reads the events of members still unacknowledged.
2. **Acknowledgement.** The user acknowledges each task whose events were read. When a member writes a task for the user to perform, the task is committed only after the user acknowledges it, by the [limits](../../kernel/objects/member.md#^limits) of a member. The decision on a proposal that a member recorded acknowledges that proposal.
