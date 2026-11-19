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
| Role | the mission evaluated by a party through the deliverables required of the agent | the roles declared in the agent settings, each holding its aims | [role and aim](../objects/role-and-aim.md) | [PRINCE2](../../references/prince2.md) |
| Output class | the place of an output in the production of the agent: a final output, an output produced for one deliverable, or a resource from outside | deliverable · intermediate output · process asset · capability · management output · external resource | [output](../objects/output.md) | [IDEF0](../../references/idef0.md) |
| Task class | the relation of the work of a task to the capacity of the agent, read on its final output | production · maintenance · capability building · overhead · none | [activity](../objects/activity.md) | [strategic buckets](../../references/capacity-allocation-by-class.md) |
| Level | the grain of a result | role · aim · deliverable · work package · task; the asset and the overhead are roots beside the roles | [hierarchy of work](../objects/work-hierarchy.md) | work breakdown |
| Structural uncertainty | what is known of the ends and of the means | exploration · validation · delivery | [phase](../objects/phase.md) | [Cynefin, double diamond](../../references/problem-typologies.md) |
| Parametric uncertainty | the variance of a duration | routine · exploratory | [appetite](../objects/appetite.md) | [reference classes](../../references/duration-distributions.md) |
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

- **The role and the task class are distinct.** A deliverable names its role, whereas an asset and the overhead are roots beside the roles. Therefore, the hours of maintenance, of capability building and of the overhead count under no role, as the decision on [stores of actions and the life of a task](../../adr/stores-of-actions-and-task-life.md) states.
- **The activity does not decide the task class.** One activity serves deliverables and assets, so the task class belongs to the task, as the decision on [task classes and direction](../../adr/task-classes-and-direction.md) states. *Example*: fixing the script of an article is production, and fixing a library is maintenance.
- **The two uncertainties are independent.** The phase is borne by a deliverable, and the predictability by a work package: a delivery phase contains exploratory work packages, and conversely.
- **Level and time scale are distinct.** The level is the grain of a result, and the time scale is the cycle at which a plan is redone. A deliverable may take one week or several rounds, whereas each of its work packages is finished within one iteration of the cycle that commits it, the round by default.
- **The two origins are distinct.** An imposed commitment fixes a result and its date, and leaves the time of the work to the agent. An appointment fixes the time, and may fix no result.

## Rules that are not dimensions

A work package depends on an output, and not on the task that generates it. This rule is stated by the fourth [commitment](commitments.md#^c-pull) and by the note on [dependency](../objects/dependency.md#^artifact-dependency). Since the rule holds in every instance, it is not a dimension.
