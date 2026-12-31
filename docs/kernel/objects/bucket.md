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
  - Cap of a bucket
  - Band on maintaining work
  - Planned maintaining work
  - Unplanned maintaining work
  - Reserve for repairs
---
# Bucket

> [!QUESTION] Goal: which object receives a part of the time of the agent, and which properties does it state?

A **bucket** is a named amount of time. The decision on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md) states its rules, and the [allocation of capacity](../processes/capacity-allocation.md) applies them. ^bucket

## Attachment

A bucket is named by its key under `buckets` in the agent settings. Its field `attaches_to` names its object, one of four, as the decision on [allocation by target output and effect](../../adr/allocation-by-target-output-and-effect.md) states. A key states which object the bucket attaches to: a role, a set of types of asset or an effect. Therefore, a role, a type of asset and an effect may share a name. ^sides

- **Outer side.** On the outer side, a bucket attaches to the deliverables of one role, written `{deliverables_of: researcher}`, or to a set of types of asset, written `{asset_types: [tool, workspace]}`, and receives a share. The outer side divides the time along the [target output](output.md#^target-output) of the work.
- **Inner side.** On the inner side, a bucket attaches to an [effect](activity.md#^effect), written `{effect: maintains}` or `{effect: improves}`, and receives a floor or a ceiling. The inner side bounds the time along the effect of the work.
- **Overhead.** A bucket may attach to the [overhead](work-hierarchy.md#^levels), written `overhead`, and receives a reserve.
- **No category.** The reserve that serves requests and the [reserve for repairs](#^maintenance-band) attach to no category, written `attaches_to: none`, since the category of their work is unknown when their time is set aside.

A bucket of the inner side without `within` bounds the hours of its effect over the plannable time. A bucket of the inner side may name one bucket of the outer side in `within`. In that case, its amount bounds the share of its effect among the hours logged in that bucket. For example, at least 20 % of the hours of the deliverables of the researcher are spent maintaining. The buckets of the outer side are disjoint, so that no hour counts twice on that side. The buckets of the inner side that name no bucket in `within` are disjoint. When a bucket names a bucket of the outer side in `within`, it may overlap another bucket of the inner side on the same effect. For example, two floors count the maintaining hours of the researcher. One floor bounds maintaining work over the plannable time, and the other bounds maintaining work within the bucket of the researcher. ^within

The [workstreams](activity.md#^workstream) are the cells of the grid formed by the two sides, and no bucket attaches to them. The tasks without a target output are served only by a reserve.

Two kinds of bucket are retired:

- a bucket of the outer side on a set of deliverable types, such as slides: its hours are stranded in an iteration without talks;
- a filter of the inner side on an activity or on the type produced, such as a floor on reading: the reading for an article meets that floor.

## Form

A bucket states its `mode`, its `bound`, its `amount` and its field `per`, as the [form of a bucket](../processes/capacity-allocation.md#^bucket-form) tabulates. The mode `share` states a fraction of the plannable time, and the mode `reserve` a duration. The field `per` names the cycle whose iteration bounds the amount. ^form

- **Reserve.** A **reserve** is any amount stated as a duration, set aside before the shares divide the [plannable capacity](availability.md#^plannable-capacity). The reserve of the overhead and the reserve that serves requests differ from the others. The budget of a preparation is reserved in the same way, in the weeks in which its tasks are committed, as the [allocation of capacity](../processes/capacity-allocation.md#^preparation) states. ^reserves
- **Bound.** The bound `at_least` makes a floor, `exact` fixes an amount, and `at_most` makes a ceiling. The bound also decides at which [adjustment](deadline.md#^adjustment-order) an imposed deadline may borrow the time of the bucket. ^bound

## Policies

The **allocation** policy fixes the amount of each bucket. The **distribution** policy places that amount in the [blocks](cycle.md#^block) and the [request windows](cycle.md#^window) of the calendar. A bucket states no property beside its attachment, its form and, on the outer side, its cap. The speed at which the agent answers a party is the response mode of that party, stated in the [file of the parties](external-party.md#^party). ^policies

## Cap

A bucket of the outer side may state `active_max`, the number of its [endeavors](milestone.md#^endeavor) that may be active at once. The field is optional and has no default. The cap counts only endeavors: the one-shot deliverables and the endeavor records whose last event is `committed` or `started`, by their [events](milestone.md#^computed-status). The standing outputs take no place, as the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) states. ^cap

- **Bucket of an endeavor record.** An endeavor record counts under the bucket of the outer side that holds the standing output named in its `serves`, since its hours are charged to that output and the outer side divides the time along the target output.
- **Shared place.** A derived deliverable shares the place of its source while its source is active, and takes its own place otherwise. A deliverable derived from a standing deliverable always takes its own place, since its source holds none.
- **Change.** Two plannings may change the cap:
  - the planning of the cycle that commits endeavors, the season by default;
  - the planning of the cycle that allocates on the outer side, the round by default.
- **Commitment.** The cap bounds the [commitment of endeavors](../processes/plannings.md#^endeavor-commitment), and not the hours of the bucket. The rule of commitment also states the order of the candidates when they outnumber the free places.

The global cap `active_deliverables_max` is retired by the decision on [allocation by target output and effect](../../adr/allocation-by-target-output-and-effect.md).

## Band on maintaining work

Maintaining work is classified by its **service**, by whether its issue is a [fault or a weakness](activity.md#^fault-and-weakness), and by the [trigger](activity.md#^trigger) of its task. The allocation reads only the service, and the other two classifications are stated with the activities. The rules are stated in the decision on [allocation by target output and effect](../../adr/allocation-by-target-output-and-effect.md). ^maintenance-band

- **Planned maintaining work.** Maintaining work is planned when a planning commits it before its iteration. Planned maintaining work is bounded by a **band**: a floor and a ceiling on `{effect: maintains}`, optionally `within` a bucket of the outer side. The band includes the deferred fixes.
- **Unplanned maintaining work.** Maintaining work is unplanned when it enters a plan laterally because it cannot wait, such as an urgent repair. Unplanned maintaining work draws on the **reserve for repairs**, a reserve of its own beside the [reserve that serves requests](#^reserves). The reserve for repairs is sized from the logged load of the repairs.
- **Sources of a floor.** The floor on maintaining work draws its tasks from four sources of planned work:
  - the recurring tasks;
  - the open entries of the [register of debt](activity.md#^fault-and-weakness);
  - the maintaining tasks created when an indicator of a [standard](role-and-aim.md#^standard) crosses its [alert](role-and-aim.md#^alert);
  - the deferred fixes.
- **Check of the settings.** The check of the settings warns when a floor on maintaining work covers none of the four sources, since only work invented for such a floor could meet it.
- **No default amount.** The floor on maintaining work has no default amount, since a floor suits only planned demand that exists. Each profile proposes its own value.
- **Check of the floors.** The planning of the cycle that allocates on the outer side warns when the work available cannot meet a floor, by the [check of the floors](../processes/capacity-allocation.md#^floor-check).

## Open questions

The questions left open on buckets, such as the categories that receive a lower bound, are listed in the [allocation of capacity](../processes/capacity-allocation.md).
