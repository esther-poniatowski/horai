---
tags:
  - procedure
index: "[Operations](docs/procedures/operations/_index.md)"
aliases:
  - Readjust
  - Operation readjust
---
# Readjust

> [!QUESTION] Goal: how is a plan restored when an event breaks one of its commitments?

The operation **readjust** restores a plan whose commitments no longer fit, by the [order of adjustments](../../kernel/objects/deadline.md#^adjustment-order). ^readjust

## Cycles

No default declaration lists *readjust* among the operations of a scheduled planning, as the default declarations of the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) state. A [readjustment](../../kernel/processes/plannings.md#^readjustment) is triggered by an event, not by the calendar, and each cycle readjusts its own plan when one of its commitments breaks. A readjustment is an unscheduled planning of its cycle.

## Records

- **Read:**
  - the commitments of the plan of the cycle, in the log of plannings and in the committed records;
  - the deadlines, in the [level records](../../specification/level-records.md);
  - the buckets and their bounds, in the [agent settings](../../specification/agent-settings-record.md).
- **Written:**
  - an adjustment entry for each adjustment, in the [log record](../../specification/log-record.md);
  - the entry of the readjustment in the log of plannings.

## Steps

1. **Event.** The user names the event that breaks a commitment of the cycle: a failed feasibility test, an unexpected task that does not fit, or an overrun.
2. **Adjustments.** The user applies the adjustments in their fixed order. For a failed feasibility test, the [deadline feasibility](../deadline-feasibility.md) states the adjustments step by step.
3. **Record.** The user records each adjustment in an adjustment entry, with the work or the time that it displaces, as the [recorded adjustment](../../kernel/processes/imposed-deadlines.md#^recorded-adjustment) requires.
4. **Parent.** When the cycle cannot absorb the failure, the user passes it to the parent of the cycle, whose plan is then readjusted.
5. **Log.** The user writes the entry of the readjustment in the log of plannings.

The decision on cycles, horizons and operations leaves two questions of this operation open:

- the steps of the common policy followed by a readjustment, since no iteration ends at a readjustment;
- the key of the log entry of a readjustment that falls on the date of a scheduled planning of its cycle.
