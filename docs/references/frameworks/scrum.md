---
tags:
  - reference
index: "[Frameworks](docs/references/frameworks/_index.md)"
aliases:
  - Scrum
---
# Scrum

> [!QUESTION] Goal: how does Scrum answer the fundamental questions of the model, on its own terms?

Scrum is "a lightweight framework that helps people, teams and organizations generate value through adaptive solutions for complex problems". Ken Schwaber and Jeff Sutherland developed it in the early 1990s. Scrum has its roots in software product development, and its authors report that it is used in other domains of complex work. The primary source of this note is the Scrum Guide of November 2020. That guide "contains the definition of Scrum" [schwaber2020]. A citation of the Scrum Guide of November 2017 marks an element that the 2020 guide removed or reworded.

## Overview

| Question                                    | Strategy of the framework                                                                                                                                        |
| ------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Q0. Scope and variation](#^scope) | addresses complex problems through one small team, with features of variation tied to the skills, the number of teams and the Definition of Done |
| [O1. Actors and authority](#^scrum-team) | forms one Scrum Team of a Product Owner, a Scrum Master and Developers, and gives the ordering to the Product Owner and the selection and sizing to the Developers |
| [O2. Ends](#^ends)                          | sets a long-term Product Goal and one Sprint Goal per Sprint, measures progress against the commitment of each artifact, and gives each accountability a mission |
| [O3. Outputs](#^outputs)                    | produces a product in usable Increments                                                                                                                          |
| [O4. Units of work](#^units-of-work) | partly: decomposes the Product Backlog into items and work items of one day or less, with no milestones |
| [O5. Units of time](#^sprint)               | divides time into Sprints of fixed length of one month or less, each holding four timeboxed events                                                               |
| [O6. Resources and conditions](#^resources) | partly: consumes the skills, cost and effort of the Scrum Team, under conditions set by the organization and the team |
| [O7. Relations](#^relations)                | partly: links each goal to its artifact as a commitment and each Increment to all prior Increments, with no dependency between items |
| [O8. Attributes](#^attributes)              | partly: gives a Product Backlog item a description, an order and a size |
| [O9. States and events](#^states)           | moves items, Increments, goals and Sprints between states within the Scrum events                                                                                |
| [D1. Cadence](#^cadence)                    | plans each Sprint at Sprint Planning and each working day at the Daily Scrum                                                                                     |
| [D2. Capacity](#^capacity)                  | partly: capacity enters the forecast of a Sprint, with no measure or unit |
| [D3. Estimation](#^sizing) | partly: sizes items by the Developers who do the work and forecasts a Sprint from past performance, with no estimate of worth |
| [D4. Portfolio](#^portfolio) | partly: lets a Scrum Team take on the next Product Goal only after it fulfills or abandons the current Product Goal |
| [D5. Allocation](#^allocation) | partly: makes the Scrum Team responsible for all product-related activities, with no division of capacity among them, even when the demand exceeds it |
| [D6. Placement](#^placement)                | partly: fixes the position of each event in the Sprint, and leaves the rest of the time to the Scrum Team |
| [D7. Commitment and intake](#^commitment) | partly: lets the Developers select what a forecast shows to fit a Sprint, holds the Sprint Goal fixed, and renegotiates scope with the Product Owner, with no deadlines |
| [D8. Ordering and work in progress](#^ordering) | partly: lets the Product Owner order the Product Backlog and holds one Product Goal at a time, with no other limit on work in progress |
| [D9. Termination and acceptance](#^definition-of-done) | ends an item when it meets the Definition of Done, held by the Developers, and a Sprint at its fixed length or at its cancellation |
| [D10. Coordination](#^self-management)      | coordinates a self-managing team at the Daily Scrum, with impediments removed by the Scrum Master                                                                |
| [D11. Maintenance](#^maintenance)           | partly: keeps quality from decreasing during the Sprint, and holds each Increment to the Definition of Done |
| [D12. Adaptation](#^adaptation)             | inspects and adapts at every event, and inspects each whole Sprint at the Sprint Review and the Sprint Retrospective                                             |
| [D13. Risk](#^risk) | partly: controls risk through short Sprints and frequent inspection, with no treatment of individual risks |
| [R1. Records and views](#^records) | keeps the three artifacts transparent and visible, and presents the Increment at the Sprint Review |

## Q0. Scope and variation

Scrum addresses **complex problems**, in which "what will happen is unknown". Its "fundamental unit" is a small team of people, the [Scrum Team](#^scrum-team). The framework is "purposefully incomplete, only defining the parts required to implement Scrum theory". The patterns and processes that fit within it "are context sensitive and differ widely between Scrum uses", so the guide leaves them out [schwaber2020]. ^scope

The situations of Scrum vary along the following features, each of which turns on one part of Scrum:

- **Domain of work.** The skills needed by the [Developers](#^developers) "will vary with the domain of work". The attributes of [Product Backlog items](#^product-backlog) and the elements inspected at the [Sprint Retrospective](#^sprint-retrospective) "often vary with the domain of work" [schwaber2020].
- **Number of Scrum Teams.** A Scrum Team typically counts 10 or fewer people, and a team that grows too large "should consider reorganizing into multiple cohesive Scrum Teams, each focused on the same product" [schwaber2020]. The elements shared by these teams are stated under [coordination](#^teams).
- **Standards of the organization.** The organization or the Scrum Team sets the [Definition of Done](#^definition-of-done) [schwaber2020].

## O1. Actors and authority

The **Scrum Team** "consists of one Scrum Master, one Product Owner, and Developers". Within it, "there are no sub-teams or hierarchies". The team is **cross-functional**: its members "have all the skills necessary to create value each Sprint". The team is also [self-managing](#^self-management) [schwaber2020]. ^scrum-team

Scrum names three **accountabilities** within the Scrum Team, filled as follows [schwaber2020]:

- The **Developers** are "the people in the Scrum Team that are committed to creating any aspect of a usable Increment each Sprint". The word "developers" also covers researchers, analysts, scientists and other specialists [schwaber2020]. ^developers
- The **Product Owner** "is one person, not a committee". The Product Owner may delegate the management of the [Product Backlog](#^product-backlog) to others, and "remains accountable" [schwaber2020].
- The **Scrum Master** is one of the "true leaders who serve the Scrum Team and the larger organization" [schwaber2020].

The mission of each accountability is stated under [missions](#^missions).

Three further actors stand outside the Scrum Team:

- **Stakeholders** inspect the results of each [Sprint](#^sprint) with the Scrum Team. The Product Owner "may represent the needs of many stakeholders in the Product Backlog" [schwaber2020].
- The **organization** sets [conditions](#^conditions) on the work of the Scrum Team [schwaber2020].
- **Other people** may be invited to [Sprint Planning](#^sprint-planning) "to provide advice" [schwaber2020].

Each actor holds the following decisions, linked to the questions that state them: ^authority

- The Product Owner orders the [Product Backlog](#^ordering) and develops the [Product Goal](#^missions). Those wanting to change the Product Backlog must [convince the Product Owner](#^intake-rule), and the Product Owner may [cancel a Sprint](#^termination). "For Product Owners to succeed, the entire organization must respect their decisions" [schwaber2020].
- The Developers [select the items of a Sprint](#^commitment), [size them](#^sizing), create the [Sprint Backlog](#^missions) and decide [how to turn the items into Increments](#^ordering).
- The Scrum Team assigns the work among its members, under [self-management](#^self-management). The Scrum Team also defines the [Sprint Goal](#^sprint-planning), and creates the [Definition of Done](#^definition-of-done) when the organization sets none.
- The organization may set the [Definition of Done](#^definition-of-done) as one of its standards.
- Scrum assigns no decision to the stakeholders, who inspect the results at the [Sprint Review](#^sprint-review) (absent from a full reading of [schwaber2020]).

## O2. Ends

The end of the work is value: Scrum "helps people, teams and organizations generate value" [schwaber2020]. ^ends

Scrum names a long-term goal and a goal for each Sprint:

- The **Product Goal** "describes a future state of the product which can serve as a target for the Scrum Team to plan against". The Product Goal "is the long-term objective for the Scrum Team" [schwaber2020].
- The **Sprint Goal** "is the single objective for the Sprint". The Sprint Goal "communicates why the Sprint is valuable to stakeholders". The Sprint Goal also "creates coherence and focus, encouraging the Scrum Team to work together rather than on separate initiatives" [schwaber2020]. ^sprint-goal

The criteria of progress are the **commitments**, one in each [artifact](#^artifacts). Each commitment provides information "against which progress can be measured". The Product Goal is the commitment of the [Product Backlog](#^product-backlog), the Sprint Goal that of the [Sprint Backlog](#^sprint-backlog), and the [Definition of Done](#^definition-of-done) that of the [Increment](#^increment) [schwaber2020]. ^commitments

Each accountability carries a mission: ^missions

- The Scrum Team as a whole "is accountable for creating a valuable, useful Increment every Sprint". The Scrum Team "is responsible for all product-related activities from stakeholder collaboration, verification, maintenance, operation, experimentation, research and development, and anything else that might be required" [schwaber2020].
- The Developers are "always accountable for" four tasks [schwaber2020]:
  - "Creating a plan for the Sprint, the Sprint Backlog";
  - "Instilling quality by adhering to a Definition of Done";
  - "Adapting their plan each day toward the Sprint Goal";
  - "Holding each other accountable as professionals".
- The Product Owner "is accountable for maximizing the value of the product resulting from the work of the Scrum Team". The Product Owner is also accountable for "developing and explicitly communicating the Product Goal" and for "creating and clearly communicating Product Backlog items" [schwaber2020]. Two further accountabilities of the Product Owner are stated under [ordering](#^ordering) and [records](#^records).
- The Scrum Master "is accountable for establishing Scrum as defined in the Scrum Guide" and "for the Scrum Team's effectiveness" [schwaber2020]. The services of the Scrum Master are stated under [impediments](#^impediments) and [services of the Scrum Master](#^services).

## O3. Outputs

The work produces a **product** and its Increments [schwaber2020]: ^outputs

> "A product is a vehicle to deliver value. It has a clear boundary, known stakeholders, well-defined users or customers. A product could be a service, a physical product, or something more abstract." [schwaber2020]

- An **Increment** "is a concrete stepping stone toward the Product Goal". To provide value, an Increment "must be usable" [schwaber2020]. ^increment
- Several Increments may be created within one Sprint. An Increment may be delivered to stakeholders before the end of the Sprint, and "the [Sprint Review](#^sprint-review) should never be considered a gate to releasing value" [schwaber2020].

The three **Scrum artifacts** "represent work or value": the [Product Backlog](#^product-backlog), the [Sprint Backlog](#^sprint-backlog) and the Increment [schwaber2020]. The two backlogs are treated under [records](#^records). ^artifacts

## O4. Units of work

Partly addressed: the work decomposes into the following units, from the largest to the smallest: ^units-of-work

- The **Product Backlog** is "an emergent, ordered list of what is needed to improve the product", and "the single source of work undertaken by the Scrum Team". Its unit is the **Product Backlog item** [schwaber2020]. ^product-backlog
- **Product Backlog refinement** "is the act of breaking down and further defining Product Backlog items into smaller more precise items". Refinement is "an ongoing activity" [schwaber2020].
- At [Sprint Planning](#^sprint-planning), the Developers plan the work for each selected item. "This is often done by decomposing Product Backlog items into smaller work items of one day or less" [schwaber2020]. ^decomposition

The [Sprint](#^sprint) is also a unit of work: "each Sprint may be considered a short project" [schwaber2020].

Scrum defines no milestone within the work toward a Product Goal, nor any order of milestones (absent from a full reading of [schwaber2020]).

Scrum calls refinement and maintenance "activities", whereas the fundamental questions use "activity" for a unit into which work decomposes [schwaber2020].

## O5. Units of time

**Sprints** "are fixed length events of one month or less". A new Sprint "starts immediately after the conclusion of the previous Sprint". The Sprint is "a container for all other events" [schwaber2020]. ^sprint

The Sprint contains four formal **Scrum events**, each limited by a **timebox** [schwaber2020]:

| Event | Timebox for a Sprint of one month |
| --- | --- |
| [Sprint Planning](#^sprint-planning) | at most eight hours |
| [Daily Scrum](#^daily-scrum) | 15 minutes, every working day |
| [Sprint Review](#^sprint-review) | at most four hours |
| [Sprint Retrospective](#^sprint-retrospective) | at most three hours |

In a shorter Sprint, each event other than the Daily Scrum is "usually shorter". The Scrum Master ensures "that all Scrum events take place and are positive, productive, and kept within the timebox" [schwaber2020].

The 2020 guide uses the term "timebox" but does not define it (absent from a full reading of [schwaber2020]). The 2017 guide defined it: "every event has a maximum duration" [schwaber2017].

## O6. Resources and conditions

Partly addressed: the work consumes the skills of the Scrum Team. Scrum engages people "who collectively have all the skills and expertise to do the work and share or acquire such skills as needed". Each Sprint also consumes cost and effort, since shorter Sprints "limit risk of cost and effort to a smaller time frame". Scrum states the effect of a sustainable pace: "working in Sprints at a sustainable pace improves the Scrum Team's focus and consistency" [schwaber2020]. ^resources

The guide states two conditions on the organization and the team: ^conditions

- The Scrum Team is "structured and empowered by the organization to manage their own work" [schwaber2020].
- "Adaptation becomes more difficult when the people involved are not empowered or self-managing" [schwaber2020].

The organization must also respect the decisions of the Product Owner, as stated under [authority](#^authority).

Scrum names neither the energy of the people nor any external resource consumed by the work (absent from a full reading of [schwaber2020]).

## O7. Relations

Partly addressed: the relations between the goals and the artifacts are the [commitments](#^commitments). The other relations are the following: ^relations

- The Product Goal "is in the Product Backlog", and "the rest of the Product Backlog emerges to define 'what' will fulfill the Product Goal" [schwaber2020].
- At Sprint Planning, the attendees discuss "the most important Product Backlog items and how they map to the Product Goal" [schwaber2020].
- The **Sprint Backlog** "is composed of the Sprint Goal (why), the set of Product Backlog items selected for the Sprint (what), as well as an actionable plan for delivering the Increment (how)" [schwaber2020]. ^sprint-backlog
- Each Increment "is additive to all prior Increments and thoroughly verified, ensuring that all Increments work together" [schwaber2020]. ^verification

Scrum defines no dependency and no waiting between Product Backlog items (absent from a full reading of [schwaber2020]).

## O8. Attributes

Partly addressed: the attributes of a Product Backlog item are added by refinement, "such as a description, order, and size" [schwaber2020]. The order is fixed by the Product Owner, as stated under [ordering](#^ordering). The size is fixed by the Developers, as stated under [sizing](#^sizing). ^attributes

The 2017 guide listed the attributes as "a description, order, estimate, and value" [schwaber2017]. The 2020 list is open, since it begins with "such as". The 2020 list names size in place of estimate, and does not mention value [schwaber2020].

Scrum names no deadline and no class of service for a Product Backlog item (absent from a full reading of [schwaber2020]).

## O9. States and events

Scrum uses the word "event" for a timeboxed occasion such as the Daily Scrum, whereas the fundamental questions use it for what changes the state of an entity [schwaber2020]. The state of each entity changes as follows: ^states

- When a Product Backlog item "can be Done by the Scrum Team within one Sprint", it is "deemed ready for selection in a Sprint Planning event". At Sprint Planning, the item may be [selected](#^commitment) into the Sprint Backlog. The item becomes [Done](#^definition-of-done), or else "returns to the Product Backlog for future consideration" [schwaber2020].
- "The moment a Product Backlog item meets the Definition of Done, an Increment is born". "The sum of the Increments is presented at the Sprint Review" [schwaber2020].
- The Sprint Goal is [defined at Sprint Planning](#^sprint-planning) and "then added to the Sprint Backlog". The Sprint Goal may become obsolete [schwaber2020].
- A Sprint opens and closes with the events placed under [placement](#^placement), or ends early under [termination](#^termination).
- A Product Goal is fulfilled or abandoned, as stated under [portfolio](#^portfolio).

## D1. Cadence

"Scrum provides cadence in the form of its five events". "Events are used in Scrum to create regularity and to minimize the need for meetings not defined in Scrum" [schwaber2020]. Two of these events plan the work: ^cadence

- **Sprint Planning** "initiates the Sprint by laying out the work to be performed for the Sprint". The plan "is created by the collaborative work of the entire Scrum Team". Sprint Planning addresses three topics: "Why is this Sprint valuable?", "What can be Done this Sprint?" and "How will the chosen work get done?". For the first topic, the Product Owner proposes how the product could gain value, and the Scrum Team defines the Sprint Goal [schwaber2020]. The second topic is stated under [commitment](#^commitment), and the third under [decomposition](#^decomposition). ^sprint-planning
- The **Daily Scrum** serves "to inspect progress toward the Sprint Goal and adapt the Sprint Backlog as necessary, adjusting the upcoming planned work". The Daily Scrum is an event for the Developers, and it "produces an actionable plan for the next day of work". The Developers "can select whatever structure and techniques they want" for it [schwaber2020]. ^daily-scrum

The bound on the length of the Sprint has a stated reason. "Sprints enable predictability by ensuring inspection and adaptation of progress toward a Product Goal at least every calendar month". When the horizon of a Sprint "is too long the Sprint Goal may become invalid, complexity may rise, and risk may increase". Shorter Sprints "can be employed to generate more learning cycles" [schwaber2020]. ^cadence-length

The Sprint Review and the Sprint Retrospective inspect each Sprint as a whole, as stated under [adaptation](#^adaptation). The Product Goal has no planning event of its own (absent from a full reading of [schwaber2020]).

## D2. Capacity

Partly addressed: capacity is one of three facts known to the Developers that enter the [forecast of a Sprint](#^forecast) [schwaber2020]. ^capacity

Scrum gives no measure or unit of capacity (absent from a full reading of [schwaber2020]).

## D3. Estimation

Partly addressed: "The Developers who will be doing the work are responsible for the sizing". The Product Owner "may influence the Developers by helping them understand and select trade-offs" [schwaber2020]. The 2017 guide assigned "all estimates" to the Development Team, where the 2020 guide speaks of sizing [schwaber2017]. ^sizing

The Developers forecast how much can be completed within a Sprint. "The more the Developers know about their past performance, their upcoming capacity, and their Definition of Done, the more confident they will be in their Sprint forecasts" [schwaber2020]. ^forecast

Forecasting practices such as "burn-downs, burn-ups, or cumulative flows" are "proven useful" but "do not replace the importance of empiricism". The reason is empirical: "Only what has already happened may be used for forward-looking decision making" [schwaber2020]. ^forecasting-practices

At Sprint Planning, the Product Owner proposes how the product could gain value, as stated under [cadence](#^sprint-planning). Scrum gives no estimate of the worth of a Product Backlog item, and no calibration of such an estimate (absent from a full reading of [schwaber2020]).

## D4. Portfolio

Partly addressed: a Scrum Team "must fulfill (or abandon) one objective before taking on the next" [schwaber2020]. The limit of one Product Goal at a time is stated under [work in progress](#^wip). The Product Owner develops the Product Goal, as stated under [missions](#^missions). The cancellation of a Sprint is stated under [termination](#^termination). ^portfolio

Scrum gives no rule for choosing the next Product Goal, or for choosing among products (absent from a full reading of [schwaber2020]). Scrum distinguishes no endeavor on an asset from an endeavor on a deliverable (absent from a full reading of [schwaber2020]).

## D5. Allocation

Partly addressed: the categories of work are the product-related activities listed under [missions](#^missions) as responsibilities of the Scrum Team. ^allocation

Scrum states no division of capacity among these activities (absent from a full reading of [schwaber2020]). The selection of the work that fits a Sprint is stated under [commitment](#^commitment). Scrum gives no rule for dividing the capacity when the demand exceeds it (absent from a full reading of [schwaber2020]). The 2017 guide stated that refinement "usually consumes no more than 10% of the capacity of the Development Team" [schwaber2017].

## D6. Placement

Partly addressed: Sprint Planning opens the Sprint, as stated under [cadence](#^sprint-planning). The Sprint Review "is the second to last event of the Sprint", and the Sprint Retrospective "concludes the Sprint". The Daily Scrum "is held at the same time and place every working day of the Sprint". "Optimally, all events are held at the same time and place to reduce complexity" [schwaber2020]. ^placement

The Scrum Team places the rest of the time in the Sprint, under [self-management](#^self-management). No rule places a category of work at a given time within the Sprint (absent from a full reading of [schwaber2020]).

## D7. Commitment and intake

Partly addressed: at Sprint Planning, "through discussion with the Product Owner, the Developers select items from the Product Backlog to include in the current Sprint". The Scrum Team may refine these items while selecting them. As a commitment by the Developers, the Sprint Goal "provides flexibility in terms of the exact work needed to achieve it". The Sprint Goal "must be finalized prior to the end of Sprint Planning" [schwaber2020]. ^commitment

During the Sprint, the plan changes under the following rules:

- "No changes are made that would endanger the Sprint Goal" [schwaber2020].
- "The Product Backlog is refined as needed" [schwaber2020].
- "The Sprint Backlog is updated throughout the Sprint as more is learned" [schwaber2020].
- "Scope may be clarified and renegotiated with the Product Owner as more is learned" [schwaber2020].
- When the work "turns out to be different than they expected", the Developers "collaborate with the Product Owner to negotiate the scope of the Sprint Backlog within the Sprint without affecting the Sprint Goal" [schwaber2020].

Work enters the Product Backlog through the Product Owner. "Those wanting to change the Product Backlog can do so by trying to convince the Product Owner" [schwaber2020]. ^intake-rule

The fit of the selected work to the capacity rests on the [forecast of a Sprint](#^forecast). No deadline of an item enters the selection (absent from a full reading of [schwaber2020]). Scrum gives no rule for dropping a Product Backlog item, and none for a fault that needs an urgent repair (absent from a full reading of [schwaber2020]).

Scrum uses the word "commitment" for the goal or standard contained in each artifact, whereas the fundamental questions use it for the work promised for an iteration [schwaber2020].

## D8. Ordering and work in progress

Partly addressed: "Ordering Product Backlog items" is an accountability of the Product Owner. The decisions of the Product Owner "are visible in the content and ordering of the Product Backlog" [schwaber2020]. ^ordering

Within the Sprint, how a selected item is turned into an Increment "is at the sole discretion of the Developers". "No one else tells them how to turn Product Backlog items into Increments of value" [schwaber2020].

The 2020 guide states no explicit criterion for the order of the Product Backlog (absent from a full reading of [schwaber2020]). The 2017 guide stated one: "Ordering the items in the Product Backlog to best achieve goals and missions" [schwaber2017]. Scrum prescribes no order among the tasks of a Sprint (absent from a full reading of [schwaber2020]).

Scrum limits work in progress at the level of the Product Goal and at the level of the Sprint: ^wip

- A Scrum Team is focused on "one objective at a time, the Product Goal" [schwaber2020].
- Each Sprint has a single [Sprint Goal](#^sprint-goal), and the [Sprints](#^sprint) follow one another.

Scrum sets no limit on the number of Product Backlog items or work items in progress within a Sprint (absent from a full reading of [schwaber2020]).

## D9. Termination and acceptance

A Product Backlog item is **Done** when it meets the **Definition of Done**. The Definition of Done "is a formal description of the state of the Increment when it meets the quality measures required for the product". "Work cannot be considered part of an Increment unless it meets the Definition of Done". When an item does not meet it, the item "cannot be released or even presented at the Sprint Review" [schwaber2020]. ^definition-of-done

The Definition of Done comes from the organization or from the Scrum Team:

- If the Definition of Done is part of the standards of the organization, "all Scrum Teams must follow it as a minimum" [schwaber2020].
- Otherwise, "the Scrum Team must create a Definition of Done appropriate for the product" [schwaber2020].

Several Scrum Teams that work on one product "must mutually define and comply with the same Definition of Done" [schwaber2020].

"The Developers are required to conform to the Definition of Done" [schwaber2020]. The outcome of the Sprint is inspected by the Scrum Team and the stakeholders at the [Sprint Review](#^sprint-review). Scrum names no actor who accepts an Increment (absent from a full reading of [schwaber2020]).

A Sprint stops at the end of its fixed length. A Sprint "could be cancelled if the Sprint Goal becomes obsolete", and "only the Product Owner has the authority to cancel the Sprint" [schwaber2020]. ^termination

The 2017 guide gave four further rules:

- Once a Sprint begins, its duration "cannot be shortened or lengthened" [schwaber2017].
- The events other than the Sprint "may end whenever the purpose of the event is achieved" [schwaber2017].
- After a cancellation, the Done items are reviewed, and "all incomplete Product Backlog Items are re-estimated and put back on the Product Backlog" [schwaber2017].
- After a cancellation, "if part of the work is potentially releasable, the Product Owner typically accepts it" [schwaber2017].

The 2020 guide states none of these four rules (absent from a full reading of [schwaber2020]).

## D10. Coordination

The Scrum Team is **self-managing**, "meaning they internally decide who does what, when, and how" [schwaber2020]. ^self-management

The Developers coordinate at the Daily Scrum. Daily Scrums "improve communications, identify impediments, promote quick decision-making, and consequently eliminate the need for other meetings". The Developers "often meet throughout the day for more detailed discussions about adapting or re-planning the rest of the Sprint's work". When the Product Owner or the Scrum Master works on items of the Sprint Backlog, they participate "as Developers" [schwaber2020].

The Scrum Master removes the obstacles to the work of the Scrum Team, through two services: ^impediments

- "Causing the removal of impediments to the Scrum Team's progress" [schwaber2020].
- "Removing barriers between stakeholders and Scrum Teams" [schwaber2020].

Several Scrum Teams that work on one product "should share the same Product Goal, Product Backlog, and Product Owner" [schwaber2020]. These Scrum Teams also share one [Definition of Done](#^definition-of-done). ^teams

## D11. Maintenance

Partly addressed: during the Sprint, "quality does not decrease" [schwaber2020]. Maintenance and operation count among the activities listed under [missions](#^missions). The [Definition of Done](#^definition-of-done) holds the quality measures required for the product. Each Increment is verified with all prior Increments, as stated under [relations](#^verification). ^maintenance

Scrum gives no separate procedure for keeping existing outputs at their standard (absent from a full reading of [schwaber2020]).

## D12. Adaptation

Scrum is "founded on empiricism". "Each event in Scrum is a formal opportunity to inspect and adapt Scrum artifacts". "Empiricism asserts that knowledge comes from experience and making decisions based on what is observed". The artifacts and the progress toward goals "must be inspected frequently and diligently to detect potentially undesirable variances or problems". When a process deviates "outside acceptable limits" or the product is unacceptable, the process or the materials "must be adjusted". The adjustment "must be made as soon as possible to minimize further deviation". "A Scrum Team is expected to adapt the moment it learns anything new through inspection" [schwaber2020]. ^adaptation

Two events inspect the Sprint as a whole:

- The **Sprint Review** serves "to inspect the outcome of the Sprint and determine future adaptations". The Scrum Team presents its results to key stakeholders, and "progress toward the Product Goal is discussed". The attendees "review what was accomplished in the Sprint and what has changed in their environment". "Based on this information, attendees collaborate on what to do next". "The Product Backlog may also be adjusted to meet new opportunities". The Sprint Review "is a working session", and the Scrum Team "should avoid limiting it to a presentation" [schwaber2020]. ^sprint-review
- The **Sprint Retrospective** serves "to plan ways to increase quality and effectiveness". The Scrum Team inspects how the last Sprint went "with regards to individuals, interactions, processes, tools, and their Definition of Done". "Assumptions that led them astray are identified and their origins explored". "The most impactful improvements are addressed as soon as possible", and they "may even be added to the Sprint Backlog for the next Sprint" [schwaber2020]. The 2017 guide required the Sprint Backlog to include "at least one high priority process improvement identified in the previous Retrospective meeting" [schwaber2017]. ^sprint-retrospective

Past performance enters the [forecast of a Sprint](#^forecast).

## D13. Risk

Partly addressed: "Scrum employs an iterative, incremental approach to optimize predictability and to control risk" [schwaber2020]. ^risk

Scrum treats uncertain events through four elements stated under other questions:

- the bound on the length of the Sprint, stated under [cadence](#^cadence-length);
- the limit of the risk of cost and effort to the time frame of a short Sprint, stated under [resources](#^resources);
- the frequent inspection that detects undesirable variances, stated under [adaptation](#^adaptation);
- the cancellation of a Sprint whose goal becomes obsolete, stated under [termination](#^termination).

Scrum gives no procedure to identify, record or rate an individual uncertain event (absent from a full reading of [schwaber2020]).

## R1. Records and views

The records of Scrum are its artifacts. "With Scrum, important decisions are based on the perceived state of its three formal artifacts". The artifacts "are designed to maximize transparency of key information". **Transparency** requires that "the emergent process and work must be visible to those performing the work as well as those receiving the work" [schwaber2020]. ^records

- The Product Owner is accountable for "ensuring that the Product Backlog is transparent, visible and understood" [schwaber2020].
- The Sprint Backlog "is a plan by and for the Developers". The Sprint Backlog is "a highly visible, real-time picture of the work that the Developers plan to accomplish during the Sprint". The Sprint Backlog "should have enough detail that they can inspect their progress in the Daily Scrum" [schwaber2020].
- The Definition of Done "creates transparency by providing everyone a shared understanding of what work was completed as part of the Increment" [schwaber2020].

The artifacts are also the views of Scrum. The Increment is presented to the stakeholders at the [Sprint Review](#^sprint-review), and forecasting practices such as burn-downs are stated under [estimation](#^forecasting-practices). Scrum prescribes no form for these views, such as a board or a chart (absent from a full reading of [schwaber2020]).

The 2017 guide described two records of remaining work:

- "The total work remaining to reach a goal can be summed", and the Product Owner tracked it "at least every Sprint Review" [schwaber2017].
- "The total work remaining in the Sprint Backlog can be summed", and the Development Team tracked it "at least for every Daily Scrum" [schwaber2017].

The 2020 guide keeps neither record (absent from a full reading of [schwaber2020]).

## Aspects outside the questions

- **Scrum Values.** "Successful use of Scrum depends on people becoming more proficient in living five values: Commitment, Focus, Openness, Respect, and Courage". These values "give direction to the Scrum Team with regard to their work, actions, and behavior" [schwaber2020].
- **Lean thinking.** Scrum is founded on lean thinking as well as on empiricism, and "lean thinking reduces waste and focuses on the essentials" [schwaber2020].
- **Scrum as a whole.** "The Scrum framework, as outlined herein, is immutable". "While implementing only parts of Scrum is possible, the result is not Scrum" [schwaber2020].
- **Container of practices.** Scrum "functions well as a container for other techniques, methodologies, and practices". "Scrum wraps around existing practices or renders them unnecessary" [schwaber2020].
- **Services of the Scrum Master.** The Scrum Master coaches the team members "in self-management and cross-functionality". The Scrum Master helps the Product Owner find "techniques for effective Product Goal definition and Product Backlog management". The Scrum Master leads, trains and coaches the organization "in its Scrum adoption" [schwaber2020]. ^services

## Sources

- [schwaber2020] (pp. 1–13) [Schwaber and Sutherland, 2020, *The Scrum Guide: The Definitive Guide to Scrum: The Rules of the Game*, November 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf)
- [schwaber2017] (pp. 1, 6, 9–17) [Schwaber and Sutherland, 2017, *The Scrum Guide: The Definitive Guide to Scrum: The Rules of the Game*, November 2017](https://scrumguides.org/docs/scrumguide/v2017/2017-Scrum-Guide-US.pdf)
