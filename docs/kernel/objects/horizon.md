---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Planning horizon
  - Cycle
  - Cool-down
  - Block
  - Window
  - Request window
---
# Planning horizon

> [!QUESTION] Goal: at which time scales are plans stated, and which object does each scale plan?

A **planning horizon** is a time scale at which a plan is stated and reviewed. Five planning horizons are nested. Their lengths are parameters, whose place among the settings remains open, as the decision on [settings, profiles and records](../../adr/settings-and-profiles.md) states. ^planning-horizons

| Planning horizon | Object planned | Limit |
| --- | --- | --- |
| Strategic | the active deliverables, their phases and deadlines | `active_deliverables_max` |
| Cycle | work packages with budgets, explorations with appetites | the amount of each bucket of the outer side, by the [fit of a cycle](../processes/capacity-allocation.md#^cycle-fit) |
| Week | committed tasks, blocks, request windows, appointments | tasks drawn from the cycle, or entered laterally |
| Day | one main task, and the other marks | `daily_marks` |
| Block | one contiguous span of a day, with its label | the [selection inside a block](../processes/capacity-allocation.md#^block-selection) |

- **Cycle.** A cycle spans `cycle_length` and ends with a **cool-down**. The cool-down receives the register of debt of the tools, the maintenance, the strategic planning when its rule of recurrence brings it back, and the shaping of the next cycle. The amounts of the buckets on types of deliverable are computed on the cycle less its cool-down, whose capacity serves the work on assets and the overhead. Its boundaries follow the dates of the [party to whom the agent is accountable](external-party.md#^accountable-party) when there is one, and the cadence of the agent otherwise. ^cycle
- **Block.** A block is a contiguous span of a day, of length `block_length`, in place of many short spans, as the decision on [day theming](../../adr/day-theming.md) records. A block is labelled with one [bucket](bucket.md#^sides) of the outer side or with the overhead, or is left general. The length of a block remains open among the amendments of the distribution policy. An appointment has the length fixed by its party, and its preparation draws on a reserve of the duration `preparation` stated on the appointment, as the [allocation of capacity](../processes/capacity-allocation.md#^preparation) states. When the [availability](availability.md#^slots) is fragmented, blocks become slots of the available length. ^block
- **Request window.** A request window is a short span placed between two blocks. The request window holds the [reserve that serves requests](bucket.md#^reserves). In a request window, the requests of others are served, and the short tasks that [hand off](../processes/task-selection.md#^hand-off-key) to a party or to a member are done, from any bucket. ^window

The acts that link the planning horizons are stated in the [planning process](../processes/planning-horizons.md).
