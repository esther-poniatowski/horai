---
tags:
  - procedure
index: "[Operations](docs/procedures/operations/_index.md)"
aliases:
  - Adjust
  - Operation adjust
  - Readjust
  - Operation readjust
---
# Adjust

> [!QUESTION] Goal: how is a plan restored when an event breaks one of its commitments?

The operation **adjust** restores a plan whose commitments no longer fit, by the [order of adjustments](../../kernel/objects/deadline.md#^adjustment-order). ^adjust

## Cycles

A cycle adjusts its plan only when it declares *adjust*. Every default cycle declares *adjust*: the season, the round, the week and the day, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. The operation runs in an [unscheduled planning](../../kernel/processes/plannings.md#^unscheduled-planning) of the cycle. An event triggers that planning when the event breaks one of the commitments of the cycle.

## Records

- **Read:**
  - the commitments of the plan of the cycle, in the log of plannings and in the committed records;
  - the deadlines, in the [level records](../../specification/level-records.md);
  - the buckets and their bounds, in the [agent settings](../../specification/agent-settings-record.md).
- **Written:**
  - an adjustment entry for each adjustment, in the [log record](../../specification/log-record.md);
  - the entry of the unscheduled planning in the log of plannings.

## Steps

1. **Event.** The user names the event that breaks a commitment of the cycle: a failed feasibility test, an unexpected task that does not fit, or an overrun. A [gate](../../kernel/objects/milestone.md#^gate) reached also leads to this operation, when the decision of the planning on its endeavor changes the plan.
2. **Adjustments.** The user applies the adjustments in their fixed order. For a failed feasibility test, the [deadline feasibility](../deadline-feasibility.md) states the adjustments step by step.
3. **Record.** The user records each adjustment in an adjustment entry, with the work or the time that it displaces, as the [recorded adjustment](../../kernel/processes/imposed-deadlines.md#^recorded-adjustment) requires.
4. **Parent.** When the cycle cannot absorb the failure, the user passes it to the parent of the cycle. When the parent declares *adjust*, the parent adjusts its own plan in turn.
5. **Log.** The user writes the entry of the unscheduled planning in the log of plannings.

The decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) leaves three questions of this operation open:

- the steps of the common policy followed by an unscheduled planning, since no iteration ends at an unscheduled planning;
- the key of the log entry of an unscheduled planning that falls on the date of a scheduled planning of its cycle;
- a failure passed to a parent that does not declare *adjust*.
