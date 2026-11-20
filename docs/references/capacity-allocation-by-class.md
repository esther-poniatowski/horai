---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Capacity allocation by class
  - Strategic buckets
  - Production and production capability
  - Innovation ambition matrix
  - Three horizons of growth
  - TRAC
---
# Capacity allocation by class

These methods divide time or resources among classes of work before the items within a class are ranked, so that one class cannot take the capacity of the others. The methods of accounting record each hour by its activity and by its end.

## Allocation by class of result

These allocate time or resources among classes of whole items, and each item belongs to one class. None of them splits the internal activities of one item across classes:

- **Kanban's capacity allocation by work-item type.** Anderson's example is 60 % change requests, 10 % maintenance and 30 % production text changes, enforced as limits on work in progress per lane [anderson2010].
- **SAFe's capacity allocation** between features and enablers, set at each program increment [safe-allocation].

The methods below allocate among classes of projects or of production.

- **Strategic buckets.** In the management of a portfolio of new products, Cooper and co-authors divide the resources among classes of projects before any project is ranked, so that long-term projects are not displaced by short-term ones within one ranked list [cooper2001]. Cooper and Edgett describe the buckets as "envelopes of money", which may be defined by the type of project, such as "maintenance-type projects" or "fundamental research" [cooper-edgett]. Santiago and Soares treat the design of the buckets as "a dynamic process", with "buckets and sub-buckets" when one budget is divided along several dimensions [santiago2020].
- **Production and production capability.** Covey distinguishes what is produced from the capacity to produce, and holds that effectiveness lies in the balance of the two [covey1989].

Organizations group work into distinct strategic buckets based on their specific industry and objectives.

### Innovation ambition matrix (70-20-10 rule)

*Origin*: popularized by Bansi Nagji and Geoff Tuff [nagji2012], this is the most widely used framework for corporate R&D and product roadmaps.

*Categorization*: work is divided by how novel the product and target market are.

| Work type             | Typical allocation | Goals                                                                | Examples                                                                                                             |
| --------------------- | ------------------ | -------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Core Work             | ~70%               | optimizing existing products for existing customers                  | bug fixes, minor feature updates, cost-reduction initiatives, routine maintenance                                    |
| Adjacent Work         | ~20%               | expanding from existing business into "new to the company" territory | taking an existing product into a new geographic market, building a complementary feature for a new customer segment |
| Transformational Work | ~10%               | developing breakthroughs for markets that do not yet exist           | deep R&D, moonshot projects, and creating entirely new business models                                               |

### McKinsey's Three Horizons of Growth

*Categorization*: work is divided based on time horizon and when the initiative is expected to generate revenue [baghai2000].

| Horizon                | Typical duration | Goals                                                                                                 |
| ---------------------- | ---------------- | ----------------------------------------------------------------------------------------------------- |
| Core Business          | 0–1 year         | maintaining and defending the current core business to maximize immediate cash flow and profitability |
| Emerging Opportunities | 1–3 years        | nurturing fast-growing, entrepreneurial ventures that are scaling up to become the next core business |
| Future Options         | 3–5+ years       | planting seeds for long-term disruption through early-stage research, pilots, and minority stakes     |

### Strategic Buckets

#### Capacity buckets (Software & Engineering)

*Origin*: technology and product teams.

*Categorization*: day-to-day engineering work is divided to ensure technical health is not sacrificed for new features.

| Bucket                          | Activities                                                                                                    |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| Feature Delivery / Growth       | building new user-facing functionality that drives customer acquisition or revenue                            |
| Technical Debt & Infrastructure | refactoring legacy code, upgrading servers, improving system reliability, and maintaining security compliance |
| KTLO (Keep The Lights On)       | unplanned operational work, incident response, customer support escalations, and routine bug squashing        |

#### Risk-and-Reward Buckets (Traditional R&D)

*Origin*: Developed by portfolio management researchers Robert G. Cooper and Scott Edgett [cooper2001] [cooper-edgett].

*Categorization*: this method groups projects by their financial risk profile and strategic driver. Cooper and Edgett define buckets along any dimension, including the type of project [cooper-edgett].

| Bucket                            | Activities                                                                                                                             |
| --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| Offensive / Growth Projects       | high-reward initiatives aimed at capturing market share or launching flagship product lines                                            |
| Defensive / Maintenance Projects  | mandatory work required to protect existing revenue, such as regulatory compliance updates or matching a competitor's baseline feature |
| Cost-Reduction / Process Projects | operational work focused strictly on improving profit margins, supply chain efficiency, or manufacturing speed                         |

### Kanban's Capacity Allocation

*Categorization*: the method makes trade-offs visible and reserves slices or percentages of the total capacity for specific types, categories, or classes of service, to avoid letting ad-hoc or loudest-first demands consume the entire workflow [personal-kanban] [mozaicworks] [djaa] [stackoverflow-kanban]. Kanban University states that capacity may be allocated "to a particular activity, work item type, or class of service" [kanban-glossary].

Capacity limits are typically enforced by a combination of these mechanisms:

- **WIP (Work-in-Progress) limits by Swimlane/Color:** assign specific maximum item counts to distinct rows or classes of service on the Kanban board (e.g., maximum 2 bugs in progress at a time, or 1 expedite lane).
- **Dedicated slots or queues:** restrict how many agents can work on a specific type of task simultaneously (e.g., only one engineer assigned to technical improvements).
- **Time-based or Capacity slices:** reserve a percentage of total team bandwidth (measured via throughput and average hours/days) per week to specific work categories (e.g., 50% features, 20% tech debt, 20% support, 10% research).
- **Classes of service & SLAs:** categorize work by urgency and risk (e.g., _Standard_, _Fixed Date_, _Expedite_, _Intangible_) and bind them to explicit service-level agreements.

Establishing an allocation policy [agileseekers]:

1. **Measure:** track historical data (throughput, cycle time, and actual time spent per work category).
2. **Start small:** set initial WIP limits or lane caps based on team size and actual observed capacity.
3. **Review and Adapt:** monitor behavior over 6 to 8 weeks. Use metrics like Cumulative Flow Diagrams (CFDs) and lead-time tracking in regular service reviews to detect if bottlenecks shift or if the allocation needs rebalancing.

## Accounting by activity and by end

- **Activity-based costing.** Its assignment of resources to activities, and of activities to the results that consume them, is stated in the note on [activity-based costing](activity-based-costing.md).
- **TRAC.** The costing standard of UK universities classifies academic time by the end served, into the core activities Teaching, Research and Other [trac]. The same act falls under different ends: the supervision of the projects of taught students is Teaching, and the training and supervision of doctoral students is Research. The management of projects is placed in Research. Support is "NOT a core activity": general support is recorded within it, and its costs are then attributed to the three core activities.

## Bearing on `horai`

- The decision on [allocation by target output and direction](../adr/allocation-by-target-output-and-direction.md) divides time among buckets set on categories of work. Strategic buckets divide resources among classes of projects in the same way. A bucket of the outer side attaches to the deliverables of a role or to types of asset, such as tools. Such a bucket holds the work of whole deliverables or assets, as a bucket of Cooper holds whole projects. A bucket of the inner side, on a direction such as maintaining work, holds tasks across work packages, as the capacity buckets of software teams do.
- The [workstream](../adr/workstreams-and-direction.md) separates production from maintenance and capability building, as Covey separates production from the capacity to produce. The shares on types of asset and the floors on the direction `maintains` give that capacity its time. The categories that receive a lower bound, and the check of the settings that replaces the minimums on knowledge and competence, remain open in the decision on buckets.
- The [overhead](../adr/stores-of-actions-and-task-life.md) holds the planning rituals apart from the roles, as TRAC records general support apart from the core activities. Unlike TRAC, which then attributes the costs of support to the core activities, `horai` never attributes the overhead to the roles.

## Sources

- [cooper2001] ○ Cooper, Edgett and Kleinschmidt, *Portfolio Management for New Products*, 2nd edition, Perseus, 2001
- [baghai2000] ○ Baghai, Coley and White, *The Alchemy of Growth*, Perseus, 2000
- [cooper-edgett] Cooper and Edgett, "Portfolio Management: Fundamental for New Product Success", <https://www.stage-gate.com/blog/portfolio-management-fundamental-for-new-product-success/>
- [santiago2020] Santiago and Soares, "Strategic Alignment of an R&D Portfolio by Crafting the Set of Buckets", *IEEE Transactions on Engineering Management*, 67(2), 2020
- [covey1989] ○ Covey, *The 7 Habits of Highly Effective People*, Free Press, 1989
- [anderson2010] ○ Anderson, *Kanban: Successful Evolutionary Change for Your Technology Business*, Blue Hole Press, 2010
- [nagji2012] Nagji and Tuff, "Managing Your Innovation Portfolio", *Harvard Business Review*, May 2012
- [trac] University of Sussex, "TRAC activity definitions – Extract from TRAC Guidance", <https://www.sussex.ac.uk/finance/documents/trac-activity-definitions.pdf>
- [safe-allocation] [Framework Scaled Agile - Building the right things at the right time, capacity allocation in SAFe portfolios](https://framework.scaledagile.com/building-the-right-things-at-the-right-time-capacity-allocation-in-safe-portfolios)
- [personal-kanban] [Personal Kanban - Capacity allocation](https://personalkanban.com/glossary/capacity-allocation/)
- [agileseekers] [Agile Seekers - Kanban capacity allocation policy template](https://agileseekers.com/blog/kanban-capacity-allocation-policy-template)
- [mozaicworks] [MozaicWorks - Tools teams capacity planning Kanban](https://mozaicworks.com/blog/tools-teams-capacity-planning-kanban)
- [djaa] [Djaa - Unleashing the power of Kanban strategies for successful scaling](https://djaa.com/unleashing-the-power-of-kanban-strategies-for-successful-scaling/)
- [stackoverflow-kanban] [StackOverflow - Capacity planning using Kanban base lean development](https://stackoverflow.com/questions/10506682/capacity-planning-when-using-kanban-base-lean-development)
- [kanban-glossary] Kanban University, "Glossary", <https://kanban.university/glossary/>
