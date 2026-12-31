---
tags:
  - theory
index: "[Foundations](docs/kernel/foundations/_index.md)"
aliases:
  - Dimensions
  - Dimensions of the problem
---
# Dimensions

> [!QUESTION] Goal: along which dimensions are the problem and its solution structured, and which values does each dimension admit?

Each dimension is represented by one or two objects of the kernel. The domain profile and the agent settings name or select the values of each dimension, and never add a dimension. ^dimensions

## Dimensions of the work

| Dimension | What varies | Values in the kernel | Object | Related frameworks |
| --- | --- | --- | --- | --- |
| Role | the mission evaluated by a party through the deliverables required of the agent | the roles of the agent settings, `roles: {<id>: {missions, evaluated_by, delivers, served_by}}`, each listing the types of deliverable that it delivers and the types of asset that serve it | [role and aim](../objects/role-and-aim.md) | [PRINCE2](../../references/prince2.md) |
| Output class | the purpose of an output in the production of the agent: yielded to a party, used inside another output, kept for the future work of the agent, charged to the overhead, or consumed from outside | deliverable · intermediate output · asset · management output · external resource | [output](../objects/output.md) | [IDEF0](../../references/idef0.md) |
| Nature of an output | the form of the criteria on the output: an attainment by indicators at a level, an artifact also by stated conditions | `artifact` · `attainment` | [output](../objects/output.md#^nature) | [intellectual capital](../../references/intellectual-capital.md) |
| Flow and stock | whether an output completes, so that its endeavors are counted over a period as a flow, or stands, so that it is measured at a date as a stock; read through `completes` for a deliverable, every asset standing | one-shot · standing | [output](../objects/output.md#^flow-and-stock) | [Flow Framework](../../references/flow-framework.md) |
| Effect | whether the activity of a task retains an existing output at its standard or restores it there, or creates the output or adds to its standard | `maintains` · `improves` | [activity](../objects/activity.md#^effect) | [Flow Framework](../../references/flow-framework.md) |
| Nature of an issue | whether an issue makes its output fail its standard now, the standard including the implied function that the output performs its uses as delivered | fault · weakness | [activity](../objects/activity.md) | [types of maintenance](../../references/maintenance-types.md) |
| Trigger | the event by which the agent learned of the issue that a maintaining task answers | `schedule` · `condition` · `debt` · `fault` | [activity](../objects/activity.md) | [types of maintenance](../../references/maintenance-types.md) |
| Service of maintaining work | whether a planning commits the maintaining work before its iteration, or the work enters laterally because it cannot wait | planned · unplanned | [bucket](../objects/bucket.md) | [types of maintenance](../../references/maintenance-types.md) |
| Workstream | the relation of the work of a task to the capacity of the agent, read on the output class of its [target output](../objects/output.md#^target-output) and on its effect | production · maintenance · capability building · overhead · none | [activity](../objects/activity.md#^workstream) | [Flow Framework](../../references/flow-framework.md) |
| Level | the grain of a result | role or capital · type of output · standing output, a standing deliverable or an asset · [endeavor](../objects/milestone.md#^endeavor): one-shot deliverable or endeavor record · milestone · work package · task; the overhead is a root beside the roles and the capital; an aim stands outside the levels | [hierarchy of work](../objects/work-hierarchy.md), [milestone](../objects/milestone.md#^milestone) | work breakdown |
| Predictability | the uncertainty of the route to a milestone, and the variance of the duration of the work that reaches it | routine · exploratory | [appetite](../objects/appetite.md) | [reference classes](../../references/duration-distributions.md) |
| Commensurability | whether worths can be compared in a unit | ordinal · cardinal | [value](../objects/value.md) | [cost of delay](../../references/cost-of-delay.md) |

## Dimensions of the agent and of its relations

| Dimension | What varies | Values in the kernel | Object |
| --- | --- | --- | --- |
| Availability | the amount, the predictability and the contiguity of the time of the agent | a distribution of weekly capacity, a minimum block, the energy hours | [availability](../objects/availability.md) |
| Locus of action | who performs the next act | the agent · a member · an external party | [member](../objects/member.md), [external party](../objects/external-party.md) |
| Authority | what the agent can ask of others | none · delegation to a member · the relation `delegates` to a party | [member](../objects/member.md), the relation [`delegates`](../objects/external-party.md#^relations) |
| Accountability | to whom the agent answers | none · one party · several parties | [party to whom the agent is accountable](../objects/external-party.md#^accountable-party) |
| Origin of a commitment | who fixes a promise of result and its date | chosen · imposed · request | [commitment state](../objects/commitment-state.md), [deadline](../objects/deadline.md) |
| Response mode | how fast the agent answers a kind of request of a party | `immediate` · `windowed` · `scheduled`, stated optionally per party | [external party](../objects/external-party.md), [reactive work](../processes/reactive-work.md) |
| Origin of capacity | who fixes the use of a span of time | the agent · a party, which fixes, buys or rosters it | [appointment](../objects/availability.md#^plannable-capacity) |
| Time scale | the cycle at which a plan is redone, and the span in which work is placed within a day | the declared cycles, by default season · round · week · day; the block within a day | [cycle](../objects/cycle.md), [block](../objects/cycle.md#^block) |

## Independence of the dimensions

- **The role and the workstream are distinct.** A deliverable is charged to the role that delivers its type, or to the role named in its `role` when several roles deliver that type, whereas the capital and the overhead are roots beside the roles, as the decision on [stores of actions and the life of a task](../../adr/stores-of-actions-and-task-life.md) states. Therefore, the hours of capability building and of the overhead count under no role, and the hours of maintenance count under a role only when they maintain a deliverable.
- **The activity does not decide the workstream.** One activity serves deliverables and assets, so the workstream belongs to the task, as the decision on [workstreams and effect](../../adr/workstreams-and-effect.md) states. *Example*: drawing a figure of an article is production, and drawing a figure of the documentation of a library, an asset, is capability building.
- **The workstream is derived.** The workstream of a task is read from the output class of its target output and from its effect. Therefore, the workstreams are the cells of the grid of the [allocation](../../adr/allocation-by-target-output-and-effect.md), and receive no time of their own.
- **The purpose and the nature of an output are independent.** The output class decides the charge, the side of the allocation and the workstream, and the nature decides the form of the criteria, as the decision on [outputs and capital](../../adr/outputs-and-capital.md) states. *Example*: an article is a deliverable and an artifact, a tool for the use of the agent is an asset and an artifact, and the competence of the agent is an asset and an attainment.
- **The completion and the nature of an output are independent.** All four combinations exist, as the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) states. *Example*: an article is a one-shot artifact, the platform of a team a standing artifact, and the network of contacts a standing attainment. The mastery of one domain is a bounded attainment: an endeavor on the competence of the agent, checked by indicators.
- **Preventive and corrective are labels of the report.** Preventive maintenance, done before a failure, and corrective maintenance, done after it, are derived from the trigger and from whether the issue is a fault or a weakness, as the decision on [workstreams and effect](../../adr/workstreams-and-effect.md) states. No rule of allocation reads these labels. The band on maintaining work bounds the planned work, and the reserve for repairs serves the unplanned work, as the decision on [allocation by target output and effect](../../adr/allocation-by-target-output-and-effect.md) states.
- **The phase is retired.** The rules read the uncertainty of the route to a milestone, and the predictability of a work package states that uncertainty, as the decision on [milestones and roadmaps](../../adr/milestones-and-roadmaps.md) states. Therefore, the phase of a deliverable, with the distinction between exploration and exploitation, is no dimension.
- **Level and time scale are distinct.** The level is the grain of a result, and the time scale is the cycle at which a plan is redone. A deliverable may take one week or several rounds, whereas each of its work packages is finished within one iteration of the cycle that commits it, the round by default.
- **The two origins are distinct.** An imposed commitment fixes a result and its date, and leaves the time of the work to the agent. An appointment fixes the time, and may fix no result.

## Rules that are not dimensions

A work package depends on an output, and not on the task that generates it. This rule is stated by the fourth [commitment](commitments.md#^c-pull) and by the note on [dependency](../objects/dependency.md#^artifact-dependency). Since the rule holds in every instance, it is not a dimension.
