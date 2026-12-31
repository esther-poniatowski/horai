---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Calendar record
  - Iteration record
  - Period record
  - Round record
  - Cycle record
  - Calendar of dates
---
# Calendar record

> [!QUESTION] Goal: which fields state the iterations of the cycles, and the departures of single dates from the typical week, so that the allocation can be checked and the views computed?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

## Iteration

The record of an iteration states one [iteration](../kernel/objects/cycle.md#^iteration) of a declared [cycle](../kernel/objects/cycle.md#^cycle), and names that cycle. Its type is `horai:iteration@1`, and its file lies under `calendar/iterations/`, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states. That decision retires the record of a cycle, `horai:cycle@1` under `calendar/cycles/`.

The same decision leaves open the fields of the record of an iteration, including the field that names its cycle. It also leaves open the file that holds the declarations of the cycles, and the names of their fields. Therefore, the table below keeps only the fields of the former record of a round that still describe an iteration of the [round](../kernel/objects/cycle.md#^round). The records leave open whether these fields describe the iterations of every cycle.

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `id` | always | authored | an identifier, which names the file of the iteration | [file layout](file-layout.md) |
| `starts_on`, `ends_on` | always | authored | dates, formerly `start` and `end` | [round](../kernel/objects/cycle.md#^round) |
| `cool_down` | when the round declares one, as the default round does | authored | the dates of the cool-down, the last week of the round by default; no record names this field, whose name remains open in the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) | [cool-down](../kernel/objects/cycle.md#^cool-down), [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) |
| `capacity` | always | computed | the plannable capacity of the round: that of its weeks, less the reserves per round, at the low quantile of the availability; the amounts of the buckets of the outer side are computed on the round, the cycle that allocates on the outer side by default, less its cool-down. The capacity of the cool-down serves the work on debt, and absorbs overrun | [plannable capacity](../kernel/objects/availability.md#^plannable-capacity), [fit of work to capacity](../adr/fit-of-work-to-capacity.md) |

The fit runs at the planning of the cycle that allocates on the outer side, the round by default. That planning fits the budgets of the selected work packages of each bucket of the outer side against the amount of that bucket, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states.

A cool-down is optional at every cycle, and an overrun may draw on it, as the [cool-down](../kernel/objects/cycle.md#^cool-down) states. The decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) leaves two questions open: the field that places a reserve in a cool-down, and how an overrun drawn on a cool-down counts against the reserves placed there.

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

An appointment may state `deliverable_type`, the type of the deliverable expected for it, such as slides or a report. An appointment may also state `preparation`, the duration of its preparation, independent of the length of the appointment, as the decisions on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) and on [explicit names](../adr/explicit-names.md) state. A task of the preparation names the appointment in `coordination.prepares`, and reads the start of the appointment as a derived deadline, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states. When an appointment expects a deliverable, the work of that deliverable prepares the appointment. That work is budgeted by its own estimate. Any other appointment states `preparation` when it needs one, and no preparation otherwise, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states. The default duration `preparation_default` of the agent settings is retired.

The preparation is charged to its parent, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states. The parent is a work package that names the deliverable expected for the appointment, such as the slides of a talk. A preparation such as the reading before a meeting has no parent. The budget of the preparation is reserved in the weeks in which its tasks are committed, before the shares are divided. The hours spent on the preparation count against that reserve, and not against the shares. The same decision leaves open, among other questions, two questions on the preparation: whether a deadline may borrow its reserve, and whether that reserve counts in the check of `discretion_min`.

The bucket of an appointment replaces its former stream. The decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) leaves open that bucket and the overrun, restated on buckets.

## Checks

- **Month of the file.** Each date of `days`, and the first date of each absence, falls within the month of the file.
- **Absences.** An absence ends on or after its first date.
- **Recurring appointments.** A cancelled or moved identifier names a recurring appointment of the weekday of the date.
- **Blocks.** A removed start names a block of the date.
- **Unplaced appointments.** Each unplaced appointment of the typical week is placed `times` in each of its periods. A period of one week is the seven dates that start at the last week planning held; a longer period is checked in the week in which it ends. A week whose dates are all unavailable is not checked, nor is an ended week; a shortfall is reported as a warning.
- **Fixed blocks.** When a dated appointment overlaps a block of the typical week marked `fixed`, the check reports the overlap.
- **Room on a dated week.** On each dated week, the planned blocks leave room, jointly for the buckets of each side, for the amounts of the buckets bounded `at_least` or `exact`. A shortfall is reported, unless a recorded adjustment suspends a bucket. A general block of 3 hours does not give room to two buckets that each lack 2 hours.
- **Labels.** A block follows the labels of the [typical week](typical-week-record.md).
