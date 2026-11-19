---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Bucket
  - Outer side
  - Inner side
  - Reserve
  - Bound of a bucket
---
# Bucket

> [!QUESTION] Goal: which object receives a part of the time of the agent, and which properties does it state?

A **bucket** is a named amount of time. The decision on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md) states its rules, and the [allocation of capacity](../processes/capacity-allocation.md) applies them. ^bucket

## Attachment

A bucket is named by its key under `buckets` in the agent settings. Its field `attaches_to` names its object, one of four. ^sides

- **Outer side.** On the outer side, a bucket attaches to a set of types of [final output](output.md#^final-output), such as articles, or tools.
- **Inner side.** On the inner side, a bucket attaches to a set of tasks filtered by their [task class](activity.md#^task-class), their activity and the output type produced, such as maintenance.
- **Overhead.** A bucket may attach to the [overhead](work-hierarchy.md#^levels).
- **No category.** The reserve that serves requests attaches to no category.

The buckets of the outer side receive shares, and the buckets of the inner side receive floors and ceilings, as the process of [allocation](../processes/capacity-allocation.md) states for the two sides. The tasks without a final output are served only by a reserve.

## Form

A bucket states its `mode`, a share or a reserve, its `bound`, its `amount` and its field `per`, which names the cycle whose iteration bounds the amount, as the [form of a bucket](../processes/capacity-allocation.md#^bucket-form) tabulates. ^form

- **Reserve.** A **reserve** is any amount stated as a duration, set aside before the shares divide the [plannable capacity](availability.md#^plannable-capacity). The reserve of the overhead and the reserve that serves requests differ from the others. The budget of a preparation is reserved in the same way, in the weeks in which its tasks are committed, as the [allocation of capacity](../processes/capacity-allocation.md#^preparation) states. ^reserves
- **Bound.** The bound `at_least` makes a floor, `exact` fixes an amount, and `at_most` makes a ceiling. The bound also decides at which [adjustment](deadline.md#^adjustment-order) an imposed deadline may borrow the time of the bucket. ^bound

## Policies

The **allocation** policy fixes the amount of each bucket. The **distribution** policy places that amount in the [blocks](cycle.md#^block) and the [request windows](cycle.md#^window) of the calendar. A bucket states no property beside its attachment and its form. The speed at which the agent answers a party is the response mode of that party, stated in the [file of the parties](external-party.md#^party). ^policies

The questions left open on buckets, such as the categories that receive a lower bound, are listed in the [allocation of capacity](../processes/capacity-allocation.md).
