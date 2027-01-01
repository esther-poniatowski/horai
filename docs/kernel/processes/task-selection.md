---
tags:
  - theory
index: "[Processes](docs/kernel/processes/_index.md)"
aliases:
  - Selection of the next task
  - Selection rule
  - Readiness of a task
  - Urgency of a task
---
# Selection of the next task

> [!QUESTION] Goal: given the plan of the week, by which rule does the next task follow?

The current [block](../objects/cycle.md#^block) fixes the bucket from which the next task comes. A task falls in a bucket of the outer side by its [target output](../objects/output.md#^target-output), and in a bucket of the inner side by the [effect](../objects/activity.md#^effect) of its activity. A block labelled with one bucket serves that bucket, and a block that serves several buckets chooses one by their cover, in the [five steps](capacity-allocation.md#^block-selection) of the distribution policy. The selection therefore never compares tasks of different buckets, with two exceptions:

- a [request window](../objects/cycle.md#^window) serves the requests, and also offers the tasks whose request is not sent yet, as the key of the hand-off below states;
- while a work package is marked non-negotiable, every block and request window serves it, except the blocks of the appointments.

**Readiness.** The selection reads the readiness of every task, assigned to the user or to a member, and the waits on [members](../objects/member.md). `tracking` computes the readiness and the [waiting](../../adr/tracking-and-planning.md#^waiting), as the decision on [tracking and planning](../../adr/tracking-and-planning.md#^computed-owner) states. A task is ready once the entries of its own `depends_on` and of the `depends_on` of its work package are completed. A task that states a [`ready_from`](../objects/deadline.md#^ready-date) is ready only from that day. A work package, a task, a one-shot deliverable or an endeavor record counts as completed once it is completed or dropped, the sending task of a request included. A standing output counts as completed once its events include `released`. The rule on [completion for the dependents](../../adr/tracking-and-planning.md#^dependents) states both cases. A task that needs an awaited response depends on the [wait](../objects/external-party.md#^waiting) of that response, by `depends_on: [{'on': {id: <identifier of the wait>}}]`. A wait counts as done once it records `received_on`, by the rule on the [completion of a wait](../../adr/tracking-and-planning.md#^wait-done). A task of a member may thus wait on an act of the user, and a task of the user on a delivery of a member. Members have no capacity, so their tasks enter the order of the work and never the allocation of time, as the decision on [members and delegation](../../adr/members-and-delegation.md) states. ^readiness

**Selection rule.** The candidates are the ready open tasks committed for the week, of the bucket of the current block, which are not [waiting](../objects/external-party.md#^waiting). A dropped task is closed, and releases the tasks that depend on it. A task that opens a request is offered until the request is sent, waits until its wait records the response or the delivery in `received_on`, and is then offered again to process it. A question task whose time spent has reached its budget is held until the agent renews the budget or closes the task. The work package of a candidate, when it has one, must have no open dependency and no consumed budget, since continuation without a [checkpoint](../objects/appetite.md#^checkpoint) decision is excluded. While an open work package is marked [non-negotiable](../foundations/commitments.md#^c-non-negotiable), the candidates are the open tasks of that work package, whatever the bucket of the current block, or the marked task alone. A mark left on a closed work package or a completed task is ignored, and `check` reports it. The tasks of the marked work package enter the week as a [lateral entry](plannings.md#^lateral-entries). The waiting tasks, and the tasks of a work package whose budget is consumed, remain excluded. ^non-negotiable-key

The rule first chooses a work package, then a task within it, by four keys. The keys order a work package that states a question as any other. The loose tasks of the bucket are placed before or after the work packages, as the order of loose tasks below states. Each key orders only the work packages left tied by the keys before it. A key that the settings do not supply is skipped. ^selection-rule

1. **Deadline.** A work package under a deadline whose [buffer is running ahead](../objects/deadline.md#^buffer-consumption) comes first. A work package derives the earliest deadline of its tasks, by the [placement of a deadline](../objects/deadline.md#^deadline-placement).
2. **Hand-off.** A work package comes next when it holds a candidate task that hands work off to another performer. Two kinds of act of the user hand off work:
   - an act that starts the latency of an [external party](../objects/external-party.md), such as a request, a brief or a submission for review;
   - an act that makes a task of a member ready, such as the brief of a delegated task, or the answer to a question on which the task of the member depends.

   Within its work package, a task that hands off leads among the tasks whose predecessors in the local order are completed. The latency of the party, or the work of the member, then runs in parallel with the work of the user. Such a task, whose request is not sent yet, may be done in the next request window, without waiting for a block of its bucket. ^hand-off-key
3. **Unblocking.** Where a [graph of work packages](../objects/dependency.md#^graph-uses) exists, the work package with the largest successor work comes next. A work package outside the graph has a successor work of zero.
4. **Worth.** Among the remaining work packages, the order is by decreasing $\gamma / w$, the cost of delay over the remaining work, under a cardinal [worth](../objects/value.md). Under an ordinal worth, the order is by the rank set at the planning of the cycle that commits the work packages, the round planning by default. ^valuation-key

Within the chosen work package, a task is taken only once its predecessors are completed or dropped, wherever they lie. Among the tasks that this order leaves free, the quadrant of importance and [urgency](#^urgency) decides: important and urgent first, then important, then urgent, then the others. A task is important at the levels `highest` and `high`. Within one quadrant, the higher importance comes first, then the higher level of risk. Two further keys order the tasks within the bucket chosen by the cover:

- **Complexity.** During the hours of high energy, the tasks of high complexity are offered first; outside those hours, they are offered after all the others. The complexity of a task is its own, or else that of its activity. The complexity orders the tasks within the bucket and does not override the cover.
- **Continuity.** Between tasks of equal rank, the task of the work package served last in the block comes first, so that the agent switches less.

**Urgency.** A task becomes urgent once its `scheduled_for` is reached, or once its [latest start](../objects/deadline.md#^retroplanning) is reached. The command `check` reports a task whose `scheduled_for` falls after its latest start, as the decision on [dates and urgency](../../adr/dates-and-urgency.md) states. ^urgency

The choices that these keys do not settle are left to the agent, who weighs the energy available and the momentum of the work.

**Order of loose tasks.** Within a block, a [loose task](../objects/work-hierarchy.md) that is important and urgent precedes the work packages of the block. The other loose tasks follow the ranked work packages, in the order of their quadrant and of their importance, as the decision on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md) states.

## Open questions

- The order of the keys within a bucket is one of the amendments that the decision on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md) leaves open.
- An optional limit bounds the deliveries of members that await an evaluation; its effect on the selection remains open, as the decision on [members and delegation](../../adr/members-and-delegation.md) states.
- The questions that the decision on [wait records](../../adr/wait-records.md) leaves open on readiness are listed in the note on the [external party](../objects/external-party.md#^waiting).
- The class of service of a task, in the sense of Kanban, is computed from its fields. The test that assigns the class and the rule that reads it remain open, as the decision on [classes of service](../../adr/classes-of-service.md) states.

## Grounds of the keys

- **Worth at the work package.** Completing one task of a work package stops no cost of delay, so the ratio is applied to work packages, with their remaining work as the duration. Applied to tasks, it would interleave the tasks of several work packages and delay the completion of each.
- **The ratio is a heuristic here.** For one agent, jobs of known durations, linear costs of delay and no precedence, the order of decreasing $\gamma_j / d_j$ minimizes the total cost of delay, as the note on the [cost of delay](../../references/cost-of-delay.md) states. With precedence the problem is hard, and with estimated durations the guarantee is lost. The composition of the keys is therefore a stated heuristic, not an optimum.
- **An important and urgent loose task comes first.** Placed after the work packages, it would need the non-negotiable mark to pass before them.
- **Risk first within a quadrant.** Among comparable tasks, the riskier is done first, by the level of risk that the task states, so that a failure occurs while most of the budget remains.
- **Importance stated by the user, within one parent only.** The quadrant orders the tasks of one parent, after the matrix of Eisenhower, as the decision on [distributed records](../../adr/distributed-records.md) records. The quadrant also orders the loose tasks of one block, which have no work package. Across work packages, the keys above compose urgency and importance.
- **Questions follow the same keys.** When a work package that states a question lies under a deadline or awaits a party, the keys of the deadline and of the hand-off handle it. The last key uses the rank, set by the agent from the information expected from the answer to each question.
- **Priority is an output.** The rule replaces the priority assigned by the agent, as the [commitment states](../objects/commitment-state.md) state.
