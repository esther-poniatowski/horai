---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Tooling request
---
# Tooling request

> [!QUESTION] Goal: when the work appears blocked by a missing means, what is built, how far, and under which budget?

The request applies the rules of [tooling](../kernel/processes/tooling.md).

1. **Artifact.** Name the artifact that the consumer needs, and the consumer itself: a work package, or a kind of request that recurs.
2. **Result test.** If the means is itself a deliverable, treat it as a work package of that deliverable, and leave this procedure. A tool built for the role of administrator is such a deliverable, as the decision on [roles, outputs and activities](../adr/roles-outputs-and-activities.md) states.
3. **Route.** Build a durable means only when the cost of verifying and maintaining it is below the cost of producing the artifact manually or by a means made for the occasion. Otherwise produce the artifact without a durable means, and stop here.
4. **Make or obtain.** Under a cardinal worth, compare the cost of building with the cost of obtaining the means from outside.
5. **Slice.** State the smallest end-to-end path that produces the artifact for this consumer.
6. **Budget.** If the consumer is a work package of the round, charge an appetite to it and drive the slice without interruption. Otherwise schedule the slice within the ceilings of the [buckets](../kernel/objects/bucket.md) that admit its tasks.
7. **Close.** Close the request when the consumer is unblocked. Record each generalization left aside as a loose task, in the register of debt.
