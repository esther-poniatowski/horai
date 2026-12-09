---
tags:
  - reference
index: "[Frameworks](docs/references/frameworks/_index.md)"
aliases:
  - Kanban Method
  - Kanban
---
# Kanban Method

> [!QUESTION] Goal: how does the Kanban Method answer the fundamental questions of the model, on its own terms?

The **Kanban Method** is "a method for the definition, management and improvement of services that deliver knowledge work". The method addresses "all types of professional services, also referred to as knowledge work", and it is applied on top of an existing way of working. The method "is based on Kanban: Successful Evolutionary Change for Your Technology Business, by David J Anderson, 2010". Kanban University, the "Home" of the method, publishes its official guide. The primary source of this note is that guide, in its version 2.1 of November 2026 [kanbanuniversity2026]. A second guide is the Kanban Guide of December 2020, whose copyright holders are Orderly Disruption Limited and Daniel S. Vacanti, Inc. That guide defines Kanban as "a strategy for optimizing the flow of value through a process that uses a visual, pull-based system". Under each question, this note records the differences of that guide from the Kanban Method [vacanti2020].

## Overview

| Question | Strategy of the framework |
| --- | --- |
| [Q0. Scope and variation](#^scope) | addresses knowledge work as a method added to an existing way of working, with features of variation tied to the scope of application, the maturity and the context |
| [O1. Actors and authority](#^actors) | names customers, stakeholders and the people who provide the service, prescribes no roles, and has the policies agreed jointly by all parties |
| [O2. Ends](#^ends) | partly: aims at meeting the needs and expectations of the customers through smooth and predictable flow, with no aim stated for a single work item |
| [O3. Outputs](#^outputs) | produces work items, each a deliverable or a component of one, grouped by work item type |
| [O4. Units of work](#^units-of-work) | partly: decomposes the work into services, work items of any size and the activities of a workflow, with no rule between the levels and no milestones |
| [O5. Units of time](#^units-of-time) | partly: structures time only by the frequencies of the cadences, with no iteration, horizon or timebox |
| [O6. Resources and conditions](#^resources) | partly: consumes the capacity of a Kanban system, run below full utilization, under the condition of an existing way of working |
| [O7. Relations](#^relations) | partly: links customers to services in a network, and work items to blockers, dependencies, types and classes of service, with no structure of precedence |
| [O8. Attributes](#^attributes) | gives a work item a type, a class of service, a cost of delay and a lead time |
| [O9. States and events](#^states) | moves a work item from option through the commitment point and the activities of the workflow to delivery |
| [D1. Cadence](#^cadences) | holds cadences of meetings and reviews, with frequencies chosen for the context |
| [D2. Capacity](#^capacity) | partly: measures capacity as the maximum number of work items in a Kanban system, with no measure of the time available |
| [D3. Estimation](#^estimation) | partly: forecasts lead times from historical data as a service level expectation, with worth only defined as a cost of delay |
| [D4. Portfolio](#^portfolio) | partly: admits options of any size, up to whole products or projects, to the decision on candidates, with no rule for pausing committed work |
| [D5. Allocation](#^allocation) | allocates capacity to activities, work item types and classes of service, and limits the work that enters when the demand exceeds it |
| [D6. Placement](#^placement) | not addressed |
| [D7. Commitment and intake](#^commitment) | vets options against capacity and urgency, selects them at replenishment, commits at the commitment point, and admits urgent work through the class expedite |
| [D8. Ordering and work in progress](#^ordering) | limits work in progress per state, person, lane, type or system, and pulls new work only on a signal of available capacity |
| [D9. Termination and acceptance](#^termination) | ends an activity by its pull criteria and a work item at delivery, accepted by the customer |
| [D10. Coordination](#^coordination) | coordinates at the Kanban meeting by walking the board, with people self-organizing around the work |
| [D11. Maintenance](#^maintenance) | partly: measures failure demand and treats incidents and bugs as work item types, with no procedure of maintenance |
| [D12. Adaptation](#^adaptation) | adapts through feedback loops and safe-to-fail experiments of small incremental changes |
| [D13. Risk](#^risk) | partly: visualizes risks and reviews them at a Risk Review, with no treatment of individual risks |
| [R1. Records and views](#^records) | records the work on a Kanban board of cards, with policies, metrics and charts of flow |

## Q0. Scope and variation

The Kanban Method addresses **knowledge work**: "Developing goods and services through activities that add to knowledge discovery". Kanban "is not a methodology nor a process framework". The method is instead "a management method or approach that should be applied to an existing process or way of working". "There is never a question of using Kanban versus a given methodology or framework". Its guide calls it "a rather abstract "method without methodology"". The method has been applied to services in the sector of information technology, and in marketing agencies, human resources, media and design services, customer support, product development and education [kanbanuniversity2026]. ^scope

The situations of the Kanban Method vary along the following features, each of which turns on one part of the method:

- **Scope of application.** "The scope of application (e.g., single team, multiple teams, departments, divisions, etc.) can influence the way the method's principles and practices are applied". A team may use "a relatively simple Kanban board with maybe 5 columns", with "a daily held coordination meeting and regular reviews". A department may use "a set of Kanban boards relating to each other, placed at different levels of granularity", and its work in progress "is limited at different levels" [kanbanuniversity2026].
- **Maturity.** "With growing maturity, feedback loops evolve, which in turn advances maturity". The guide encourages building up the [cadences](#^cadences) gradually. The guide refers to the Kanban Maturity Model "for more details on specific implementation by maturity level" [kanbanuniversity2026].
- **Business context and culture.** "There is no "right or wrong" in Kanban, rather more or less appropriate adoption of practices given the business context and cultural environment". The [service delivery principles](#^ends) "may not be utilized early on" by organizations without "a service-oriented or customer service mindset" [kanbanuniversity2026].

The Kanban Guide sets instead "a minimum set of rules for Kanban". In that guide, "Kanban's practices and measures are immutable", and "although implementing only parts of Kanban is possible, the result is not Kanban". Its application "is not limited to any one industry or context". Kanban "can and should be used to augment" other delivery techniques [vacanti2020].

## O1. Actors and authority

The Kanban Method prescribes no role (absent from a full reading of [kanbanuniversity2026]). In the guide, "Methodologies contain prescriptive, defined workflows and processes, including roles, and responsibilities", whereas Kanban "is not a methodology". In the summary figure of the guide, the principle "Start with what you do now" includes "Respecting existing roles, responsibilities & job titles" [kanbanuniversity2026]. ^actors

The method names the following actors:

- The **customer** is "the person, or more likely group of people making the service request and accepting its delivery". Customers "can be internal or external to an organization". When one service requests work from another service of the same organization, the requesting service "can be considered an internal customer of the requested service" [kanbanuniversity2026]. ^customer
- The stakeholders and the "employees responsible for work on the board" agree on the policies with the customers, as stated below [kanbanuniversity2026].
- The people who provide the service self-organize around the work, as stated under [coordination](#^coordination).
- Any individual may take "acts of leadership". Such acts "may be small observations and suggestions for improvement by individuals without organizational leadership roles" [kanbanuniversity2026].

The decisions on the work are held through **explicit policies**, defined as "an explicit description of various agreements that shape how the service delivery works". The policies include rules on replenishment, pull criteria, limits on work in progress, classes of service, and "Meeting times and content". The policies "should be agreed to jointly between all parties involved including customers, stakeholders, and employees responsible for work on the board" [kanbanuniversity2026]. ^policies

The policies should be "sparse", "simple", "well-defined", "visible", "always applied" and "readily changeable by those providing the service". Policies "are not like work instructions freeing people from the burden to make meaningful decisions". Instead, "policies should enable self-organization within the group of people running a Kanban system" [kanbanuniversity2026].

Each actor holds the following decisions, linked to the questions that state them:

- The customer accepts the delivery of a service, as stated under [termination](#^termination).
- The people who agree on the limits on work in progress are stated under [ordering](#^wip-limit).
- The holders of the decisions on replenishment are fixed by the policies stated under [replenishment](#^replenishment).
- The Kanban Method assigns no decision to a named role (absent from a full reading of [kanbanuniversity2026]).

The Kanban Guide names the Kanban system members as the actors who act on the work: "Those who participate in the value delivery of a Kanban system are called Kanban system members". The Kanban Guide names customers, end-users and the organization only as those whose needs define value, as stated under [ends](#^ends) [vacanti2020]. The Kanban Guide uses "members" for the people who deliver the work, whereas the fundamental questions use it for actors distinct from the agent and from the parties [vacanti2020].

The members create the **Definition of Workflow** (DoW), "the explicit shared understanding of flow among Kanban system members within their context". At minimum, the DoW holds six elements, each stated under its question [vacanti2020]: ^dow

- the definition of the work items, stated under [outputs](#^outputs);
- the start and finish points of the work items, stated under [states](#^states);
- the states between those points, stated under [states](#^states);
- the control of work in progress, stated under [ordering](#^ordering);
- explicit policies on how work items flow through each state;
- a service level expectation, stated under [estimation](#^estimation).

The members "often require additional DoW elements such as values, principles, and working agreements depending on the team's circumstances" [vacanti2020].

The Kanban Guide assigns no decision to the customer (absent from a full reading of [vacanti2020]).

## O2. Ends

Partly addressed: Kanban "is intended to help you manage work better and to improve service delivery to the point where you consistently meet customer expectations" [kanbanuniversity2026]. ^ends

The Kanban Method states three **service delivery principles**. The first is "Understand and focus on customer needs and expectations". The second is stated under [coordination](#^coordination), and the third under [adaptation](#^adaptation) [kanbanuniversity2026].

The flow of work has its own end. "The goal of managing the flow of work is to complete work as smoothly and predictably as possible, while maintaining a sustainable pace". "Kanban systems seek to bring demand and capability into balance" [kanbanuniversity2026].

The criteria of these ends are read from the distribution of lead times. "The purpose of managing flow would be to optimize this distribution: by narrowing down the range as much as possible (predictability) and shifting it to the left (timeliness)". A class of service "will often set a [service level expectation](#^sle)" [kanbanuniversity2026]. The Kanban Method uses "predictability" for a property of the lead times of a system, whereas the fundamental questions use it for an attribute of an entity [kanbanuniversity2026].

The Kanban Method states no aim for a single work item, and no hierarchy of aims (absent from a full reading of [kanbanuniversity2026]).

The Kanban Guide states the end as value. "There may be various ways to define value, including consideration of the needs of the customer, the end-user, the organization, and the environment". "Optimization does not necessarily imply maximization". Value optimization seeks "the right balance of effectiveness, efficiency, and predictability" [vacanti2020]. The Kanban Guide defines the three elements as follows:

- "An effective workflow is one that delivers what customers want when they want it" [vacanti2020].
- "An efficient workflow allocates available economic resources as optimally as possible to deliver value" [vacanti2020].
- "A more predictable workflow means being able to accurately forecast value delivery within an acceptable degree of uncertainty" [vacanti2020].

## O3. Outputs

Kanban manages "knowledge work resulting in intangible and virtual goods and services". "When compared to manufacturing, the Kanban Method views inventory as usually intangible or invisible and has much lower direct costs attached" [kanbanuniversity2026]. ^outputs

- A **work item** is "a deliverable or a component thereof resulting from the demand placed at the system that will be worked on by the service". When work items exit the board on the right, "value is delivered to customers" [kanbanuniversity2026].
- The **demand** is "the work requested by a service's customers" [kanbanuniversity2026].
- A **work item type** is "a grouping of work items that behave similarly and follow the same workflow". The types "depend on the demand of the service and will vary in their form and size, specific to each kanban system". "Examples of work item types are information requests, campaigns, incidents, software bugs, product features, whole products, or projects" [kanbanuniversity2026]. ^work-item-types

The Kanban Method uses "deliverable" for any work item delivered to customers, whereas the fundamental questions use it for a class of output distinct from an asset [kanbanuniversity2026].

In the Kanban Guide, work items are "the individual units of value that are moving through the workflow", defined by the members in the [Definition of Workflow](#^dow). The Kanban Guide defines no work item type (absent from a full reading of [vacanti2020]).

## O4. Units of work

Partly addressed: the work decomposes into the following units, from the largest to the smallest: ^units-of-work

- A **service** "starts with a customer request, fulfilled through service delivery, which results in acceptance by the customer". "From a service perspective, a request can scale from a task to the development of a product, project, or initiative" [kanbanuniversity2026]. ^service
- **Service delivery** is "the performance of a series of activities, also known as a workflow, to fulfill customer requests". "A service can be managed by one or more kanban systems" [kanbanuniversity2026].
- Work items "can be of different types and sizes, from tasks to requirements, types of artifacts, (groups of) product features and topics to projects or product packages on higher level boards" [kanbanuniversity2026].
- A **workflow** is "a series of activities, often performed within a kanban service, that results in products or services being delivered". "Usually, the workflow starts with a request and ends with delivery" [kanbanuniversity2026].
- An **activity** is one of the "actions taken in the service delivery workflow that progress a work item to the next step of the knowledge discovery". "One or more activities can be visualized as a column in a kanban board". The activities of a work item type "might be sequential, parallel, or in no particular order" [kanbanuniversity2026]. ^activity

The Kanban Method gives no rule that decomposes a work item of a higher-level board into the work items of a lower-level board (absent from a full reading of [kanbanuniversity2026]). The Kanban Method defines no milestone and no order of milestones (absent from a full reading of [kanbanuniversity2026]).

The Kanban Method uses "activity" for a step of a workflow through which a work item passes, whereas the fundamental questions use it for a unit into which work decomposes [kanbanuniversity2026]. The Kanban Method also uses "service" for a unit of work from a request to its acceptance, whereas the fundamental questions use it for a relation between entities [kanbanuniversity2026].

The Kanban Guide decomposes the work only into work items. The work items flow through the states of a workflow. The Kanban Guide defines no service, activity or level of board (absent from a full reading of [vacanti2020]).

## O5. Units of time

Partly addressed: the only recurring units of time are the frequencies of the [cadences](#^cadences), such as daily, weekly, biweekly or monthly. The duration of a work item in the system is measured as its [lead time](#^lead-time) [kanbanuniversity2026]. ^units-of-time

The Kanban Method defines no iteration, horizon or timebox (absent from a full reading of [kanbanuniversity2026]).

The Kanban Guide requires no regular meeting at all, as stated under [cadence](#^cadences).

## O6. Resources and conditions

Partly addressed: the work consumes the [capacity](#^capacity) of a Kanban system. The method warns against full utilization. "When resources are fully utilized there is no slack in the system and the result is very poor flow". "In Kanban, we limit the WIP to balance utilization and still ensure the flow of work" [kanbanuniversity2026]. ^resources

Knowledge work also suffers from switching: "In knowledge work we also have the issue of context switching that can drastically reduce the effectiveness of workers". The flow of work must keep "a sustainable pace", as stated under [ends](#^ends) [kanbanuniversity2026].

The method presupposes an existing way of working, as stated under [scope](#^scope). The culture of the organization bears on the use of the service delivery principles, as also stated under [scope](#^scope).

The Kanban Method names neither the energy of the people nor any external resource consumed by the work (absent from a full reading of [kanbanuniversity2026]).

The Kanban Guide names "available economic resources", allocated by an efficient workflow, as stated under [ends](#^ends).

## O7. Relations

Partly addressed: the Kanban Method links its entities by the following relations: ^relations

- **Request.** A customer requests a service. The service-oriented paradigm rests on "the idea that your organization is an organic entity consisting of a network of services", and "customer requests flow through this network of services". A requesting service is an [internal customer](#^customer) of the requested service [kanbanuniversity2026].
- **Blockage.** A **blocker** is "something that is impeding the flow of a work item. The blockage could be partial or complete" [kanbanuniversity2026]. ^blocker
- **Waiting and dependency.** "A work item could be waiting for capacity or it could be blocked due to a defect or a dependency". A further delay arises "when a work item has to give way to another work item with higher urgency" [kanbanuniversity2026].
- **Constraint.** A **bottleneck** is "a constrained activity that limits the flow and possible delivery rate of the entire workflow" [kanbanuniversity2026].
- **Composition.** A work item is "a deliverable or a component thereof" [kanbanuniversity2026].
- **Classification.** Each work item belongs to a [work item type](#^work-item-types), and "a Class of Service can apply to one or more work item types" [kanbanuniversity2026].
- **Levels of boards.** The boards of a department relate to each other at different levels of granularity, as stated under [scope](#^scope).

The Kanban Method defines no structure of dependency between work items, such as a precedence (absent from a full reading of [kanbanuniversity2026]). The Kanban Method also uses "waiting" for a work item that waits for capacity, whereas the fundamental questions use it for work that waits on an actor [kanbanuniversity2026].

The Kanban Guide names blocked work, but neither dependency nor bottleneck (absent from a full reading of [vacanti2020]).

## O8. Attributes

A work item carries the following attributes [kanbanuniversity2026]: ^attributes

- **Type.** Each work item has a [work item type](#^work-item-types). In the metaphor of the guide, types "vary in their purpose, size, speed, and passenger or cargo capacity" [kanbanuniversity2026].
- **Class of service.** A class of service is "a specific level of service applied to the treatment of a work item established through a defined set of policies". "The choice of class of service may reflect a relative value, risk, or cost of delay" [kanbanuniversity2026]. ^class-of-service
- **Cost of delay.** The cost of delay is "the rate at which the expected value of a product, initiative, or work item decays as its delivery is delayed". "Cost of delay involves both urgency and impact" [kanbanuniversity2026]. ^cost-of-delay
- **Lead time.** The lead time is "the difference in time (e.g., minutes, hours, days, etc.) between one point in the workflow to another point in the workflow". The **customer lead time** runs "between receiving the customer's request and delivering on it". The **system lead time** runs "from the commitment point to the first column on its kanban board that has no work in progress limit" [kanbanuniversity2026]. ^lead-time
- **Other attributes.** "Additional dimensions may be represented by color or other card attributes". For activities that occur in parallel, "workflow-related information can be added to the kanban card" [kanbanuniversity2026].

The guide names four archetypes of class of service, each defined by the impact of delay [kanbanuniversity2026]:

- **Expedite**: "the impact of delay is both high and immediate" [kanbanuniversity2026].
- **Fixed date**: "the impact of delay occurs at a specific date" [kanbanuniversity2026].
- **Standard**: "the impact of delay is typical of current conditions" [kanbanuniversity2026].
- **Intangible**: "the impact of delay is unknown" [kanbanuniversity2026].

The Kanban Guide defines two time attributes of its own. **Work Item Age** is "the amount of elapsed time between when a work item started and the current time". **Cycle Time** is "the amount of elapsed time between when a work item started and when a work item finished" [vacanti2020]. The Kanban Guide uses "Cycle Time" for the duration of one work item, whereas the fundamental questions use "cycle" for a unit of time that plans [vacanti2020]. The Kanban Guide names no class of service and no cost of delay (absent from a full reading of [vacanti2020]).

## O9. States and events

A work item passes through the following states, and the events named below move it between them [kanbanuniversity2026]: ^states

- **Option.** "Prior to the commitment point we have many ideas, requirements, or needs that have come from customers and which may have value". "Some people may refer to this as a backlog, but in the Kanban Method we prefer to call the things that may have value as options". The options "are managed in the upstream part of the Kanban system" [kanbanuniversity2026]. ^option
- **Commitment.** The **commitment point** is "the point at which the decision is made to start activities to deliver a work item". "Before this point, work done supports the decision whether to deliver the work item". "In a Kanban system, there is at least one clear commitment and delivery point" [kanbanuniversity2026]. ^commitment-point
- **In progress.** The **work in progress** (WIP) is "the work items which have entered the system or activity under consideration and have not exited". Within the system, "cards move rightward from column to column as the work items they represent progress through the system". The columns show "the individual steps in the workflow and buffers" [kanbanuniversity2026].
- **Blocked.** A work item may be blocked, partly or completely, by a [blocker](#^blocker) [kanbanuniversity2026].
- **Delivered.** On the right of the board, work items exit, and "value is delivered to customers" [kanbanuniversity2026].

The events are the decision at the commitment point, the discard of an option, the [pull](#^pull) of a work item into the next state, its blockage, and its delivery [kanbanuniversity2026].

In the Kanban Guide, the members define "when work items are started and finished within the workflow". A workflow "may have more than one started or finished points depending on the work item". The members define "one or more defined states that the work items flow through from started to finished". "Any work items between a started point and a finished point are considered work in progress (WIP)" [vacanti2020]. The Kanban Guide defines no option and no commitment point (absent from a full reading of [vacanti2020]).

## D1. Cadence

A **cadence** is "a type of meeting or review providing feedback from one or more services for the purpose of reviewing, coordinating, or improving the work being delivered". The cadences are one of the means of the **feedback loops**, stated under [adaptation](#^adaptation) [kanbanuniversity2026]. ^cadences

The guide gives three cadences at team level as examples [kanbanuniversity2026]:

| Cadence | Example frequency | Purpose |
| --- | --- | --- |
| [Team Kanban Meeting](#^kanban-meeting) | daily | "To observe and track the status and flow of work (not the workers)" |
| [Internal Team Replenishment Meeting](#^replenishment) | weekly or as needed | "Select items from the pool of work to do next" |
| [Team Retrospective](#^retrospective) | biweekly or monthly | "Reflect on how the team manages their work and how they can improve" |

A **meeting** is "a type of feedback loop designed to focus on managing the work". A **review** is "a type of cadence designed to reflect on the performance or risk of one or more services with a goal to improve service delivery". "Reviews are largely performed based on data and observations". The guide names the Service Delivery Review, the [Risk Review](#^risk) and the Operations Review as examples [kanbanuniversity2026].

The guide names four service-oriented cadences in a figure: the Workflow Replenishment Meeting, the Workflow Kanban Meeting, the Flow Review and the Blocker Clustering. The guide defines none of these four (absent from a full reading of [kanbanuniversity2026]).

The cadences are fitted to the context by three rules [kanbanuniversity2026]:

- "Identify existing meetings and reviews that already serve a similar purpose and continually evolve them" [kanbanuniversity2026].
- "Keep the existing names or use the standard cadence naming or come up with something else. It is the purpose that matters" [kanbanuniversity2026].
- "Pick the frequency and duration based on your context. In many cases, having more frequent but shorter meetings over time increases agility" [kanbanuniversity2026].

The Kanban Method plans over no horizon (absent from a full reading of [kanbanuniversity2026]).

The Kanban Method uses "cadence" for a type of meeting or review, whereas the fundamental questions use it for the cycles that plan [kanbanuniversity2026].

The Kanban Guide requires no cadence. "A common practice is for Kanban system members to review the active management of items regularly". "Although some may choose a daily meeting, there is no requirement to formalize the review or meet at a regular cadence so long as active management takes place" [vacanti2020].

## D2. Capacity

Partly addressed: the **capacity** "represents the amount of work a kanban system can hold while work is still flowing efficiently". Capacity is expressed by the [limits on work in progress](#^wip-limit): "For pull signals to work, you will need to define your WIP limits as an expression of maximum capacity". Capacity is therefore counted in work items [kanbanuniversity2026]. ^capacity

The performance of the system is measured separately. The **capability** is "a measurement of system performance", and its "measurements may include lead time and throughput". The **throughput**, also called **delivery rate**, is "the number of work items exiting from the system or a given part of it; measured in work items delivered per time period" [kanbanuniversity2026].

The Kanban Method gives no measure of the time available to the people who do the work (absent from a full reading of [kanbanuniversity2026]).

The Kanban Method uses "capacity" for an amount of work in a system, counted in work items, whereas the fundamental questions use it for the time available [kanbanuniversity2026].

The Kanban Guide defines no capacity (absent from a full reading of [vacanti2020]).

## D3. Estimation

Partly addressed: the Kanban Method prefers forecasts of duration drawn from history. "The monitoring or measuring of the workflow results in important information that is very useful for managing expectations with customers, for forecasting, and for improvements" [kanbanuniversity2026]. ^estimation

The **service level expectation** (SLE) is "what can be expected in future service delivery based on prior performance". "In knowledge work we have inherent uncertainty and prefer to set expectations based on historical probabilities". For example, when a stable system has historically delivered "85% of work items within 10 days", an SLE "of 10 days with 85% confidence" can be set [kanbanuniversity2026]. ^sle

The **lead time distribution** is "a chart showing the frequency of the observed lead time of work items". "Different work item types or different classes of service may have different lead time distributions". "The distribution of the lead time can be an indicator of the predictability of the system". "Lead times should be consistent, ie., all system lead times or all customer lead times" [kanbanuniversity2026].

The worth of a work item enters only through its [cost of delay](#^cost-of-delay) and through the options that "may have value". The Kanban Method gives no procedure for estimating the cost of delay or the size of a work item (absent from a full reading of [kanbanuniversity2026]). The Kanban Method gives no rule for revising an SLE (absent from a full reading of [kanbanuniversity2026]).

In the Kanban Guide, the SLE is one of the minimum elements of the [Definition of Workflow](#^dow). The SLE "is a forecast of how long it should take a single work item to flow from started to finished". The SLE "has two parts: a period of elapsed time and a probability associated with that period". The SLE "should be based on historical cycle time, and once calculated, should be visualized on the Kanban board". "If historical cycle time data does not exist, a best guess will do until there is enough historical data for a proper SLE calculation" [vacanti2020].

## D4. Portfolio

Partly addressed: an endeavor enters the Kanban Method only as an option or a work item, decided by the rules stated under [commitment](#^vetting). ^portfolio

Options and work items may be of any size, up to "whole products, or projects", as stated under [work item types](#^work-item-types). Larger work items are held on higher-level boards, as stated under [units of work](#^units-of-work).

The Kanban Method gives no rule for pausing or dropping a work item after the commitment point (absent from a full reading of [kanbanuniversity2026]). The Kanban Method distinguishes no work on an asset from work on a deliverable (absent from a full reading of [kanbanuniversity2026]).

The Kanban Guide holds no options, as stated under [states](#^states).

## D5. Allocation

The capacity of a Kanban system is "also used for the allocation to a particular activity, work item type, or class of service". "Lanes are often used for different work types, projects, etc. to distribute capacity". The [limits on work in progress](#^wip-limit) may be set per lane and per type of work [kanbanuniversity2026]. ^allocation

When the demand exceeds the capacity, the system risks **overburden**: "a situation when demand exceeds capacity and demand is not limited by available capacity". The Kanban Method prevents it by limiting the work that enters the system. "When work in progress is not limited, the system can frequently become overburdened resulting in poor throughput, predictability, and quality" [kanbanuniversity2026]. ^overburden

"Limiting the work that is allowed to enter the system is an important key to reducing delay and context switching" [kanbanuniversity2026]. The balance of demand and capability is stated under [ends](#^ends). The work kept out of the system remains as options, vetted as stated under [commitment](#^vetting).

The Kanban Method gives no rule for setting the share of capacity of each activity, type or class (absent from a full reading of [kanbanuniversity2026]).

The Kanban Guide allocates no capacity to a type of work or a class of service (absent from a full reading of [vacanti2020]).

## D6. Placement

Not addressed. The Kanban Method places no category of work at a given time (absent from a full reading of [kanbanuniversity2026]). The times of the meetings are set by the [explicit policies](#^policies). ^placement

## D7. Commitment and intake

**Replenishment** is "the act of reviewing the requested work items that fulfill the "ready for delivery" criteria and selecting the ones to be pulled into the system based on available capacity". The policies on replenishment fix "when, how much, by whom". At team level, replenishment takes place at the Internal Team Replenishment Meeting of the [cadences](#^cadences) [kanbanuniversity2026]. ^replenishment

The promise is made at the [commitment point](#^commitment-point). In the metaphor of the guide, "once you decided to enter the motorway, you are "in the system" and the lead time clock starts ticking". The metrics of flow serve "for managing expectations with customers" [kanbanuniversity2026]. The guide does not name the recipient of the commitment (absent from a full reading of [kanbanuniversity2026]). ^commitment

The options are vetted before any commitment. "We wish to vet these options and constrain them against available capacity, also considering their urgency". "This frequently results in discarding many of the options prior to service delivery which helps ensure that the service delivery is focused on high value requests" [kanbanuniversity2026]. ^vetting

The fit of the committed work to the capacity rests on two rules [kanbanuniversity2026]:

- the options are constrained "against available capacity", as stated above;
- the work items are pulled only when capacity is available, as stated under [pull](#^pull).

Deadlines enter through the class of service [fixed date](#^class-of-service). Urgent work enters through the class [expedite](#^class-of-service). In the metaphor of the guide, expedited vehicles "may pass through the system even if the WIP limit is fully exhausted", while other vehicles "have to form a rescue lane" [kanbanuniversity2026]. ^expedite

Of the four decisions on a candidate, the Kanban Method states the commitment at the commitment point and the discard of an option. The Kanban Method gives no rule for deferring or delegating an option (absent from a full reading of [kanbanuniversity2026]).

The Kanban Method uses "commitment" for the decision to deliver one work item, whereas the fundamental questions use it for the work promised for an iteration [kanbanuniversity2026].

The Kanban Guide has no replenishment and no commitment point (absent from a full reading of [vacanti2020]). Work enters when the members pull it, as stated under [ordering](#^ordering).

## D8. Ordering and work in progress

A **limit on work in progress** (WIP limit) is "a policy that constrains the amount of work allowed in a given part of the kanban system". A WIP limit "can be defined per work state(s), per person, per lane, per type of work, for a whole Kanban system, etc.". "Limits prevent starting new work when downstream capacity is already utilized and unable to complete the work". The WIP limits "need to be agreed to by everyone actively involved". "WIP limits serve as an enabling constraint, which gives focus and develops behaviors such as collaboration and finishing started items with high quality" [kanbanuniversity2026]. ^wip-limit

The WIP limits create a **pull system**: "a system for delivering work only when both demand exists and delivery capacity is available". A **pull signal** marks that capacity. "A work item in an upstream can be pulled downstream only when capacity is available". "In a kanban system the signal is that the work in progress is below the current work in progress limit" [kanbanuniversity2026]. ^pull

The pull system favours finishing over starting. "In pull systems, completed work is regarded as more valuable than starting new work". The guide gives the mantra "Stop starting, start finishing". A pull system differs from a **push system**: "a system or activity where work is placed into the system without regard to whether capacity is immediately available". "A pull system is an important distinguishing point from traditional project management, where work items are scheduled based on deterministic planning (push)" [kanbanuniversity2026].

The next work item is chosen under the following rules:

- The daily Team Kanban Meeting asks "What should we pull next?" [kanbanuniversity2026].
- The cost of delay "may be used to inform time-related decisions, including the ordering of work items during replenishment or the assignment of a class of service" [kanbanuniversity2026].
- Each class of service has "policies for handling work items" of that class [kanbanuniversity2026].

The Kanban Method gives no rule that orders the work items within one class of service (absent from a full reading of [kanbanuniversity2026]).

In the Kanban Guide, "Kanban system members must explicitly control the number of work items in a workflow from start to finish". A WIP limit "can include (but is not limited to) work items in a single column, several grouped columns/lanes/areas, or a whole board". The Kanban Guide names no limit per person (absent from a full reading of [vacanti2020]). "In rare cases, system members may agree to pull additional work items beyond the WIP Limit, but it should not be routine". "Any acceptable exceptions to controlling WIP should be made explicit as part of the DoW" [vacanti2020].

In the Kanban Guide, "a side effect of controlling WIP is that it creates a pull system". Members "start work on an item (pulls or selects) only when there is a clear signal that there is capacity to do so". "When WIP drops below the limit in the DoW, that is a signal to select new work" [vacanti2020].

The Kanban Guide adds two criteria of active management. Members avoid "work items piling up in any part of the workflow". Members also ensure that "work items do not age unnecessarily, using the SLE as a reference" [vacanti2020].

## D9. Termination and acceptance

An activity ends when its pull criteria are met. The policies include the "Definition of when a work activity is completed, and the work item can move on ("pull criteria")". The policies may also state "completion criteria" [kanbanuniversity2026]. ^termination

A work item ends at the delivery point, when it exits the system to the customer. A service "results in acceptance by the customer", and the customer is the actor "accepting its delivery" [kanbanuniversity2026].

Before the commitment point, an option ends when it is discarded, as stated under [commitment](#^vetting). The Kanban Method gives no rule for stopping a work item between the commitment point and its delivery (absent from a full reading of [kanbanuniversity2026]). The Kanban Method names no actor who checks the pull criteria (absent from a full reading of [kanbanuniversity2026]).

In the Kanban Guide, the members define when a work item is finished, in the [Definition of Workflow](#^dow). The Kanban Guide names no acceptance by the customer (absent from a full reading of [vacanti2020]).

## D10. Coordination

The people who provide the service coordinate themselves. The second service delivery principle is "Manage the work; let people self-organize around it". "We manage the work, not the workers. Workers are encouraged to self-organize to improve the delivery of the work". "Feedback loops are required for a coordinated delivery" [kanbanuniversity2026]. ^coordination

A **Kanban meeting** is "a meeting to help the delivery teams coordinate and manage the flow of work". The Kanban meeting is held "usually somewhere between daily and weekly". "A common approach is to "walk the board" meaning to look at the work on the Kanban board, going from right to left". The meeting asks "what is keeping this item from flowing?" and "who can help?". At team level, the daily Team Kanban Meeting asks "Has capacity become available?" [kanbanuniversity2026]. ^kanban-meeting

Blockers are shown on the board. In the metaphor of the guide, blockers "are displayed in the control center and removed as soon as possible" [kanbanuniversity2026].

Services wait on each other through the requests stated under [relations](#^relations).

The Kanban Guide lists "Unblocking blocked work" among the forms of active management [vacanti2020]. The Kanban Guide requires no meeting for it, as stated under [cadence](#^cadences).

## D11. Maintenance

Partly addressed: the Kanban Method counts **failure demand** among its metrics. Failure demand is "demand generated because of previous poor-quality deliverables or demand that never should have been received". "Examples can include poor requirements or defects during delivery requiring rework". Incidents and software bugs are [work item types](#^work-item-types), and the Operations Review is one of the [reviews](#^cadences) [kanbanuniversity2026]. ^maintenance

The Kanban Method gives no procedure for keeping existing outputs at their standard (absent from a full reading of [kanbanuniversity2026]).

The Kanban Guide names neither failure demand nor maintenance (absent from a full reading of [vacanti2020]).

## D12. Adaptation

A **feedback loop** "starts with feedback information about the existing system and then requires action based on whether the result is in line with the desired goals or must be altered in order to improve or align with those goals". "Feedback information without action is not a feedback loop". "Some commonly used means for feedback loops in Kanban systems are the board, metrics, and a set of regular meetings and reviews which are referred to as cadences" [kanbanuniversity2026]. ^adaptation

The method changes by **evolutionary change**: "the intentional design of small incremental changes, tested via experiments using the scientific method". "The current way of working serves as the starting point, with the goal of being fitter for purpose in a continuously changing environment". "We design safe-to-fail experiments so that if our hypothesis is correct and the experiment gives good results, we keep the change". "If the results are not positive, we can easily roll back to the prior state" [kanbanuniversity2026]. ^evolutionary-change

The **scientific method** is "a feedback loop designed to iterate towards a better understanding of a given situation". Its steps are "Observe", "Hypothesis", "Experiment", "Collect data", "Analyze results", "Accept or Reject hypothesis" and "Repeat" [kanbanuniversity2026].

The method revises its policies and its services at the following points:

- The policies must be checked and adapted regularly, like "all other building blocks of the system" [kanbanuniversity2026].
- The third service delivery principle is "Regularly review the network of services and its policies in order to improve outcomes" [kanbanuniversity2026].
- The **Team Retrospective** is "a type of review focused on exploring potential improvements based on learnings from the past". "At higher levels of organizational maturity it is frequently found that this review does not need to exist on its own but becomes part of other reviews and meetings" [kanbanuniversity2026]. ^retrospective

The Kanban Guide gives the members the "responsibility" to "continuously improve their workflow to achieve a better balance of effectiveness, efficiency, and predictability". The Kanban Guide differs from the Kanban Method on two points [vacanti2020]:

- "There is no requirement, however, to wait for a formal meeting at a regular cadence to make these changes". "Kanban system members can and should make just-in-time alterations as the context dictates" [vacanti2020].
- "There is also nothing that prescribes improvements to workflow to be small and incremental". "If visualization and the Kanban measures indicate that a big change is needed, that is what the members should implement" [vacanti2020].

## D13. Risk

Partly addressed: the Kanban Method makes risks visible. The practice of visualizing includes "Visualize risks". "The flow of work and its risks should be realistically shown in their true current state rather than a wishful image of the future at all times". Visualizing the work helps in "understanding and managing risks in delivering your services to the customers" [kanbanuniversity2026]. ^risk

The Kanban Method treats uncertain events through four elements stated under other questions:

- the Risk Review, one of the [reviews](#^cadences);
- the choice of a [class of service](#^class-of-service), which "may reflect" risk;
- the probabilistic [service level expectation](#^sle);
- the safe-to-fail experiments of [evolutionary change](#^evolutionary-change).

The Kanban Method gives no procedure to identify, record or rate an individual uncertain event (absent from a full reading of [kanbanuniversity2026]).

The Kanban Guide does not name risk (absent from a full reading of [vacanti2020]). The Kanban Guide requires a predictable workflow "within an acceptable degree of uncertainty", as stated under [ends](#^ends).

## R1. Records and views

The records of the Kanban Method form a **Kanban system**: "a model of a kanban service delivery workflow". "A kanban system contains the board, work items represented as cards, policies, metrics, and cadences". "Visualizing that work and the flow of that work greatly improves transparency". Visualization also "supports cooperation, as everyone involved literally has the same picture" [kanbanuniversity2026]. ^records

The board is the main view:

- A **Kanban board** is "a visual display of cards that represent the work items in a kanban system". "Typically, boards are arranged in vertical columns that represent activities". "Some boards use horizontal swimlanes to further enhance the visualization of policies, types of work, classes or service, or other attribute" [kanbanuniversity2026].
- A **card** is "a visual representation of a work item", also called a ticket [kanbanuniversity2026].
- WIP limits "are typically represented by a number in a circle, above the respective columns" [kanbanuniversity2026].
- The board "should reflect your specific workflow, which is usually more than columns labeled as To Do, Doing, Done" [kanbanuniversity2026].
- The policies "should be placed in a clearly noticeable area, preferably right next to the board". The policies "can also be stored and shared through various digital tools" [kanbanuniversity2026].

The **metrics** "are a means of feedback to indicate how a system is performing". The core metrics are the [lead time](#^lead-time), the [delivery rate](#^capacity) and the work in progress, "the amount of work items in the system (or a defined part of it) at a certain point in time". The metrics also count blockers and [failure demand](#^maintenance). "Other metrics such as quality or rework may be quite valuable" [kanbanuniversity2026]. ^metrics

The metrics are designed against gaming. "Teams should not have too many metrics to start". Teams "should be cognizant that "you get what you measure"". Therefore, "collection of metrics should be designed to counter or minimize any gaming of the system while supporting the management of flow" [kanbanuniversity2026].

The guide names four charts of the metrics [kanbanuniversity2026]:

- A **run chart** "shows an observed metric in a time sequence", such as past lead times or delivery rates [kanbanuniversity2026].
- The [lead time distribution](#^estimation) shows the frequency of the observed lead times [kanbanuniversity2026].
- A **cumulative flow diagram** shows "the cumulative number of arrivals and departures of work items from each step in the workflow over a time period". "Parallel lines between the steps indicate that the inflow is consistent with the outflow which is good, and deviation is something to be investigated" [kanbanuniversity2026].
- A **control chart** is "a chart, usually a run chart, showing control ranges outside of which a process may be considered "out of control" in some specific sense" [kanbanuniversity2026].

The Kanban Method names no actor who records the work on the board (absent from a full reading of [kanbanuniversity2026]).

In the Kanban Guide, "the visualization of the DoW is called a Kanban board". "There are no specific guidelines for how a visualization should look as long as it encompasses the shared understanding of how value gets delivered". The guide prescribes "four mandatory flow measures": the work in progress, the throughput, the [Work Item Age and the Cycle Time](#^attributes). "Visualizing these metrics using charts is recommended. It does not matter what kind of charts are used" [vacanti2020].

The Kanban Guide adds three rules on its records [vacanti2020]:

- "Making at least the minimum elements of DoW transparent on the Kanban board is essential to processing knowledge that informs optimal workflow operation and facilitates continuous process improvement" [vacanti2020].
- "Members can refer to any of these measures using any other names as they choose", provided that they use them "as described in this guide" [vacanti2020].
- "Kanban system members may and often should use additional context-specific measures that assist data-informed decisions" [vacanti2020].

## Aspects outside the questions

- **Change management principles.** The three principles "are common to all Kanban implementations": "Start with what you do now", "Agree to pursue improvement through evolutionary change", and "Encourage acts of leadership at all levels". "Kanban is not a big bang transformation going from a current state to some future state". The second principle is stated under [adaptation](#^evolutionary-change), and the third under [actors](#^actors) [kanbanuniversity2026].
- **STATIK.** The Systems Thinking Approach To Introducing Kanban "is a repeatable and humane way to get started with Kanban". Its six steps run from "Identify sources of dissatisfaction" to "Design the Kanban system". STATIK "usually takes between 4 hours and 4 days", with "at least a representative group of the people involved". STATIK "should not be done in isolation e.g., by the Project Manager, Team Lead, or a Coach or Consultant" [kanbanuniversity2026]. ^statik
- **Lean roots.** "The roots of the method are found in Lean Manufacturing". Compared with manufacturing, the Kanban Method accepts variability "as inherent", its workflow "is usually less strict", and "the focus on waste reduction is of lower concern" [kanbanuniversity2026].
- **The Kan-Bahn metaphor.** The guide introduces its concepts through the metaphor of a motorway. In that metaphor, "traffic (the work) flows" through "a defined section of the route" [kanbanuniversity2026].
- **Origin of the method.** "The motivation to create the method was mainly to find a way to manage and improve professional service businesses as well as a way to provide a humane change method" [kanbanuniversity2026].
- **Theory of the Kanban Guide.** In the Kanban Guide, "Kanban draws on established flow theory, including but not limited to: systems thinking, lean principles, queuing theory (batch size and queue size), variability, and quality control". The use of Kanban to augment other techniques is stated under [scope](#^scope).
- **History in the Kanban Guide.** The Kanban Guide traces Kanban to "the Toyota Production System (and its antecedents) and the work of people like Taiichi Ohno and W. Edwards Deming". The practices for knowledge work "mostly originated on a team at Corbis in 2006" [vacanti2020].

## Sources

- [kanbanuniversity2026] (pp. 1–21) [Kanban University, 2026, *The Official Guide to the Kanban Method*, version 2.1, November 2026, Mauvius Group Europe](https://kanban.university/wp-content/uploads/2026/11/The-Official-Guide-to-the-Kanban-Method-v2.1-11.26.pdf)
- [vacanti2020] (pp. 1–9) [Orderly Disruption Limited and Daniel S. Vacanti, Inc., 2020, *The Kanban Guide*, December 2020; attributed to Vacanti and Coleman (from memory, unchecked)](https://kanbanguides.org/the-kanban-guide/2020.12/pdf/kanban-guide.v2020.12.en.pdf)
