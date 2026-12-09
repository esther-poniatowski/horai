---
tags:
  - reference
index: "[Frameworks](docs/references/frameworks/_index.md)"
aliases:
  - Flow Framework
---
# Flow Framework

> [!QUESTION] Goal: how does the Flow Framework answer the fundamental questions of the model, on its own terms?

The Flow Framework is "a new way of seeing and measuring delivery and aligning all of your IT investments according to value streams". The framework addresses the enterprise IT organizations that deliver business value "via software products or software as a service (SaaS)". Mik Kersten introduced it in 2018, in the book *Project to Product* [kersten2018]. The primary source of this note is the excerpt of that book published by its publisher. That excerpt holds the introduction and Part I. Part II, on the flow metrics, and Part III, on the Value Stream Network, lie outside that excerpt. Their content is stated here from publications of Planview [planview2022], [anderson2020], and from a talk by Kersten [kersten2021_project]. Kersten was chief technology officer of Planview when these publications appeared [planview2023]. The pages of flowframework.org returned no readable content. Every statement of absence in this note covers only the parts read, as listed under Sources.

## Overview

| Question | Strategy of the framework |
| --- | --- |
| [Q0. Scope and variation](#^scope) | addresses large-scale software delivery in enterprise IT, with variation tied to the zone of each product, the type of disruption and the kind of customer |
| [O1. Actors and authority](#^actors) | partly: names the customer and the stakeholders who pull each flow item, with decisions assigned only in Planview publications and in an example of the author |
| [O2. Ends](#^ends) | correlates the flow of business value with four business results, and sets the value metric of each product by its zone |
| [O3. Outputs](#^outputs) | produces software products, each consumed by a defined internal or external customer over a life cycle |
| [O4. Units of work](#^flow-items) | partly: classifies all work of a value stream into four flow items, with artifacts one layer down and no milestones |
| [O5. Units of time](#^time) | partly: replaces the term of a project by the life cycle of a product, and measures over periods left to the user |
| [O6. Resources and conditions](#^resources) | partly: consumes investment and the staff of stable teams, under a commitment to Lean thinking |
| [O7. Relations](#^relations) | partly: links each product to one value stream, each flow item to the stakeholder who pulls it, and the artifacts within a Value Stream Network |
| [O8. Attributes](#^attributes) | partly: reads the type of a flow item and its state, with no size, priority or deadline |
| [O9. States and events](#^flow-states) | moves each flow item through four flow states, from its entry into the value stream to its delivery |
| [D1. Cadence](#^cadence) | partly: reviews the investment in products at regular checkpoints, with a cycle left to the organization |
| [D2. Capacity](#^capacity) | partly: reads demand against capacity through the flow load, with no measure of capacity |
| [D3. Estimation](#^estimation) | partly: forecasts delivery from the history of flow velocity and flow time, with no estimate of the size or worth of an item |
| [D4. Portfolio](#^portfolio) | partly: funds each product value stream from its business case and its business results, and lets a product pivot or reach its end of life |
| [D5. Allocation](#^flow-distribution) | divides the work of each value stream among the four flow items through its flow distribution, a zero-sum choice |
| [D6. Placement](#^placement) | not addressed |
| [D7. Commitment and intake](#^intake) | partly: admits work into the value stream on approval by business stakeholders, and makes unplanned defect work measurable so that capacity can be reserved for it |
| [D8. Ordering and work in progress](#^ordering) | partly: orders work by product road maps and hypothesis tests, and sets the flow load at the level that maximizes flow velocity |
| [D9. Termination and acceptance](#^termination) | partly: ends a flow item when the end user obtains its value, with no actor who accepts it |
| [D10. Coordination](#^coordination) | partly: brings the work to stable teams and routes it across the tools of the Value Stream Network, and leaves team coordination to Agile frameworks |
| [D11. Maintenance](#^maintenance) | keeps each product in health over its life cycle through defect and debt work, admitting only the debt work that increases future flow |
| [D12. Adaptation](#^adaptation) | closes a results-driven feedback loop that finds the bottleneck and tests hypotheses on the flow metrics |
| [D13. Risk](#^risk) | partly: spreads delivery risk over iterations and regular checkpoints, with no treatment of individual risks |
| [R1. Records and views](#^records) | records the artifacts of every tool in a Value Stream Network, and presents the flow metrics beside the business results |

## Q0. Scope and variation

The Flow Framework addresses large-scale software delivery. The framework "is designed to work at the largest of organizational scales and to support stringent regulatory requirements where needed". Its object is the end-to-end flow of business value, and not the practices within the flow. The book states this boundary: "the role of the Flow Framework is not to specify how to achieve agility; that is the role of Agile frameworks and training programs". The framework also "assumes that the best-suited practices for your business are already underway" [kersten2018]. ^scope

The situations of the framework vary along the following features, each of which turns on one part of the framework:

- **Zone of the product.** Moore's model of zone management sorts investments into four **zones**: Productivity, Performance, Incubation and Transformation. "In defining a value metric for different product lines, the zone and its goals must be identified". The zone also bears on investments in architecture: an investment to reduce cost before an Incubation Zone product is validated "could be a waste" [kersten2018]. ^zones
- **Type of disruption.** Moore names three types of disruption: Infrastructure Model, Operating Model and Business Model. "The type of disruption that your business needs in order to play offense or defense will determine how you shape your IT investments and value streams" [kersten2018].
- **Kind of customer.** The unit exchanged by the customer for value varies with the kind of product. The unit is adoption for an internal product and revenue for an external product. The unit is the time engaged for a product with indirect monetization, and the adoption rate of a new digital offering for a government [kersten2018].

## O1. Actors and authority

Partly addressed: the **customer** consumes the software produced by the value stream of a product. "The customer need not be defined strictly as an external user". The internal business users of a billing system and the developers who consume an internal API are customers [kersten2018]. ^actors

The stakeholders who pull work through a value stream differ by [flow item](#^flow-items) [kersten2018]:

- customers pull features and defects;
- security and risk officers pull risks, as work "pulled internally by the organization; for example, by the Chief Risk Officer and their team";
- architects pull debts.

The book names two further collective actors:

- The **business** and IT form the two sides connected by the framework. Lesson Three of the book states the rule: "Engineering/IT and the business must be connected" [kersten2018].
- The **teams** of a product are "stable, incrementally adjusted, cross-functional teams assigned to one value stream". Their assignment is stated under [coordination](#^coordination) [kersten2018].

A Planview publication reports three roles that emerge as an organization shifts to products [planview2022]: ^roles

- The **Value Stream Architect** "focuses on architecting the software delivery value stream for flow", and adds work to product backlogs to drive change [planview2022].
- The **Product Journey Champion** "is the business-level owner of the transition from project to product" [planview2022].
- The **Product Value Stream Lead** "is responsible for all aspects of the product value streams" in business, operational and technical terms. This role typically sits above the engineering manager and the product manager of its value stream. This role carries significant duties of people management, and its primary flow metrics are the flow distribution and the flow efficiency [planview2022].

Each actor holds the following decisions, linked to the questions that state them:

- The workers of a value stream set its [flow distribution](#^flow-distribution) [anderson2020].
- The board of the company signs off the annual budgets in the example of the author, as stated under [portfolio](#^portfolio) [kersten2018].
- Business stakeholders approve the entry of work into the value stream, as stated under [intake](#^intake) [planview2023].
- The product manager holds prioritization and feature design, as distinct from the Product Value Stream Lead [planview2022].
- The framework assigns no decision to the customer, who pulls value (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

The book itself assigns no decision on the work to a named actor, apart from the example of its author (absent from the parts read of [kersten2018]).

## O2. Ends

The end of the work is business value, delivered to a customer through a product. The framework requires a commitment to the Lean principle to "precisely specify value by specific product" [kersten2018]. ^ends

The ends are measured as results, and not as activities:

- The framework tracks four **business results**: value, cost, quality and happiness. These results stand beside the [flow metrics](#^flow-metrics) in the diagram of the framework, and the excerpt of the book names them without defining them [kersten2018]. ^business-results
- A Planview guide states the results as "value, cost, quality, and employee happiness". Its sample dashboard measures each result as follows [planview2023]:
  - value: revenue, renewals and new sales;
  - cost: full-time equivalents and customer acquisition;
  - quality: escaped defects and production incidents;
  - happiness: eNPS and turnover.
- The value metric of each product depends on its [zone](#^zones). In the Incubation Zone, "the business objective might be monthly active users". In the Transformation Zone, "the focus is more on revenue than on profit" [kersten2018].
- Product-oriented management measures success "in business objectives and outcomes met (e.g., revenue)" [kersten2018].
- Lesson Two of the book states a limit on cost as an end: "If you manage a transformation according to cost alone, you will reduce productivity" [kersten2018].

The missions of the roles reported by Planview are stated under [actors](#^roles).

## O3. Outputs

The work produces **products**. "Each product needs to be well defined as a packaging of software features that a customer uses, either directly or embedded as part of another physical or digital offering" [kersten2018]. ^outputs

The [customer](#^actors) of a product may be external or internal, so a billing system or a platform API consumed within the organization is also a product [kersten2018].

A product has "a life cycle, not a definitive end", and "products can be end-of-lifed". "As long as a product is available, defect fixes and new features are requested" [kersten2018]. ^product

The Value Stream Network is also an output: it "needs to be treated as a product, with its own stable delivery team, and not as a project with a defined end" [kersten2018].

The value delivered by each kind of work is stated under [units of work](#^flow-items).

## O4. Units of work

Partly addressed: the unit that flows through a value stream is the **flow item**, "a unit of business value pulled by a stakeholder through a product's value stream" [kersten2018]. ^flow-items

The framework distinguishes four flow items [kersten2018]:

| Flow item | Delivers | Pulled by | Description | Example artifacts |
| --- | --- | --- | --- | --- |
| **Features** | new business value | customers | new value added to drive a business result; visible to the customer | epic, user story, requirement |
| **Defects** | quality | customers | fixes for quality problems that affect the customer experience | bug, problem, incident, change |
| **Risks** | security, governance, compliance | security and risk officers | work to address security, privacy, and compliance exposures | vulnerability, regulatory requirement |
| **Debts** | removal of impediments to future delivery | architects | improvement of the software architecture and operational architecture | API addition, refactoring, infrastructure automation |

The four flow items partition the work of a value stream:

- The flow items "follow the MECE principle of being mutually exclusive and collectively exhaustive". In other words, "all work that flows in a software value stream is characterized by one—and only one—of the flow items" [kersten2018].
- Below the flow items lie the **artifacts** handled by specialists. "Each of the units or work items being done by all specialists in the value stream needs to map into one of the four flow items" [kersten2018].
- Other taxonomies of work, such as the quadrant of Kruchten and the problems, incidents and changes of ITIL, lie "a layer down from the flow items". A taxonomy may also crosscut the flow items: the architectural enablers of SAFe "could fall under any of the flow items" [kersten2018].
- The framework has no flow item for improving the Value Stream Network. A change of the work process of a team, such as replacing manual compliance checks by an automated tool, "falls under the debt flow items for that team" [kersten2018].

The framework replaces the project by the [product](#^product) as the unit of investment. The framework defines no milestone within the work on a product, and no order of milestones (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

The book defines a **value stream** as "the end-to-end set of activities performed to deliver value to a customer through a product or service". The book uses "activity" for any step of delivery, whereas the fundamental questions use "activity" for a unit into which work decomposes [kersten2018]. ^value-stream

## O5. Units of time

Partly addressed: the time frame of the work is the life cycle of a product, a span of "multiple years". The life cycle replaces the term of a project, and a project has a "defined end date" [kersten2018]. ^time

The flow metrics are measured over periods of time chosen by the user:

- The [flow velocity](#^flow-metrics) is read by week or month over month [planview2023].
- Flow distribution is read "for this particular release, for this particular sprint" [kersten2021_project].

The framework defines no cycle, iteration or block of its own (absent from the parts read of [kersten2018], [planview2022] and [planview2023]). The review of investments at checkpoints is stated under [cadence](#^cadence).

## O6. Resources and conditions

Partly addressed: the work consumes investment and the staff of the teams of each value stream. Moving people between projects consumes productivity. The author reports "a dramatic productivity reduction when an engineer was assigned to more than a single value stream". The most complex part of the codebase of his company takes a senior developer six months to reach full productivity [kersten2018]. ^resources

The framework states three conditions:

- "It does require a commitment to the Lean concepts that are the foundation of those approaches", and "a business-level commitment to product and value stream thinking" [kersten2018].
- The measurement requires a connected [Value Stream Network](#^value-stream-network), whose layer "provides the infrastructure needed to measure the results delivered by each product" [kersten2018].
- Before a transformation starts, leaders should take three steps [planview2022]:
  - agree on a core set of metrics;
  - gather baseline metrics of the current state;
  - establish targets for improvement.

The happiness of the staff is one of the [business results](#^business-results) [planview2023]. The framework names no measure of the time or energy of a person as a resource (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

## O7. Relations

Partly addressed: the framework links its entities by the following relations: ^relations

- **Product and value stream.** One principle of Lean thinking is to "identify the value stream for each product". "Each product has a customer who consumes the software produced by that product's value stream" [kersten2018].
- **Pull.** A stakeholder pulls each flow item through the value stream of a product, as stated under [units of work](#^flow-items). "To pull value, the customer must be able to see that value and be willing to exchange some economic unit for it" [kersten2018].
- **Segment.** A team or function that excludes part of the value stream forms only a segment of it. "Agile teams are segments of the value stream, as are DevOps teams" [kersten2018].
- **Mapping.** Each artifact maps to exactly one flow item, as stated under [units of work](#^flow-items) [kersten2018].
- **Traceability.** Planview Tasktop Hub, a product of Planview, "plants traceable links between related artifacts to track work as it traverses complex collaboration networks" [planview2022].

The **Value Stream Network** is "this flow of business value within and across organizations". Software value streams "are not linear manufacturing processes but complex collaboration networks that need to be aligned to products". The diagram of the framework draws three layers of networks: the Value Stream Network, the Artifact Network and the Tool Network. The diagram pairs each network with a model and an index:

- the Value Stream Network with the Product Model and the Alignment Index;
- the Artifact Network with the Activity Model and the Traceability Index;
- the Tool Network with the [Integration Model](#^coordination) and the Connectivity Index.

The excerpt of the book does not define these models and indices [kersten2018]. ^value-stream-network

The framework defines no dependency between flow items (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

## O8. Attributes

Partly addressed: the rules of the framework read two attributes of a flow item: its type among the four [flow items](#^flow-items), and its [flow state](#^flow-states) [planview2022]. ^attributes

Flow velocity "doesn't rely on size or scope estimates, or the priority of each Flow Item". Flow velocity also "assumes that business prioritization and value definition is complete" [planview2023]. The framework names no deadline and no class of service for a flow item (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

## O9. States and events

The framework enforces four **flow states**: new, active, waiting and done. The many workflow states of the tools are mapped onto these four states [planview2023]. ^flow-states

The events that move a flow item are the following:

- A flow item enters the value stream when it is "approved by business stakeholders" [planview2023]. Another Planview publication states the same event as the moment "when work is accepted by the value stream" [planview2022].
- A flow item in progress is either active or waiting. The share of active time is measured by the [flow efficiency](#^flow-metrics) [planview2023].
- A flow item reaches completion when the end user obtains value from the product, as stated under [termination](#^termination) [planview2023].

A product passes through its life cycle until its end of life, as stated under [outputs](#^product) [kersten2018].

## D1. Cadence

Partly addressed: product-oriented management focuses "on incremental value delivery and regular checkpoint". The rule of the framework fixes the unit of investment, and not the cycle. The book states this rule: "Whether an annual or a more frequent budgeting cycle is used, what's important is that products, not projects, are the unit of investment" [kersten2018]. ^cadence

In the example of the author, the board signs off annual budgets for the product and engineering departments. Then "every quarter we review the allocation of those budgets to the products' value streams". The book states the cost of such checkpoints: "the more frequent reviews and checkpoints require expensive managerial bandwidth" [kersten2018].

A Planview publication asks an Enterprise Flow Team to "help teams establish a cadence of data-driven continuous improvement", with no period stated [planview2022]. Beyond the quarterly review of the example, the framework prescribes no planning operation within a cycle (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

## D2. Capacity

Partly addressed: the [flow load](#^flow-load) answers the question "Is demand overwhelming capacity?" [planview2023]. In a talk, Kersten states that capacity increases when teams finish their work before taking on the next initiative, and when scope stops changing: "capacity will increase if you do that" [kersten2021_project]. ^capacity

The framework gives no measure or unit of capacity (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

## D3. Estimation

Partly addressed: the history of flow velocity serves forecasts. Tracking it over an extended period lets teams "provide more accurate estimates/forecasts on how much work (and value) they can deliver". Flow time likewise "enables you to be more accurate with your time-to-market forecasts" [planview2023]. ^estimation

Flow velocity counts items without sizing them, as stated under [attributes](#^attributes). The framework gives no estimate of the duration or worth of a single flow item (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

## D4. Portfolio

Partly addressed: the framework funds products, and not projects. Product-oriented management funds "product value streams based on business results", with "new budget allocation based on demand" and an "incentive to deliver incremental results" [kersten2018]. ^portfolio

The book states three rules on the products of a portfolio:

- "Funding of new value streams is based on a business case for that product, as is ongoing investment in those value streams" [kersten2018]. ^product-funding
- The incremental approach "creates option value by allowing the business to pivot at regular checkpoints" [kersten2018].
- A product may be end-of-lifed, as stated under [outputs](#^product) [kersten2018].

The framework lets an organization "instantly spot bottlenecks and use them to prioritize investment" [kersten2018]. The role of the bottleneck is stated under [adaptation](#^adaptation).

The framework gives no rule for ranking candidate products against one another (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

## D5. Allocation

The work of a value stream is divided among the four [flow items](#^flow-items). **Flow distribution** is "the proportion of Flow items (features, defects, debt, risk) in a specific value stream" [anderson2020]. ^flow-distribution

The division follows from the partition of the work:

- Since each work item falls in exactly one flow item, "prioritization of the various flow items are a zero-sum game" [kersten2018]. The development of this rule lies in Chapter 4, outside the excerpt read.
- Risk work "competes for priority over features and defects" [kersten2018].
- "A decision to do one thing is a decision to delay something else". For example, a high flow velocity for features "frequently involves prioritizing these features over other critical tasks, such as addressing bugs and technical debt" [planview2023].

The distribution is set as follows:

- "All product value streams should have a healthy and dynamic mix of [...] the four Flow Items [...] in order to maintain Flow Velocity" [planview2023].
- "By tracking the proportion of Flow Items, work can be adjusted to meet the most pressing business needs" [planview2023].
- The measure "is tuned to the investment necessary for success in a particular value stream", and it is "the metric needed for refining investments over time" [planview2023].
- The distribution is "set by the workers who know best about the current state of the value stream" [anderson2020].
- Flow distribution "can also be set for an entire organization in order to deliver a high-level business goal" [planview2023].
- In a talk, Kersten rejects a fixed share across value streams, such as "30% on tech debt reduction across all our value streams" [kersten2021_project].

The book uses "allocation" for the assignment of teams to value streams, stated under [coordination](#^coordination), and of budgets to products, stated under [cadence](#^cadence). The fundamental questions use "allocation" for the division of capacity among categories of work [kersten2018].

The framework gives no target ratio for any flow item (absent from the parts read of [kersten2018], [planview2022], [planview2023] and [anderson2020]).

## D6. Placement

Not addressed. The framework gives no rule on when, within a cycle, each flow item receives its time (absent from the parts read of [kersten2018], [planview2022] and [planview2023]). ^placement

A Planview case dedicates "one day a month to 'quick wins'", as an example and not as a rule [planview2023].

## D7. Commitment and intake

Partly addressed: work enters a value stream when business stakeholders approve it, as stated under [states and events](#^flow-states) [planview2023]. ^intake

Mapping the work items of SAFe to flow items makes unplanned defect work measurable. Planview presents the reserved capacity as a benefit of that measurement: "adequate capacity gets reserved to handle it in future releases" [planview2022].

The book rejects the commitment of all scope at the start. Its table lists this property of project-oriented management: "Business incentivised to ask for everything they might need up front" [kersten2018].

The framework gives no rule on which work is promised for an iteration, or to whom (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

## D8. Ordering and work in progress

Partly addressed: "Product-oriented management sets priorities based on product road maps of features and constant hypothesis testing" [kersten2018]. The rule that admits debt work is stated under [maintenance](#^debt-rule). ^ordering

**Flow load** "measures the number of Flow Items being actively worked on in a value stream, denoting the amount of WIP". The same source counts the items "either in an active or waiting state" a sentence later [planview2023]. The rule on flow load is the following: ^flow-load

- "If the total number of items being worked on [...] in a value stream is too great, there will be a negative effect on output" [planview2023].
- "By tracking Flow Load, you can set a level that maximizes Flow Velocity and minimizes Flow Time". The level is higher for a seasoned team on a mature product, and lower for a smaller team on an exploratory product [planview2023].
- In a talk, Kersten states that "simply reducing how much work is being done, will actually increase flow velocity" [kersten2021_project].

The framework prescribes no order among the flow items of a value stream. The framework also sets no numeric limit on work in progress (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

## D9. Termination and acceptance

Partly addressed: a flow item ends when its value reaches the customer. **Flow time** runs "from the moment it enters the value stream (approved by business stakeholders) to completion (end user obtaining value from product)". The count includes "both active and wait states, including weekends and off-hours" [planview2023]. ^termination

The framework names no actor who checks or accepts the result of a flow item (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

The end of a product is stated under [portfolio](#^portfolio).

## D10. Coordination

Partly addressed: product-oriented management brings "work to the people", whereas project-oriented management brings "people to the work". "In large-scale software, the optimal allocation is a one-to-one allocation between teams and value streams in order to maximize team and expertise building". The value stream of a larger product "will often consist of multiple feature teams" [kersten2018]. ^coordination

The work is routed among specialists through the tools of the [Value Stream Network](#^value-stream-network). The **Integration Model** "defines the routes that business value can flow through the value stream network". The Integration Model "routes the work as it progresses from team to team, discipline to discipline, specialized tool to specialized tool" [planview2022].

The framework leaves the coordination of Agile teams to other frameworks: it "does not instruct you how to handle the complex coordination and orchestration of software development across multiple Agile teams; that is entirely the domain of SAFe" [planview2022].

## D11. Maintenance

The upkeep of a product belongs to its [life cycle](#^time). That life cycle "includes ongoing health/maintenance activities through end of life". Defect fixes and debt reduction are two of the four [flow items](#^flow-items), so they share the [flow distribution](#^flow-distribution) with features and risks [kersten2018]. ^maintenance

The book states three rules on debt and incidents:

- Debt must be reduced regularly: "if this debt is not reduced regularly, the software becomes prohibitively difficult and expensive to add features to or to fix" [kersten2018].
- "The only technical debt work that should be prioritized is work that increases future flows through the value stream". "Tech debt should never be done for the sake of software architecture alone". Therefore, "the flow of each of the flow items should shape the software architecture and not the other way around" [kersten2018]. ^debt-rule
- Production incidents are treated "as unplanned investments in a system's architecture". The architecture should be optimized for the predicted future flow of incidents, so that it minimizes their likelihood and responds quickly to the rest [kersten2018].

The book also states a consequence of project-oriented management: "there is no incentive to reduce technical debt; its effects do not materialize until after the project ends" [kersten2018].

## D12. Adaptation

"At the highest level, the Flow Framework is a mechanism for aligning all delivery activities in your organization around your software products, tracking the business results of those activities in order to create a results-driven feedback loop" [kersten2018]. ^adaptation

The loop revises plans around the bottleneck:

- Lesson One of the book states the scope of the analysis: "To avoid the pitfalls of local optimization, focus on the end-to-end value stream" [kersten2018].
- "Investments made in areas other than the bottleneck are futile", following the theory of constraints. The framework lets an organization "test hypotheses based on real-time data from every value stream" [kersten2018].
- Flow metrics are used "in retros to form experiments designed to achieve your goals", and the impact of each experiment on the flow metrics decides its success [planview2022].

A Planview publication orders the adoption in three phases [planview2022]:

1. **Learning to See**: the end-to-end value stream becomes explicit and measurable, and hypotheses on the constraints are formed.
2. **Learning to Improve**: improvement experiments target the bottlenecks, in light of the targeted business results.
3. **Learning to Scale**: an Enterprise Flow Team applies the lessons at the scale of the enterprise.

The flow distribution is refined over time, as stated under [allocation](#^flow-distribution).

## D13. Risk

Partly addressed: product-oriented management spreads risk "across the time frame and iterations". This spread "creates option value, such as terminating the project if delivery assumptions were incorrect or pivoting if strategic opportunities arise" [kersten2018]. ^risk

The book grounds this rule on the nature of software delivery. Software initiatives "tend to fall into the complex or chaotic zone" of the Cynefin framework. Project-oriented management requires "up-front knowledge of all the risks", and pads projects for contingencies [kersten2018].

The flow item named "risks" is a kind of work on security, governance and compliance, whereas the fundamental questions use "risk" for an uncertain event that threatens the plan [kersten2018].

The framework gives no procedure to identify, record or rate an individual uncertain event (absent from the parts read of [kersten2018], [planview2022] and [planview2023]).

## R1. Records and views

The records of the framework are the artifacts in the tools of the [Value Stream Network](#^value-stream-network). The book states this source: "The measurement is done via the ground truth of software delivery that is observed by the flow of artifacts through the Value Stream Network" [kersten2018]. ^records

The framework records results, and not activities. The framework "avoids measures of activity in favor of tracking flow metrics and correlating them to results". "There are no metrics of 'how Agile' or 'how DevOps' an organization is". "Agile and DevOps metrics and telemetry lie a layer down below the Flow Framework" [kersten2018].

The **Value Stream Metrics** consist of four **flow metrics**, the flow distribution and the four [business results](#^business-results). The Value Stream Metrics "allow you to track each value stream within the organization so that you have a way of correlating production metrics to business outcomes" [kersten2018]. ^flow-metrics

Two flow metrics are defined here. Flow time, flow load and the flow distribution are defined under the questions whose rules they carry:

- **Flow velocity** counts the flow items "completed over a given period of time" [planview2023].
- [Flow time](#^termination) measures the elapsed time from entry to completion [planview2023].
- **Flow efficiency** is "the proportion of your Flow Items (features, defects, debt, risk) that are actively being worked on". Flow efficiency is computed over the flow time, and not over the time of a single step [planview2023].
- [Flow load](#^flow-load) counts the flow items in progress [planview2023].
- [Flow distribution](#^flow-distribution) gives the proportion of each flow item [planview2023].

Planview uses "cycle time" for "the time it takes to complete a single step in the process", whereas the fundamental questions use "cycle" for a unit of time that plans [planview2023].

Planview Tasktop Viz, a product of Planview, presents the flow metrics beside the business results of each product value stream, in dashboards [planview2022]. Product-oriented management gives a "direct mapping to business outcomes, enabling transparency" [kersten2018].

## Aspects outside the questions

- **Technological revolutions.** Following Carlota Perez, each technological revolution passes from an Installation Period through a Turning Point to a Deployment Period. The book places the Age of Software at its Turning Point, and presents the framework as the response to it [kersten2018].
- **Three Ways of DevOps.** The framework aims to scale flow, feedback and continual learning "beyond your technology organization and to your entire business" [kersten2018].
- **Four questions of production.** The leaders of enterprise IT have problems answering four questions "most fundamental to production". The questions are "Who is the customer?", "What value is the customer pulling?", "What are the value streams?" and "Where is the bottleneck?" [kersten2018].
- **Software flow.** The book defines software flow as "the activities involved in producing business value along a software value stream" [kersten2018].
- **Three epiphanies.** The author traces the framework to three realizations about software delivery at scale. The third is stated under [relations](#^value-stream-network) [kersten2018].

## Sources

- [kersten2018] (front matter, foreword, introduction and Part I, pp. i–xix and 1–81, in the excerpt of the publisher; Parts II and III not read) [Kersten, 2018, *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*, IT Revolution](https://itrevolution.com/wp-content/uploads/2022/06/P2P_excerpt.pdf)
- [planview2022] (pp. 1–27; publication of Planview, not of the author of the framework) [Planview, 2022, *Transitioning from Project to Product with the Flow Framework*, white paper, version 1.0](https://media.trustradius.com/product-downloadables/A0/9T/MT514KTA1BHW.pdf)
- [planview2023] (pp. 1–10; publication of Planview, not of the author of the framework) [Planview, 2023, *Flow Metrics: A Business Leader's Guide to Measuring What Matters in Software Delivery*, e-book, version 1.0](https://info.planview.com/rs/456-QCH-520/images/flow-metrics-business-leader-guide_ebook_rbd.pdf)
- [kersten2021_project] (transcript, read through a fetch tool that returned quotations and paraphrase, and not in full) [Kersten, 2021, "Project to Product: Measuring digital transformation with the Flow Framework", talk at The DEVOPS Conference 2021, transcript by Eficode](https://www.eficode.com/insights/podcast/project-to-product-flow-framework)
- [anderson2020] (whole post; publication of Planview, not of the author of the framework) [Anderson, 2020, "Understanding Flow Distribution – Getting Your Priorities Straight", Planview blog](https://blog.planview.com/?p=20900)
