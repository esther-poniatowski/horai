---
tags:
  - procedure
index: "[Operations](docs/procedures/operations/_index.md)"
aliases:
  - Distribute
  - Operation distribute
---
# Distribute

> [!QUESTION] Goal: how is the committed work placed in time, at each planning whose cycle declares the operation?

The operation **distribute** places the work in time, in [blocks](../../kernel/objects/cycle.md#^block), [request windows](../../kernel/objects/cycle.md#^window) and appointments, by the [distribution policy](../../kernel/processes/capacity-allocation.md) of the buckets. ^distribute

## Cycles

Two default declarations list *distribute* among the operations of their planning, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states:

- the round distributes the request windows: where reactive work is on, its planning places the request windows between the blocks;
- the week distributes the work of the week: its planning confirms the blocks, the request windows and the appointments, and places the preparations of the appointments.

## Records

- **Read:**
  - the [typical week](../../specification/typical-week-record.md), and the dates and the departures of the [calendar record](../../specification/calendar-record.md);
  - the computed length of the request windows;
  - the appointments, with their `preparation` and their `deliverable_type`;
  - the buckets and their bounds, in the [agent settings](../../specification/agent-settings-record.md).
- **Written:**
  - the departures and the appointments of the week, in the calendar record;
  - the `preparation` of each appointment, and the block of each preparation in `added_blocks`;
  - the loose task of each preparation, in its store of actions.

## Steps for the request windows

1. **Request windows.** Where reactive work is on, the user reads the computed length of the request windows, and places them between the blocks, as the time of the [reserve that serves requests](../../kernel/processes/reactive-work.md#^reserve). Each request window is a block labelled with the reserve `requests`.

## Steps for the work of a week

1. **Calendar.** `planning` computes the calendar of the new week. That calendar is the typical week changed by the departures of the week. The user confirms the blocks, the request windows and the appointments of the week.
2. **Departures.** The user enters in the calendar of dates each departure from the typical week not recorded yet. A departure is an appointment of one date, a recurring appointment cancelled or moved, an absence, the blocks of a date replaced, or one block added or removed.
3. **Unplaced appointments.** The user places on a date each appointment listed as unplaced in the typical week, as often as its `times` per period require, by an appointment whose field `places` names it.
4. **Preparations.** When an appointment states the `deliverable_type` expected for it, the work of that deliverable prepares the appointment. That work is budgeted by its own estimate. For each other appointment of the week that calls for a preparation, the user fills its `preparation`, a duration. The agent settings state no default duration, since the preparation depends on the object prepared, as the decision on the [fit of work to capacity](../../adr/fit-of-work-to-capacity.md) states.
5. **Charge.** The user charges the [preparation](../../kernel/processes/capacity-allocation.md#^preparation) to its parent, as the decision on the [fit of work to capacity](../../adr/fit-of-work-to-capacity.md) states:
   - when the appointment states the `deliverable_type` expected for it, the preparation is charged to a work package that names the deliverable expected, such as the slides of a talk;
   - otherwise, the user records a loose task without a parent, such as the reading before a meeting. The loose task names the appointment in `prepares`, takes the duration as its budget, and is committed at this planning.
6. **Reserve.** The user reserves the budget of the preparation in the weeks in which its tasks are committed, before the shares are divided. The hours spent on the preparation count against that reserve, and not against the shares.
7. **Block of a preparation.** The user adds before the appointment, in `added_blocks`, a block as long as the duration of the preparation, since only a block offers the task to the selection. The bucket of that block remains open, with the bucket of an appointment, in the decision on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md).
8. **Placement.** The check of `planning` verifies, over the new week, the placement of the unplaced appointments and the blocks of the preparations (`horai check`).
9. **Room.** The user keeps the fixed blocks at their positions. The user checks that the planned blocks of the week leave room for the amounts of the buckets bounded `at_least` or `exact`, jointly for the buckets of each side. The user reports a shortfall, unless a recorded adjustment suspends the bucket.
