---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Value
  - Cost of delay
  - Valuation
  - Worth
  - Worth per hour
---
# Value

> [!QUESTION] Goal: how is the worth of a result stated, when can it be stated in a unit, and what does a cost of delay measure?

## Two scales

The worth of a result is stated on one of two scales. The agent settings declare the scale in `worth: {scale}`, as the decisions on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md) and on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md) state. Worth is stated at the [work package](work-package.md), the smallest unit whose completion delivers it. ^scales

| Scale | Statement | Use |
| --- | --- | --- |
| Ordinal worth (`scale: ordinal`) | a **rank** of each committed work package within its bucket, in its field `rank`, set at the planning of the cycle that commits the work packages, the round planning by default | the last key of the [selection rule](../processes/task-selection.md#^valuation-key) |
| Cardinal worth (`scale: cardinal`) | amounts in a unit, such as a currency, named by the settings in the field `unit` | the three quantities below |

## Quantities

Under a cardinal worth, three quantities are stated: a work package states the first two, and the settings state the third. ^quantities

- **Marginal value** $V$: the worth that the completion of the work package adds to its deliverable. For a work package without which the deliverable is worthless, $V$ is the value of the deliverable less the remaining cost of its other work packages.
- **Cost of delay** $\gamma$: the value lost per unit of time while the work package is not completed. For a `hard` [deadline](deadline.md), the loss is a step at the date instead of a rate.
- **Worth per hour** $\kappa$: the worth of one hour of the time of the agent, in the unit of the settings. The worth per hour is authored in the field `worth_per_hour`, and may be revised at each iteration of the cycle that commits the work packages, the round by default. The worth per hour may also rise as a resource is exhausted, as the shadow price of time does when funds run out.

## Uses

- **Ordering.** Within one bucket, work packages are ordered by the ratio of $\gamma$ to their remaining work, as the [selection rule](../processes/task-selection.md#^valuation-key) states. Then, the tasks are ordered within the chosen work package.
- **Termination.** At a checkpoint, the expected worth of one more interval is compared with its expected cost, as the [drop by value](../processes/uncertainty-control.md#^drop-by-value) states.
- **Make or obtain.** For [tooling](../processes/tooling.md), the cost of building a tool is compared with the cost of obtaining it from outside.

## Limits

- **Worth never reduces a floor or the reserve that serves requests,** by the ninth [commitment](../foundations/commitments.md#^c-valuation). The work of deferred payoff, such as capability building, has a cost of delay that is real and cannot be observed in time, so a comparison in a unit would starve it. Between [buckets](bucket.md#^bound) that bear no floor, a comparison of cardinal worths may inform a recorded decision at the planning of the cycle that commits endeavors, the season planning by default.
- **A quantity is an authored judgment.** Each value is stated by the agent with its basis, and its precision is that of the basis.
