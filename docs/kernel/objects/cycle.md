---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Cycle
  - Period of a cycle
  - Horizon
  - Round
  - Season
  - Cool-down
  - Block
  - Window
  - Request window
  - Planning horizon
---
# Cycle

> [!QUESTION] Goal: at which recurring periods is a plan redone, and what does the planning of each period commit?

## Cycle and period

A **cycle** is a recurring period at which a plan is redone, and the user declares the cycles. Each occurrence of a cycle is one **period** of that cycle. The rules are stated in the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md). ^cycle

- **Parent.** A cycle contained in a longer declared cycle names that cycle as its parent. The period of a parent holds a whole number of the periods of its child.
- **Failure passed upward.** A failure that a cycle cannot absorb passes to its parent, as the [planning process](../processes/plannings.md#^readjustment) states for a readjustment.

## Horizon

The **horizon** of a planning is the span ahead that the planning examines. The horizon is distinct from the period of the cycle. The horizon may exceed the period, so that a plan is redone before its horizon ends. ^horizon

## Declaration of a cycle

A cycle states the properties below. The [plannings](../processes/plannings.md) of two cycles differ by the declarations of their cycles. ^declaration

- its key, its period, its parent and its horizon;
- the kind of record that its planning commits: deliverables, work packages or tasks;
- the operations of its planning, drawn from the catalog of the [planning process](../processes/plannings.md), and the records that the review of its planning examines;
- the placement and the duration of its planning.

Two cycles may commit the same kind of record. Deliverables, work packages and tasks are each committed by at least one declared cycle.

Each cycle declares where its planning sits in its period, independently of any cool-down. When plannings of several cycles fall on one date, they are held from the longest cycle to the shortest. A cycle longer than the week reserves the duration of its planning in the week that holds the planning, as the decision on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md) states. That reserve is set aside before the shares are divided, as the budget of a preparation is. The reserve of the overhead per week covers the day plannings and the week planning. ^placement

## Default cycles

The default profile declares four cycles, from the longest to the shortest. ^default-cycles

| Cycle | Period | Records committed | Limit |
| --- | --- | --- | --- |
| Season | two rounds | deliverables | the cap `active_deliverables_max` and the feasibility test, by the [admission](../processes/plannings.md#^admission) |
| Round | `cycle_length`, whose last week is the cool-down | work packages with budgets, explorations with appetites | the amount of each bucket of the outer side, by the [fit of a round](../processes/capacity-allocation.md#^round-fit) |
| Week | one week | tasks | the [plannable capacity](availability.md#^plannable-capacity) of the week, divided among the buckets |
| Day | one day | the tasks admitted into the week | the [test of urgency](../processes/plannings.md#^urgency-test) |

- **Round.** The **round** is the default cycle of four to six weeks, formerly called the cycle. The parameter `cycle_length` counts its weeks. The boundaries of a round follow the dates of the [party to whom the agent is accountable](external-party.md#^accountable-party) when there is one, and the cadence of the agent otherwise. In the records written before 2026-11-19, "cycle" names the round, such as a work package "finished within one cycle". ^round
- **Season.** The **season** is the default cycle that admits the deliverables, formerly called the strategic level.
- **Marks of the day.** The operation *focus* of the day planning chooses a main task and other marks among the committed tasks, at most `daily_marks` in all. The marks order the work, and no mark is a commitment.

## Cool-down

A **cool-down** is one span at the end of the period of a cycle, served by the reserves placed there. Each such reserve keeps the form of a [bucket](bucket.md#^form) and adds only its placement. Any cycle may hold a cool-down, and the last week of a round is its cool-down by default. ^cool-down

- **Use.** A cool-down serves three kinds of work: the work on debt, such as the register of debt of the tools; the work on assets; and the overhead.
- **Overrun.** A cool-down absorbs overrun. Every work package under a budget may draw on the cool-down of its cycle when it overruns. An exploration never draws on it, since an exploration stops at its [appetite](appetite.md).
- **Capacity of the round.** The amounts of the buckets on types of deliverable are computed on the round less its cool-down, as the decision on the [fit of work to capacity](../../adr/fit-of-work-to-capacity.md) states.

## Blocks and request windows

The operation *distribute* of a planning places the work in time, in blocks, request windows and appointments.

- **Block.** A block is a contiguous span of a day, of length `block_length`, in place of many short spans, as the decision on [day theming](../../adr/day-theming.md) records. A block is labelled with one [bucket](bucket.md#^sides) of the outer side or with the overhead, or is left general. The length of a block remains open among the amendments of the distribution policy. An appointment has the length fixed by its party, and its preparation draws on a reserve of the duration `preparation` stated on the appointment, as the [allocation of capacity](../processes/capacity-allocation.md#^preparation) states. When the [availability](availability.md#^slots) is fragmented, blocks become slots of the available length. Inside a block, the next task follows the [selection inside a block](../processes/capacity-allocation.md#^block-selection). ^block
- **Request window.** A request window is a short span placed between two blocks. The request window holds the [reserve that serves requests](bucket.md#^reserves). In a request window, the requests of others are served, and the short tasks that [hand off](../processes/task-selection.md#^hand-off-key) to a party or to a member are done, from any bucket. ^window

The common policy of the plannings and the catalog of operations are stated in the [planning process](../processes/plannings.md).

## Open questions

The decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) leaves open the questions below on the cycles:

- the names of the fields of a declaration, and the file that holds the declarations, the domain profile or the agent settings;
- whether two cycles may share a parent, and whether the periods of a child must start with the period of its parent;
- whether a cycle may commit no kind of record, and the check of the declarations that leave a kind of record uncommitted;
- the default horizon of each cycle, such as a horizon equal to the period, and the horizon of the season;
- whether the cadence of a planning is the period of its cycle or the rule of recurrence of its task of the overhead;
- the form in which a cycle states the placement of its planning, and the field by which a reserve is placed in a cool-down;
- how an overrun drawn on a cool-down counts against the reserves placed there;
- the renames of `cycle_length` and of the other parameters that bear the former name of the round;
- the expiry of the commitments of two cycles that commit the same record.
