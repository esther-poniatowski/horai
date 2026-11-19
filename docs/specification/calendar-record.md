---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Calendar record
  - Period record
  - Round record
  - Cycle record
  - Calendar of dates
---
# Calendar record

> [!QUESTION] Goal: which fields state the periods of the cycles, and the departures of single dates from the typical week, so that the allocation can be checked and the views computed?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

## Period

The record of a period states one period of a declared [cycle](../kernel/objects/cycle.md#^cycle), and names that cycle. Its type is `horai:period@1`, and its file lies under `calendar/periods/`, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states. That decision retires the record of a cycle, `horai:cycle@1` under `calendar/cycles/`.

The same decision leaves open the fields of the record of a period, including the field that names its cycle. It also leaves open the file that holds the declarations of the cycles, and the names of their fields. Therefore, the table below keeps only the fields of the former record of a round that still describe a period of the [round](../kernel/objects/cycle.md#^round). The records leave open whether these fields describe the period of every cycle.

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `id` | always | authored | an identifier, which names the file of the period | [file layout](file-layout.md) |
| `start`, `end` | always | authored | dates | [round](../kernel/objects/cycle.md#^round) |
| `cool_down` | when the round declares one, as the default round does | authored | the dates of the cool-down, the last week of the round by default: the span at the end of the round served by the reserves placed there | [cool-down](../kernel/objects/cycle.md#^cool-down), [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) |
| `capacity` | always | computed | the plannable capacity of the round: that of its weeks, less the reserves per round, at the low quantile of the availability; the amounts of the buckets on types of deliverable are computed on the round, the cycle that allocates on the outer side by default, less its cool-down. The capacity of the cool-down serves the work on debt, and absorbs overrun | [plannable capacity](../kernel/objects/availability.md#^plannable-capacity), [fit of work to capacity](../adr/fit-of-work-to-capacity.md) |

The fit runs at the planning of the cycle that allocates on the outer side, the round by default. That planning fits the budgets of the selected work packages of each bucket of the outer side against the amount of that bucket, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states.

A cool-down is optional at every cycle, the round included. The default round declares one, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states. Every work package under a budget may draw on the cool-down of its cycle when it overruns. An exploration never draws on the cool-down, since it stops at its appetite. That decision leaves two questions open: the field that places a reserve in a cool-down, and how an overrun drawn on a cool-down counts against the reserves placed there.

## Dates of a month

The departures of single dates from the [typical week](typical-week-record.md) are recorded in the file of their month, as soon as they are known, whatever the date of the next week planning. The week of commitment does not depend on these files: it starts at a week planning held, as the [log of plannings](log-record.md) records it.

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `month` | always | authored | the month of the file, which names it | [file layout](file-layout.md) |
| `unavailable` | when an absence starts in the month | authored | per absence, `from`, its first date, optionally `to`, its last date, `from` when absent, and optionally a `reason`, shown in the week view | [availability](../kernel/objects/availability.md#^availability) |
| `days` | when a date of the month departs from the typical week | authored | for each such date, the fields of the next table | [week planning](../procedures/week-planning.md) |

## Departures of a date

A date takes only the fields of its departures. The calendar of the date is the typical day of its weekday, changed by these fields. A date covered by an absence holds no entry.

| Field | Values | Effect |
| --- | --- | --- |
| `blocks` | blocks in the form of the [typical week](typical-week-record.md) | the blocks of the date, in place of those of the typical day |
| `removed_blocks` | the starts of typical blocks | those blocks are removed on this date |
| `added_blocks` | blocks in the form of the typical week | blocks added on this date |
| `appointments` | per appointment, an identifier, a start, a length, the party, and optionally a title, `deliverable_type`, the type of the deliverable expected for it, `preparation`, the duration of its preparation, and `places`, the identifier of the unplaced appointment that it places | appointments of this date only, added to the recurring ones |
| `cancelled` | identifiers of recurring appointments | the occurrences of this date are cancelled |
| `moved` | per recurring appointment, its identifier, a new start, and optionally a new length | the occurrence of this date is held at another hour |

An appointment may state `deliverable_type`, the type of the deliverable expected for it, such as slides or a report. An appointment may also state `preparation`, the duration of its preparation, independent of the length of the appointment, as the decisions on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) and on [explicit names](../adr/explicit-names.md) state. A task of the preparation names the appointment in `coordination.prepares`. The week planning fills `preparation` by default from the allocation, and the agent may adjust it.

The preparation is charged to its parent, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states. The parent is a work package that names the deliverable expected for the appointment, such as the slides of a talk. A preparation such as the reading before a meeting has no parent. The budget of the preparation is reserved in the weeks in which its tasks are committed, before the shares are divided. The hours spent on the preparation count against that reserve, and not against the shares. The same decision leaves open, among other questions, three questions on the preparation: the default duration of a preparation, whether a deadline may borrow its reserve, and whether that reserve counts in the check of `discretion_min`.

The bucket of an appointment, which replaces its former stream, and the overrun, restated on buckets, remain open, as the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) lists.

## Checks

- **Month of the file.** Each date of `days`, and the first date of each absence, falls within the month of the file.
- **Absences.** An absence ends on or after its first date.
- **Recurring appointments.** A cancelled or moved identifier names a recurring appointment of the weekday of the date.
- **Blocks.** A removed start names a block of the date.
- **Unplaced appointments.** Each unplaced appointment of the typical week is placed `times` in each of its periods. A period of one week is the seven dates that start at the last week planning held; a longer period is checked in the week in which it ends. A week whose dates are all unavailable is not checked, nor is an ended week; a shortfall is reported as a warning.
- **Preparations.** The check reports a duration of preparation that departs from the default filled by the week planning.
- **Fixed blocks.** When a dated appointment overlaps a block of the typical week marked `fixed`, the check reports the overlap.
- **Room on a dated week.** On each dated week, the planned blocks leave room, jointly for the buckets of each side, for the amounts of the buckets bounded `at_least` or `exact`. A shortfall is reported, unless a recorded adjustment suspends a bucket. A general block of 3 hours does not give room to two buckets that each lack 2 hours.
- **Labels.** A block follows the labels of the [typical week](typical-week-record.md).
