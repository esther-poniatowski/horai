---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Cycle
  - Iteration
  - Period of a cycle
  - Horizon
  - Round
  - Season
  - Cool-down
  - Block
  - Window
  - Request window
  - Declaration of a cycle
  - Placement of a planning
  - Planning horizon
---
# Cycle

> [!QUESTION] Goal: at which recurring periods is a plan redone, and what does the planning of each iteration commit?

## Cycle, iteration and period

A **cycle** is a recurring period at which a plan is redone, such as the week or the round. The user declares the cycles under the rules of the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md). ^cycle

An **iteration** is one occurrence of a cycle, such as the week of 16 November or one round. ^iteration

The **period** of a cycle is the length of one iteration, such as one week or four to six weeks. The declaration of the cycle states its period. Outside a cycle, "period" keeps its other senses, among them the span of a [threshold](role-and-aim.md#^threshold), such as `per: P1Y`, and any ISO 8601 duration, such as `P2W`. ^period

- **Parent.** A cycle contained in a longer declared cycle names that cycle as its parent. The parent is the **cycle above** its child, and the longest declared cycle has no cycle above it. The period of a parent holds a whole number of the periods of its child. ^parent
- **Key.** The **key** of a cycle is the identifier by which the records name the cycle, such as `week` in `proposed_for` or in an entry of the log of plannings. The name of the field that states it remains open. ^key
- **Plan of a cycle.** The **plan** of a cycle is the set of records that the plannings of that cycle commit, as the entries of the [log of plannings](../processes/plannings.md#^planning-log) list them. ^plan
- **Failure passed upward.** A failure that a cycle cannot absorb passes to its parent, as the [planning process](../processes/plannings.md#^unscheduled-planning) states for an unscheduled planning.
- **Record of an iteration.** The calendar records an iteration of any declared cycle in a record of type `horai:iteration@1` under `calendar/iterations/`. The record names its cycle, and its other fields remain open.

## Horizon

The **horizon** of a planning is the span ahead that the planning examines. The horizon is distinct from the period of the cycle. The horizon may exceed the period, so that a plan is redone before its horizon ends. ^horizon

## Declaration of a cycle

The **declaration** of a cycle is the set of properties, listed below, that define the cycle. The [plannings](../processes/plannings.md#^planning) of two cycles differ by the declarations of their cycles. ^declaration

- its key, its period, its parent and its horizon;
- the kind of record that its planning commits: [endeavors](milestone.md#^endeavor), work packages, or tasks;
- the operations of its planning, drawn from the [catalog of operations](../processes/plannings.md#^operations), and the records that the review of its planning examines;
- the placement and the duration of its planning.

Two cycles may commit the same kind of record. Endeavors, work packages and tasks are each committed by at least one declared cycle.

A rule designates a cycle by an operation or a kind of record of its declaration. For example, a rule names "the cycle that allocates on the outer side", which is the round by default. The keys of the default cycles appear only in the default declarations and in the default procedures.

The **placement** of a planning is its position within each iteration of its cycle. Each cycle declares the placement of its planning, independently of any cool-down. When plannings of several cycles fall on one date, they are held from the longest cycle to the shortest. The [allocation of capacity](../processes/capacity-allocation.md#^planning-reserve) states the reserve of the overhead and the reserve that holds the planning of a cycle longer than the week. ^placement

## Default cycles

The default profile declares four cycles, from the longest to the shortest. ^default-cycles

| Cycle | Period | Records committed | Limit |
| --- | --- | --- | --- |
| Season | two rounds | endeavors | the [cap](bucket.md#^cap) of each bucket of the outer side that states one, the commitment criteria of the aims, and the feasibility test, by the [commitment of endeavors](../processes/plannings.md#^endeavor-commitment) |
| Round | four to six weeks, whose last week is the cool-down | work packages, each with its budget | the amount of each bucket of the outer side, by the [fit of the work packages](../processes/capacity-allocation.md#^round-fit) |
| Week | one week | tasks | the [plannable capacity](availability.md#^plannable-capacity) of the week, divided among the buckets |
| Day | one day | the tasks committed into the week | the [test of urgency](../processes/plannings.md#^urgency-test) |

- **Round.** The **round** is the default cycle whose period is four to six weeks, formerly called the cycle. The declaration of the round states its period, and the parameter `cycle_length` is retired. The boundaries of a round follow the dates of the [party to whom the agent is accountable](external-party.md#^accountable-party) when there is one, and the cadence of the agent otherwise. In the records written before 2026-11-19, "cycle" names the round, such as a work package "finished within one cycle". ^round
- **Season.** The **season** is the default cycle that commits the endeavors, formerly called the strategic level. ^season
- **Marks of the day.** The operation [*focus*](../../procedures/operations/focus.md) of the day planning chooses a main task and other marks among the committed tasks, at most `daily_marks` in all. The marks order the work, and no mark is a commitment.

## Cool-down

A **cool-down** is one span at the end of each iteration of a cycle, served by the reserves placed there. Each such reserve keeps the form of a [bucket](bucket.md#^form) and adds only its placement. A cool-down is optional at every cycle, the round included. The default round declares one: its last week. ^cool-down

- **Use.** A cool-down serves the work on the entries of the [register of debt](activity.md#^fault-and-weakness), of every deliverable and asset.
- **Overrun.** A cool-down absorbs overrun. Every work package under a budget may draw on the cool-down of its cycle when it overruns. A work package that states a question never draws on it, since such a work package reaches its checkpoint at its [appetite](appetite.md).
- **Capacity of an iteration.** The amounts of the buckets of the outer side are computed on an iteration of the cycle that allocates on the outer side. When that cycle holds a cool-down, the cool-down is subtracted from the iteration, as the decision on the [fit of work to capacity](../../adr/fit-of-work-to-capacity.md) states.

## Blocks and request windows

The operation [*distribute*](../../procedures/operations/distribute.md) of a planning places the work in time, in blocks, request windows and appointments.

- **Block.** A **block** is a contiguous span of a day, in place of many short spans, as the decision on [day theming](../../adr/day-theming.md) records. A block is labelled with one [bucket](bucket.md#^sides) of the outer side, with the overhead or with a [reserve](../processes/capacity-allocation.md#^reserve-blocks), or is left general. A request window is labelled with the reserve `requests`, and a block of repairs with the reserve `repairs`. The [blocks of a reserve](../processes/capacity-allocation.md#^reserve-blocks) state the length of a block of a bucket or of the overhead, of a request window and of a block of repairs. The parameter `block_length` sets the length of a block of a bucket or of the overhead. The length of a block remains open among the amendments of the distribution policy. An appointment has the length fixed by its party, and its preparation draws on a reserve of the duration `preparation` stated on the appointment, as the [allocation of capacity](../processes/capacity-allocation.md#^preparation) states. When the [availability](availability.md#^slots) is fragmented, blocks become slots of the available length. Inside a block, the next task follows the [selection inside a block](../processes/capacity-allocation.md#^block-selection). ^block
- **Request window.** A **request window** is a short block of the typical week, placed between two blocks and labelled with the reserve `requests`, as the decision on [allocation by target output and direction](../../adr/allocation-by-target-output-and-direction.md) states. The request window holds the [reserve that serves requests](bucket.md#^reserves). In a request window, the requests of others are served, and the short tasks that [hand off](../processes/task-selection.md#^hand-off-key) to a party or to a member are done, from any bucket. ^window

The [planning process](../processes/plannings.md) states the [common policy](../processes/plannings.md#^common-policy) of the plannings and the [catalog of operations](../processes/plannings.md#^operations).

## Open questions

The decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) leaves open the questions below on the cycles:

- the names of the fields of a declaration, and the file that holds the declarations, the domain profile or the agent settings;
- whether two cycles may share a parent, and whether each iteration of a child must start with an iteration of its parent;
- whether a cycle may commit no kind of record, and the check of the declarations that leave a kind of record uncommitted;
- the default horizon of each cycle, such as a horizon equal to the period, and the horizon of the season;
- the notation of a rule of recurrence that counts the iterations of a named cycle, and the fields of the record of an iteration;
- whether the cadence of a planning is the period of its cycle or the rule of recurrence of its task of the overhead;
- the form in which a cycle states the placement of its planning, and the field by which a reserve is placed in a cool-down;
- how an overrun drawn on a cool-down counts against the reserves placed there;
- the expiry of the commitments of two cycles that commit the same record.
