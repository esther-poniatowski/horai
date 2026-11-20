---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Typical week record
  - Availability record
---
# Typical week record

> [!QUESTION] Goal: which fields state the time of the agent in a typical week and its placement in blocks, so that capacity is planned on the time that is usable?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

The typical week states the [availability](../kernel/objects/availability.md#^availability) of the agent as the agent reasons about it: the spans available on each weekday, the appointments fixed by others within them, and the blocks. A date departs from it in the calendar of dates, as the [calendar record](calendar-record.md) states.

## Week

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `predictable` | always | authored | whether the free time of the coming week is known at the week planning | [availability](../kernel/objects/availability.md#^availability) |
| `poor_week` | always | authored | a duration: the working time of a poor week, on which an unpredictable week is planned | [availability](../kernel/objects/availability.md#^availability) |
| `days` | unless `weekly_hours` is stated | authored | for each weekday, the fields of the next table | [block](../kernel/objects/cycle.md#^block) |
| `weekly_hours` | unless `days` is stated | authored | a duration: the working time of a typical week, for an agent without fixed spans | [availability](../kernel/objects/availability.md#^availability) |
| `unplaced` | optional | authored | the appointments held without a fixed slot, each with an identifier, a length, the party, optionally a title, a number `times` per period (1 when absent), and a period `every`: a number of weeks such as `P2W`, counted from the date `from`, or a calendar month, `P1M`, one week when absent; the calendar of dates places them | [recurrence](../adr/uniform-selection-and-recurrence.md) |
| `capacity` | always | computed | the working time of a typical week: `weekly_hours`, or else the sum of the spans | [plannable capacity](../kernel/objects/availability.md#^plannable-capacity) |
| `minimum_span` | with `days` | computed | the shortest available span of the week | [slots](../kernel/objects/availability.md#^slots) |
| `capacity_estimate` | option availability model | computed | the distribution of the weekly capacity, from the clock entries | [estimates](../kernel/foundations/parameters.md#^parameter-kinds) |

## Day

A span is written as its start and its end, such as `08:30-12:30`, and the end may be `24:00`. A block and an appointment are written as a start and a length.

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `spans` | always | authored | the spans available on the weekday, disjoint | [availability](../kernel/objects/availability.md#^availability) |
| `appointed` | optional | authored | the recurring appointments of the weekday, each with an identifier, a start, a length, the party, optionally a title, optionally `deliverable_type`, the type of the deliverable expected for it, and `preparation`, the duration of its preparation, as the [calendar record](calendar-record.md) states, optionally `from`, the date of its first occurrence, and either `every`, a number of weeks such as `P2W` counted from `from`, or `occurrences_in_month`, such as `[1, -1]` for the first and the last of the month; every week when neither is stated | [recurrence](../adr/uniform-selection-and-recurrence.md) |
| `blocks` | optional | authored | per block, a start, a length, optionally `serves`, its label, and optionally `fixed`, by which the block keeps its hour when a week departs from the typical week | [block](../kernel/objects/cycle.md#^block), [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) |

The identifier of a recurring appointment is unique in the plan, and an appointment held on several weekdays keeps one identifier on all of them. A week cancels or moves one occurrence of it by that identifier.

A [block](../kernel/objects/cycle.md#^block) of the typical week names in its field `serves` one [bucket](../kernel/objects/bucket.md) of the outer side, `overhead` or a reserve. These labels are stated by the decisions on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md), on [explicit names](../adr/explicit-names.md) and on [allocation by target output and direction](../adr/allocation-by-target-output-and-direction.md). A block that names none of them is general. A block of a bucket or of the overhead lasts a half-day or a day, and is fixed when it carries a floor of the outer side. The work served by a block of a reserve is stated on the [blocks of a reserve](../kernel/processes/capacity-allocation.md#^reserve-blocks). A [request window](../kernel/objects/cycle.md#^window) is a block of the reserve `requests`, whose length is the [length of a request window](../kernel/processes/reactive-work.md#^reserve). A block of repairs is a block of the reserve `repairs`, sized as a request window on the logged load of the repairs, as the [blocks of a reserve](../kernel/processes/capacity-allocation.md#^reserve-blocks) state.

The bucket of an appointment replaces its former stream. The decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) leaves that bucket open.

## Checks

- **Spans.** The spans of a weekday end after they start, and do not overlap.
- **Placement.** Each block and appointment lies within a span, and no two of them overlap.
- **Labels.** The field `serves` of a block names a bucket of the outer side of the [agent settings](agent-settings-record.md), `overhead` or a reserve of the agent settings, or the block is general.
- **Recurrence.** The date `from` of a recurring appointment falls on its weekday.
- **Energy.** No record restates on buckets the check of energy on the blocks of the typical week. The complexity of a block is computed from the complexity of its committed tasks, weighted by their budgets, and the distribution policy places the blocks of high complexity in the hours of high energy.
- **Plannable time.** The plannable time of the typical week is its spans, less the mean weekly time of the recurring and the unplaced appointments, less the reserves per week and per day. The shares of the buckets divide that remainder. The allocation is checked on the hours logged over each iteration of the cycle named by the field `per` of each bucket, wherever they were spent, and not on the blocks that bear its label, as the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) states.
