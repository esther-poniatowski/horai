---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Availability
  - Capacity of the agent
  - Plannable capacity
---
# Availability

> [!QUESTION] Goal: how much time does the agent have, how predictably, and in which spans, so that capacity is not assumed constant and contiguous?

The **availability** of the agent describes its working time by four features. The energy hours follow the agent, and the [agent settings](../../specification/agent-settings-record.md) state them, as the decision on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md) states. The other features follow the situation of the agent, and the [typical week record](../../specification/typical-week-record.md) states them. The logs estimate the amount. ^availability

| Feature | Statement | Effect |
| --- | --- | --- |
| Amount | the weekly capacity, as a distribution: its median and a low quantile | the feasibility test uses the low quantile |
| Predictability | whether the time of next week is known at the week planning | an unpredictable week is planned on its low quantile |
| Minimum block | the shortest contiguous span of time that the agent can usually count on | bounds the length of a [block](cycle.md#^block) |
| Energy hours | the hours of high energy, at which demanding work succeeds, for every day or per weekday | places the blocks of high complexity, and orders the tasks within a bucket during those hours |

## Plannable capacity

The **plannable capacity** of a week is the available time less the appointments and less the reserves. The appointments are the times fixed by others: the recurring appointments, the appointments without a fixed slot, listed as unplaced in the typical week, and the appointments of one date. The reserves are the amounts of the [buckets](bucket.md#^form) stated as durations, and the budgets of the preparations whose tasks are committed in the week, as the [allocation of capacity](../processes/capacity-allocation.md#^preparation) states. The shares of the buckets divide the plannable capacity, and not the whole time. The plannable capacity of an iteration of a cycle longer than the week, such as the round, is that of its weeks, less the reserves stated per that cycle. ^plannable-capacity

## Fragmented time

When the minimum block is shorter than `block_length`, blocks are replaced by **slots**: spans of the available length, each labelled as a [block](cycle.md#^block) is. Work that needs a long span, such as a proof or a draft, is scheduled in the rare long spans first. ^slots

> [!NOTE]
> Fragmented availability raises the cost of each switch. The method does not remove that cost: it states it, so that the allocation is set on the time that is usable and not on the nominal time.
