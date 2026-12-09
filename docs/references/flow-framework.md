---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Flow Framework
  - Flow items
  - Flow metrics
  - Flow distribution
  - Project to Product
---
# Flow Framework

The [Flow Framework](frameworks/flow-framework.md) is recorded on its own terms, under the fundamental questions, in the inventory of the frameworks.

## Bearing on `horai`

- **Classification by kind.** Like the flow items, the workstreams partition the work. Each task falls in one [workstream](../kernel/objects/activity.md#^workstream), read from the output class of its [target output](../kernel/objects/output.md#^target-output) and from the [direction](../kernel/objects/activity.md#^direction) of its activity. The two partitions differ on two points. A flow item is independent of the output class of the product, whereas an improving task falls in production on a deliverable and in capability building on an asset. The workstreams overhead and none have no flow item.
- **Defects, debts and features.** A defect fix is a task of *fixing*. *Fixing* maintains, on a deliverable or on an asset: the fix restores an output that fails its standard now. Its workstream is maintenance. A feature improves: its workstream is production on a deliverable, and capability building on an asset. A debt item of the framework improves the architecture, whereas `horai` reads the same work against the declared standard of the component. *Refactoring* brings a component to that standard, so a task of *refactoring* maintains, and its workstream is maintenance. Work that raises the declared standard belongs to an improving activity, such as *developing*. Risks have no direct counterpart, since the workstream ignores the stakeholder who pulls the work.
- **Distribution and the two sides.** The closest counterpart of a funded product is a bucket of the [outer side](../kernel/objects/bucket.md#^sides). Such a bucket receives a share, and attaches to the deliverables of a role or to types of asset rather than to single products. Instead, flow distribution corresponds to the floors and ceilings of the inner side, since both apply to kinds of work. A bucket of that side attaches to a direction, and may name one bucket of the outer side in `within`. Three differences remain under the [allocation of capacity](../kernel/processes/capacity-allocation.md):
  - a flow distribution divides one value stream, whereas a bucket of the inner side spans every target output, or every target output of the bucket that it names in `within`;
  - the ratios of a flow distribution cover the whole value stream, whereas the buckets of the inner side need not cover every task;
  - a bucket bounds hours, planned and logged, whereas the sources checked describe flow distribution as a ratio of flow items [planview-metrics] or as a proportion of effort [planview-safe].
- **Transfer to one agent.** The framework addresses organizations whose value streams are "a team of teams level construct" [kersten2021_project]. The transfer to one agent is doubtful at two points:
  - for value streams of many teams, reducing the flow load increases the flow velocity [kersten2021_project]. The agent of `horai` works one task at a time in a block, as the [selection of the next task](../kernel/processes/capacity-allocation.md#^block-selection) shows. Therefore, its flow load counts items started and not finished, of which at most one item is active;
  - the flow items are separated by the stakeholder who pulls them, whereas the agent declares its assets and their standards, and the domain profile fixes the direction of each activity.

## Sources

- [kersten2021_project] ✓ [Kersten, "Project to Product: Measuring digital transformation with the Flow Framework", talk at The DEVOPS Conference 2021, transcript by Eficode](https://www.eficode.com/insights/podcast/project-to-product-flow-framework)
- [planview-safe] ✓ [Planview, "SAFe 6 Flow Metrics: A Comprehensive Deep Dive for Enhanced Agility"](https://www.planview.com/resources/articles/deep-dive-into-safe-6-flow-metrics/)
- [planview-metrics] ✓ [Planview, "How to Use Flow Metrics to Optimize Software Delivery"](https://www.planview.com/resources/articles/using-flow-metrics-to-optimize-software-delivery/)
