---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - PRINCE2
  - Product-based planning
  - Product breakdown structure
  - Product description
  - Product flow diagram
  - Management by exception
  - Tolerance
---
# PRINCE2

PRINCE2 is a method of project management that plans a project by the products required of it, and controls it by stages and by tolerances [wikipedia-prince2].

## Editions and principles

- **History.** PRINCE derives from an earlier method, PROMPT II, and the Central Computer and Telecommunications Agency of the United Kingdom adopted it as a standard for government projects of information technology in 1989. PRINCE2 was released in 1996 "as a generic project management method", and was revised in 2009 and 2017 [wikipedia-prince2].
- **Owners.** The rights passed from the Cabinet Office to AXELOS in July 2013, and to PeopleCert with its acquisition of AXELOS in 2021 [wikipedia-prince2].
- **PRINCE2 7.** The seventh edition, PRINCE2 7, was published in 2023 [wikipedia-prince2]. PRINCE2 7 "includes sustainability as one of its key performance targets", "alongside and equal to time, cost, risk, benefits, scope and quality" [peoplecert2023].
- **Principles.** PRINCE2 states seven principles: ensure continued business justification, learn from experience, define roles, responsibilities and relationships, manage by stages, manage by exception, focus on products, and tailor to suit the project [wikipedia-prince2].

## Product-based planning

The principle *focus on products* is applied by product-based planning. The manual of 2009 describes that technique as "a four-step technique leading to a comprehensive plan based on creation and delivery of required outputs" [apm2017]. The technique produces four items [apm2017]:

- **Project product description.** A product description of the final output of the project.
- **Product breakdown structure.** "A PBS is a hierarchical decomposition of the products that the project is required to generate in order to develop the proposed solution" [apm2017].
- **Product descriptions.** One description for each element of the breakdown structure, including its quality requirements and the standards applied [apm2017]. "A product description is a description of what a deliverable is" [prince2wiki-pd]. A description states the scope and the elements of the product, the way and the skills to make it, the expected quality and its tolerance, and the responsibilities [prince2wiki-pd].
- **Product flow diagram.** A diagram "which shows the order in which the elements are created and the dependencies between them" [apm2017].

The activities come only after the products. In the planning steps of PRINCE2, as the APM guidance presents them, the step *defining and analysing products* precedes the step *identifying activities and dependencies* [apm2017]. The product flow diagram, or a work breakdown structure, then "identifies the work that needs to be done to generate each product" [apm2017].

Products fall into two kinds. **Management products**, such as the business case, the controls and the quality plans, serve the management of the project. **Specialist products** are the items and information delivered by the project [apm2017]. The management products "are only used for the 'high-level' management of the project" [wikipedia-prince2].

The criteria of acceptance are stated at two levels. A product description states the quality requirements of its product, and the final acceptance criteria of the project are defined in a quality plan [apm2017].

## Stages, tolerances and exception

- **Management stages.** "The project is planned and controlled on a stage by stage basis." The passage from one stage to the next reviews the business case, the risks and the plans [wikipedia-prince2].
- **Tolerances.** PRINCE2 7 sets tolerances on seven performance targets: scope, time, risk, quality, benefits, cost and sustainability [wikipedia-prince2].
- **Management by exception.** A level of management works within its tolerances "only as long as they are not forecast to be exceeded". Otherwise, the issue is escalated to the level above [wikipedia-prince2].

## Roles

"Roles are separated from individuals, who may take on multiple roles or share a role" [wikipedia-prince2]. The roles sit on four layers [prince2wiki-org]:

| Layer | Roles | Responsibility |
| --- | --- | --- |
| Business | the commissioning organization | commissions the project |
| Direction | the project board: executive, senior user, senior supplier | the board is "accountable for the overall direction and success of the project"; the senior user is "responsible for ensuring the project delivers products meeting user requirements" |
| Managing | the project manager | "responsible for the day-to-day management of the project"; authorises work packages to the team managers [wikipedia-prince2] |
| Delivery | the team managers | "responsible for managing specific project elements on a day-to-day basis" |

## Bearing on `horai`

- An [aim](../adr/aims-and-targets.md) of `horai` on a deliverable type states the typical acceptance criteria of the deliverables that name it. The decision on aims grounds the aim on PRINCE2: a party evaluates a role on its deliverables, against criteria imposed by the party, as a product description states the quality criteria of a product. Each deliverable that names an aim takes the typical acceptance criteria of that aim. The two methods place the acceptance by the party differently. In PRINCE2, the customer accepts the product once its acceptance criteria are met. In `horai`, when a deliverable is handed to a party, the acceptance by that party is itself one of the criteria.
- The two descriptions differ in scope. A product description of PRINCE2 describes one product of one project. An aim of `horai` describes a deliverable type once, for every deliverable of that type that names the aim.
- A work package of `horai` states its [output](../adr/answers-decisions-and-outputs.md) or a question, with its optional [acceptance criteria](../adr/stores-of-actions-and-task-life.md), each criterion an observable state. A product of PRINCE2 is likewise planned before the activities that make it. In PRINCE2, a project manager authorises a work package to a team manager. In `horai`, the agent commits a work package at the planning of the cycle that commits the work packages, the round planning by default.
- The product flow diagram orders the products of one project by their dependencies. That order corresponds to the graph of the dependencies between work packages, not to the graph of production, which the note on [critical path and theory of constraints](critical-path-and-constraints.md) separates from it.
- The specialist products of PRINCE2 correspond to the deliverables and the intermediate outputs of `horai`. The management products correspond to the [management outputs](../adr/roles-outputs-and-activities.md), such as the plan of a round, whose work is charged to the [overhead](../adr/stores-of-actions-and-task-life.md).
- The time box of a question task escalates the exhaustion of its budget to a decision of the agent, as management by exception escalates a breach of a tolerance. The two differ in the condition of the escalation. PRINCE2 escalates when a tolerance is forecast to be exceeded. `horai` holds the task once the time spent reaches the budget, until the agent renews the budget or closes the task, as the decision on [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) states.
- The term *stage* names a management stage of PRINCE2: a period of a project closed by a decision of the board. `horai` has no stage. The decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) retires the stage of a deliverable type, and states the way of a deliverable as its roadmap of [milestones](../kernel/objects/milestone.md#^milestone).

## Sources

- [wikipedia-prince2] [Wikipedia - PRINCE2](https://en.wikipedia.org/wiki/PRINCE2)
- [peoplecert2023] PeopleCert, "PRINCE2 7: a new chapter in a well-told story", 2023, <https://www.peoplecert.org/news-and-announcements/2023/Prince2-7-new-chapter>
- [apm2017] APM and INCOSE UK, Systems Thinking Specific Interest Group, *Fusion Point Guidance – Product Based Planning*, issue 1, March 2017, quoting *Managing Successful Projects with PRINCE2*, 2009, <https://www.apm.org.uk/media/xerbub5p/product-based-planning-se-pm-fusion-point-guidance.pdf>
- [prince2wiki-pd] PRINCE2 Wiki, "Product description", <https://prince2.wiki/management-products/product-description/>
- [prince2wiki-org] PRINCE2 Wiki, "Organizing", <https://prince2.wiki/practices/organizing/>
