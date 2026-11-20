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

The Flow Framework divides the work of each software product into four kinds of flow item. Its metrics measure how these items flow through the value stream of the product. Kersten introduced it in *Project to Product*, to manage software delivery by product rather than by project [kersten2018].

## Value stream and product

The unit of the framework is the **value stream**: "the end-to-end set of activities performed to deliver value to a customer through a product or service". Each product has its own value stream, following the Lean principle to "identify the value stream for each product" [kersten2018].

The shift from project to product makes the product, and not the project, the unit funded by the business. A project is funded for milestones defined at its start, up to a defined end date. A product is funded by its business results over its whole life cycle, including the work to maintain it [kersten2018].

## Flow items

A **flow item** is "a unit of business value pulled by a stakeholder through a product's value stream". The four flow items differ by their content and by the stakeholder who pulls them [kersten2018]:

| Flow item | Pulled by | Description |
| --- | --- | --- |
| features | customers | new value added to drive a business result, visible to the customer |
| defects | customers | fixes for quality problems that affect the customer experience |
| risks | security and risk officers | work to address security, privacy and compliance exposures |
| debts | architects | improvement of the software architecture and of the operational architecture |

The four items are mutually exclusive and collectively exhaustive: each work item of a value stream falls in exactly one of them [kersten2018]. Therefore, the four items type the work within one value stream, and not the product.

## Flow metrics

Five metrics measure a value stream:

- **Flow velocity**: the number of flow items completed over a period of time [kersten2021_project];
- **Flow time**: the time elapsed from the moment at which an item enters the value stream until it is completed and in the hands of the customer [planview-safe];
- **Flow efficiency**: the ratio of the days spent by an item in an active state to its days in active and wait states [planview-safe];
- **Flow load**: the number of flow items in progress, the work in progress of the value stream [kersten2021_project];
- **Flow distribution**: the ratio of the four flow items, read for one release or one sprint [kersten2021_project].

The distribution of a value stream is adjusted to the needs of that value stream, and refined over time [anderson2020]. A large push on features incurs more debt and leaves fewer risks addressed [kersten2021_project].

The **zero-sum argument** follows from the partition. Each work item falls in exactly one flow item. Therefore, prioritizing among the flow items is "a zero-sum game" [kersten2018]. In a talk, Kersten states the consequence: more work on one flow item means less work on another [kersten2021_project].

> [!WARNING] Claims not checked
> Two sources could not be read: the chapter of the book on flow metrics, and the pages of flowframework.org. Therefore, flow time and flow efficiency are stated from the pages of Planview, and the zero-sum argument is stated without its development in that chapter. A rule that shifts the distribution toward debt after a period of features lacks a primary source, so this note does not state it.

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

- [kersten2018] ✓ (pp. 54–55, 70, 76–79, in the excerpt of the publisher) [Kersten, *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*, IT Revolution, 2018](https://itrevolution.com/wp-content/uploads/2022/06/P2P_excerpt.pdf)
- [kersten2021_project] ✓ [Kersten, "Project to Product: Measuring digital transformation with the Flow Framework", talk at The DEVOPS Conference 2021, transcript by Eficode](https://www.eficode.com/insights/podcast/project-to-product-flow-framework)
- [anderson2020] ✓ [Anderson, "Understanding Flow Distribution – Getting Your Priorities Straight", Planview blog, 2020](https://blog.planview.com/?p=20900)
- [planview-safe] ✓ [Planview, "SAFe 6 Flow Metrics: A Comprehensive Deep Dive for Enhanced Agility"](https://www.planview.com/resources/articles/deep-dive-into-safe-6-flow-metrics/)
- [planview-metrics] ✓ [Planview, "How to Use Flow Metrics to Optimize Software Delivery"](https://www.planview.com/resources/articles/using-flow-metrics-to-optimize-software-delivery/)
