---
tags:
  - theory
index: "[Foundations](docs/kernel/foundations/_index.md)"
aliases:
  - Commitments of the method
---
# Commitments of the method

> [!QUESTION] Goal: from which commitments do the rules of the method follow?

1. **Commitment is separate from inventory.** A task is recorded without any promise, and enters a plan only by a planning of a stated [cycle](../objects/cycle.md). ^c-inventory
2. **Capacity precedes tasks.** Capacity is divided among [buckets](../objects/bucket.md) before any task is selected, so that the amount of a bucket never depends on the urgency of its tasks. Two exceptions are admitted: the recorded adjustment that an imposed deadline requires, in its [fixed order](../objects/deadline.md#^adjustment-order), and the period of a non-negotiable unit of work, under the eleventh commitment. ^c-capacity
3. **Time is fixed and scope varies, where variance is high or the date is imposed.** Exploratory work receives a budget fixed in advance, and work under an imposed deadline receives its date from outside. In both cases the scope adjusts. Routine work is estimated. ^c-fixed-time
4. **Work on means is pulled by results.** A means is built because a named result consumes its output, and to the extent that this result requires. ^c-pull
5. **Planning depends on the phase.** A plan states work packages with their outputs, and their graph, only where the structure of the work is known. Exploration is planned by questions, in explorations and in question tasks, and judged by the information gained. ^c-phase
6. **Logs revise estimates, and decisions revise policies.** Every number is a [parameter](parameters.md). An estimate is revised from the records of the agent, and a policy only by a recorded decision. ^c-logs
7. **Arrivals are bounded by a reserve.** Unplanned requests are served from the reserve that serves requests, in request windows of their own, and do not displace the planned work at the moment of their arrival. A request of the response mode `immediate` is the single exception: its interruptions are logged and counted in the load. ^c-reserve
8. **Only the acts of the agent are scheduled.** An external party is never scheduled, including a party to which the agent delegates. A [member](../objects/member.md) is not scheduled either: its tasks enter the order of the work and never the allocation of time. A plan states the request, the follow-up, the review and the fallback, which are acts of the agent. ^c-own-acts
9. **Worth never reduces a floor or the reserve that serves requests.** A cardinal worth orders work packages within a bucket, and may inform a recorded trade-off between buckets without a floor at the planning of the cycle that admits the deliverables, the season planning by default. A cardinal worth never reduces a floor or the reserve that serves requests, since the payoff of the work that they protect is real and has no observable price. ^c-valuation
10. **The method is bounded by its own budget.** The method is installed as its [minimal core](core-and-options.md#^core), and an option is turned on only when its modulator is present or a decision lacked it. ^c-core
11. **One unit of work may claim all the capacity.** The agent may mark one unit of work, a work package or a task, as **non-negotiable** when its completion outweighs all other work. A submission due in two days is an example. At most one unit bears the mark at a time. Until the unit is completed or the mark is removed, every block, floor and request window serves it, and only an explicit decision of the agent may stop it or reduce its scope. The appointments and the requests of the response mode `immediate` keep their time, since a party relies on them. ^c-non-negotiable

> [!NOTE]
> Commitments 3 and 5 were revised after the first review, as the decisions on [variance classes](../../adr/variance-classes.md) and on [phase-dependent planning](../../adr/phase-dependent-planning.md) record. Commitments 7 to 9 were added with the [extensions of the kernel](../../adr/kernel-extensions.md). Commitments 2, 6 and 9 were narrowed, and commitment 10 added, after the second review, as the decisions on [policies and estimates](../../adr/policies-and-estimates.md) and on the [minimal core](../../adr/minimal-core.md) record. Commitment 11 was added at the ratification, as the decision on the [ratified commitments](../../adr/ratified-commitments.md) records. The decision on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md) replaced the streams of commitments 2 and 9 by buckets. The decision on [members and delegation](../../adr/members-and-delegation.md) extended commitment 8 to the members.
