---
tags:
  - reference
index: "[Frameworks](docs/references/frameworks/_index.md)"
aliases:
  - Scaled Agile Framework (SAFe)
  - SAFe
---
# Scaled Agile Framework (SAFe)

> [!QUESTION] Goal: how does the Scaled Agile Framework answer the fundamental questions of the model, on its own terms?

The Scaled Agile Framework (SAFe) is a "knowledge base of proven, integrated principles, practices, and competencies" for achieving business agility with Lean, Agile and DevOps. Its creator is Dean Leffingwell, and its publisher is Scaled Agile, Inc. SAFe addresses enterprises, and it extends to every part of an organization that delivers or supports technology-based solutions [safe-about]. The primary source of this note is the set of SAFe 6.0 articles published at framework.scaledagile.com, read on 22 November 2026 [safe-configurations]. Since early 2025, that site has organized the competencies into five Disciplines [safe-whats-new]. Some articles still name the earlier seven core competencies [safe-lpm]. Most articles show their definition, summary and key takeaways, and place the rest of the text behind a login wall. The Sources list the parts read for each article. Accordingly, a statement of absence in this note covers only the accessible text. When the article is cut by the login wall, such a statement ends with "(absent from the parts read of [key])".

## Overview

| Question | Strategy of the framework |
| --- | --- |
| [Q0. Scope and variation](#^scope) | addresses enterprises that build technology-based solutions, with configurations that turn on the size of the solution and the presence of portfolio concerns |
| [O1. Actors and authority](#^actors) | nests Agile Teams in Agile Release Trains and portfolios, and gives the approval of epics to Portfolio Leadership and the order of each backlog to its manager |
| [O2. Ends](#^ends) | aims at business agility through strategic themes, PI Objectives and Iteration Goals, measured by outcomes, flow and competency |
| [O3. Outputs](#^outputs) | produces Solutions through development value streams, and keeps an architectural runway and a solution intent |
| [O4. Units of work](#^units-of-work) | partly: decomposes work into epics, capabilities, features and stories, each either a business item or an enabler, with milestones at integration points and no order among them |
| [O5. Units of time](#^iteration) | divides time into Iterations of two weeks, grouped into Planning Intervals of 8 to 12 weeks that end with an Innovation and Planning Iteration |
| [O6. Resources and conditions](#^resources) | partly: funds the fixed capacity of each value stream within an approved portfolio budget, with no measure of the energy of people |
| [O7. Relations](#^relations) | links portfolios, value streams, trains and teams by containment, work items by splitting, and teams by dependencies made visible at PI Planning |
| [O8. Attributes](#^attributes) | gives a work item a type, a size in story points, acceptance criteria and the inputs of the cost of delay |
| [O9. States and events](#^states) | partly: moves each work item through the Kanban system of its backlog, with no listed states |
| [D1. Cadence](#^cadence) | plans each Planning Interval at PI Planning and each Iteration at Iteration Planning, under quarterly and monthly portfolio events |
| [D2. Capacity](#^capacity) | measures capacity in normalized story points and forecasts it from velocity |
| [D3. Estimation](#^estimation) | partly: estimates size in relative story points and worth as the relative cost of delay, and calibrates size against a shared baseline and past velocity |
| [D4. Portfolio](#^portfolio) | admits each epic through the portfolio Kanban as a hypothesis tested by a minimum viable product, under the approval of Portfolio Leadership |
| [D5. Allocation](#^allocation) | funds value streams through Lean Budgets, and divides work by type through capacity allocation and investment horizons |
| [D6. Placement](#^placement) | partly: places planning, innovation and inspection in the last iteration of each Planning Interval, and leaves the rest to the teams |
| [D7. Commitment and intake](#^commitment) | commits PI Objectives and Iteration Goals by mutual agreement between teams and business, with the Innovation and Planning Iteration as an estimating buffer |
| [D8. Ordering and work in progress](#^ordering) | sequences each backlog by Weighted Shortest Job First, and limits work in progress in every Kanban system |
| [D9. Termination and acceptance](#^definition-of-done) | ends a work item at its Definition of Done and acceptance criteria, and evaluates progress on working systems at demos |
| [D10. Coordination](#^coordination) | coordinates teams within a train at PI Planning and the sync events, and trains within a Solution Train |
| [D11. Maintenance](#^maintenance) | partly: builds quality in, funds enablers, and protects maintenance through a guardrail, with no stated maintenance procedure |
| [D12. Adaptation](#^adaptation) | inspects and adapts each iteration and each Planning Interval, and reviews the portfolio and its budgets on cadence |
| [D13. Risk](#^risk) | partly: weighs risk in the cost of delay, and reduces it through spikes and minimum viable products, with no stated treatment of individual risks |
| [R1. Records and views](#^records) | records work in three Kanban backlogs, the ART planning board and roadmaps, measures it by flow metrics, and presents it at demos and in competency assessments |

## Q0. Scope and variation

SAFe aims at **business agility**, the ability "to compete and thrive in the digital age" by responding quickly to market changes and emerging opportunities [safe-glossary]. SAFe runs as a "second _virtual_ operating system" beside the existing hierarchy, organized around [development value streams](#^outputs) [safe-business-agility]. Ten Lean-Agile principles underlie SAFe and shape its roles and practices [safe-principles]. ^scope

The situations of SAFe vary along the following features, each of which turns on one part of SAFe:

- **Size of the solution.** Four configurations are published for SAFe 6.0 [safe-configurations]. Essential SAFe holds the "minimal elements necessary for Agile Release Trains to deliver solutions". Large Solution SAFe serves enterprises building large and complex solutions without portfolio concerns. Portfolio SAFe adds strategy and investment funding, Agile portfolio operations and Lean governance. Full SAFe is the most comprehensive configuration, for enterprises that manage a portfolio of large and complex solutions [safe-glossary].
- **Number of value streams on one solution.** A large solution needs "the work of many [value streams](#^outputs) and Agile Release Trains (ARTs) that need to align on delivery". Such solutions turn on the [Solution Train](#^solution-train) [safe-lsid-discipline].
- **Number of portfolios.** An organization can start with a single portfolio, and larger organizations "might require multiple portfolios" [safe-portfolio].
- **Arrival of work.** When work arrives quickly and unevenly, with fast-changing priorities, teams often choose SAFe Team Kanban over SAFe Scrum. System Teams, operations and support teams are examples [safe-team-kanban]. **SAFe Scrum** delivers value in short timeboxes, whereas **SAFe Team Kanban** applies a flow-based process to daily work [safe-glossary].
- **Regulation and cost of failure.** Large solutions often carry an "unacceptable social or economic cost for failure" and fall under industry and regulatory standards [safe-solution-train]. Compliance work then enters the backlogs as [compliance enablers](#^enablers) [safe-enablers].

Since June 2026, Scaled Agile has also published AI-Native SAFe, described as "a reinvented operating model" [safe-whats-new]. AI-Native SAFe builds on Core SAFe [safe-home].

## O1. Actors and authority

SAFe nests its actors at three levels of organization [safe-glossary]: ^actors

- An **Agile Team** is "a cross-functional group of typically ten or fewer individuals" holding all the skills needed to define, build, test and deliver value. Each Agile Team includes two roles, the [Product Owner](#^missions) and the **Scrum Master/Team Coach** [safe-agile-teams].
- The **Agile Release Train** (ART) is "a long-lived team of Agile teams that incrementally develops, delivers, and often operates one or more solutions". An ART is "generally made up of 50 -125 people". Product Management, a System Architect, a Release Train Engineer and Business Owners support the ART, and Shared Services, Epic Owners and System Teams provide specialized support [safe-art].
- A **portfolio** is "a set of value streams that delivers a continuous flow of valuable solutions to customers" [safe-portfolio]. **Portfolio Leadership** is a cross-functional team that formulates the portfolio strategy and owns the portfolio vision and roadmap. The Value Management Office (VMO) and the Enterprise Architect support it [safe-lpm-discipline]. **Lean Portfolio Management** (LPM) "aligns strategy and execution by applying Lean and systems thinking approaches" to strategy and investment funding, Agile portfolio operations and governance [safe-lpm].

The Solution Train joins several ARTs, as stated under [coordination](#^solution-train).

The roles of the ART are the following [safe-glossary]:

- **Product Management** is "the function responsible for defining desirable, viable, feasible, and sustainable solutions that meet customer needs" [safe-glossary].
- The **System Architect** defines and communicates a shared technical and architectural vision for the solutions of the ART [safe-glossary].
- The **Release Train Engineer** (RTE) is "a servant leader and ART coach who facilitates ART events and processes" [safe-glossary].
- **Business Owners** are "key ART stakeholders" who hold the primary business and technical responsibility for return on investment, governance and compliance. An ART should "Start with the smallest possible set of Business Owners", and four to six is typical [safe-business-owners].
- **Shared Services** are the specialty roles, people and services needed by an ART but not dedicated full-time to it [safe-glossary].
- The **System Team** is a specialized Agile Team that builds and supports the development environment and the continuous delivery pipeline [safe-glossary].

Further actors stand outside the trains:

- The **Epic Owner** is "responsible for coordinating epics through the portfolio Kanban system" [safe-glossary].
- The **Enterprise Architect** sets the "technology vision, strategy, and roadmap" of the portfolio [safe-glossary].
- The **customers** are the "ultimate beneficiaries of the value of the solutions created and maintained" by the value streams of a portfolio [safe-glossary].
- The **enterprise** is the "business entity to which each SAFe portfolio belongs" [safe-glossary].
- A Lean-Agile Center of Excellence (LACE) "is often established to coordinate the change efforts" of an organization that adopts SAFe [safe-lc-discipline].

Each actor holds the following decisions, linked to the questions that state them: ^authority

- Portfolio Leadership [approves epics](#^portfolio) [safe-epic], and it decides which epics proceed in the portfolio Kanban [safe-portfolio-kanban]. Lean Portfolio Management and the portfolio stakeholders [divide the budget](#^allocation) among value streams [safe-guardrails].
- Each value stream prioritizes its own work within its budget [safe-lpm-discipline].
- Product Management and the System Architect define and [order](#^ordering) the features and the [enabler](#^enablers) features of the ART backlog [safe-features].
- The RTE leads [PI Planning](#^pi-planning) [safe-pi-planning] and the [System Demo](#^system-demo) [safe-system-demo].
- The Product Owner manages the [team backlog](#^intake), approves stories into it, and [accepts stories](#^definition-of-done) into the system baseline.
- The Agile Team decides how to do its work and the scope to which it [commits](#^commitment) within an iteration [safe-scrum].

The principle behind this division is "#9 – Decentralize decision-making". Most decisions belong to the people closest to the work, whereas some decisions are strategic and global, with economies of scale that justify central control [safe-principles].

## O2. Ends

Under the first principle, "#1 – Take an economic view", the end of the work is value delivered in "the shortest sustainable lead time" [safe-principles]. **Business value** is "a contextual, multi-dimensional concept that reflects what is most important to an organization" [safe-glossary]. ^ends

SAFe names one level of ends for each level of organization:

- **Strategic themes** are "portfolio-level business objectives that provide competitive differentiation and strategic advantage". Strategic themes are "best stated in Objective and Key Result (OKR) format" [safe-strategic-themes].
- The **portfolio vision** "describes the future state of a portfolio's value streams and solutions" [safe-glossary].
- A product vision is "bold and long-term", and product strategy defines how the organization delivers it [safe-pdf-discipline].
- **PI Objectives** "summarize the business and technical goals that teams and trains intend to achieve in the upcoming PI" [safe-pi-objectives]. The commitment of PI Objectives is stated under [commitment](#^commitment).
- **Iteration Goals** are a "high-level summary of the business and technical goals" that a team commits to achieving in an iteration [safe-glossary].
- The [minimum viable product](#^portfolio) of each epic proves or disproves the hypothesis of the epic [safe-glossary].

SAFe measures progress toward these ends in three domains, each defined by a question [safe-metrics]: ^measures

- **Outcomes:** "Do our solutions meet the needs of our customers and the business?" [safe-metrics].
- **Flow:** "How efficient is the organization at delivering value to the customer?" [safe-metrics].
- **Competency:** "How proficient is the organization in the practices that enable agility?" [safe-metrics].

Each role carries a mission: ^missions

- The **Product Owner** is "the Agile team member primarily responsible for maximizing the value delivered by the team". The Product Owner keeps the team backlog aligned with customer and stakeholder needs [safe-po].
- Product Management leads product strategy, vision and roadmapping across the ART [safe-pm].
- Business Owners hold the accountability for return on investment, governance and compliance stated under [actors](#^actors).

## O3. Outputs

The work produces **Solutions**. A Solution is "a product, system, or service that provides value to internal or external customers" [safe-glossary]. ^outputs

SAFe distinguishes two kinds of **value stream** [safe-glossary]:

- An **operational value stream** is the sequence of activities "needed to deliver a product or service to a customer" [safe-glossary].
- A **development value stream** is the sequence of activities needed to "convert a business hypothesis into a digitally-enabled solution that delivers customer value" [safe-glossary].

The development value streams build and maintain the Solutions that the operational value streams use [safe-lpm].

SAFe uses "activity" for a step in the sequence of a value stream, whereas the fundamental questions use it for a unit into which work decomposes [safe-glossary].

The work also keeps two outputs that serve later work:

- The **architectural runway** "consists of the existing code, components, and technical infrastructure" needed to implement near-term features "with minimal redesign and delay" [safe-glossary].
- The **solution intent** is the "repository for storing, managing, and communicating the knowledge" of the current and intended behavior of the solution [safe-glossary].

A [Planning Interval](#^planning-interval) may release several increments of value, and a team may release value independently [safe-pi]. **Release on Demand** releases new functionality "immediately or incrementally based on business and customer needs" [safe-glossary].

## O4. Units of work

Partly addressed: the work decomposes into four levels of backlog items, from the largest to the smallest: ^units-of-work

- An **epic** is "a significant solution development initiative" [safe-epic]. The conditions for starting an epic are stated under [portfolio](#^portfolio).
- A **capability** "represents large solution functionality whose implementation often spans multiple ARTs". A capability is sized to fit within one [Planning Interval](#^planning-interval) [safe-glossary].
- A **feature** represents "solution functionality that delivers business value". A feature is "sized to be delivered by an Agile Release Train within a PI". The teams "split features into stories to be implemented, integrated, tested, and demonstrated" [safe-features].
- A **story** is a short description of "a small piece of desired functionality written from the user's perspective". A story is "Small (fits within an iteration)" [safe-story].

Each level holds two classes of item. A business item delivers value to the customer. An **enabler** is a backlog item that extends "the architectural runway of the solution under development" or improves the performance of the development value stream [safe-glossary]. Enablers fall into four types [safe-enablers]: ^enablers

- **exploration** "supports research, prototyping, and other actions needed to understand customer needs" [safe-enablers];
- **architecture** builds the architectural runway [safe-enablers];
- **infrastructure** "helps create and improve the development and runtime environments" [safe-enablers];
- **compliance** manages compliance activities, "including verification and validation (V&V)" [safe-enablers].

A **spike** is an exploratory enabler story that reduces the risk of a technical approach, clarifies a requirement or makes an estimate more reliable [safe-glossary].

A **milestone** is "a specific goal, event, or point in time used to evaluate progress toward a larger objective" [safe-glossary]. The fifth principle, "#5 – Base milestones on objective evaluation of working systems", places milestones at integration points, where a working solution is evaluated, in place of phase gates [safe-principles]. The order of the milestones of an epic is not stated (absent from the parts read of [safe-epic] and [safe-roadmap]).

SAFe uses "milestone" for a point in time at which progress is evaluated, whereas the fundamental questions use it for a unit of work within an endeavor [safe-glossary].

## O5. Units of time

An **Iteration** is "a standard, fixed-duration timebox" in which Agile Teams and ARTs deliver incremental value while working toward PI Objectives. Each iteration "is a Plan-Do-Check-Adjust (PDCA) cycle". All teams on an ART share the same iteration and PI cadence [safe-iterations]. ^iteration

A **Planning Interval** (PI) is "a cadence-based timebox" in which ARTs deliver value aligned with PI Objectives. A PI "lasting between 8 and 12 weeks is a good starting point", and shorter durations are preferred. A typical PI has "four or five development iterations, followed by an Innovation and Planning (IP) iteration" [safe-pi]. The article on iterations states four two-week development iterations [safe-iterations]. ^planning-interval

The **Innovation and Planning Iteration** "is the last iteration in a PI" [safe-ip-iteration]. Its content is stated under [placement](#^placement).

The events of SAFe carry the following timeboxes:

| Event | Timebox | Source |
| --- | --- | --- |
| [PI Planning](#^pi-planning) | typically two days, every 8 to 12 weeks | [safe-pi-planning] |
| [Iteration Planning](#^iteration-planning) | about 90 minutes for a two-week iteration | [safe-iteration-planning] |
| Team Sync | 15 minutes or less, about daily | [safe-glossary] |
| [Iteration Review](#^iteration-review) | 90 minutes or less | [safe-iteration-review] |
| [Iteration Retrospective](#^iteration-retrospective) | 60 minutes or less | [safe-iteration-retrospective] |

Roadmaps set three horizons. A PI roadmap typically covers three PIs. A product or solution roadmap gives "a longer-term view of key milestones and deliverables". A portfolio roadmap gives "an aggregated multiyear view of how portfolio vision will be achieved" [safe-roadmap].

SAFe uses "investment horizons" for classes of investment by the maturity of the business opportunity, whereas the fundamental questions use "horizon" for a span of time [safe-glossary].

## O6. Resources and conditions

Partly addressed: the work consumes the budget of its value stream. "Each SAFe portfolio operates within an approved budget" [safe-lean-budgets]. The budget of each value stream funds its people and resources [safe-guardrails]. Value-stream funding moves from project budgets to "funding a fixed capacity", made of headcount, infrastructure and tools [safe-vs-funding]. ^resources

The work also draws on two resources outside the teams:

- Shared Services, stated under [actors](#^actors), provide specialists to the trains.
- Suppliers join large solutions through the [Solution Train](#^solution-train) [safe-solution-train].

The architectural runway, stated under [outputs](#^outputs), is a condition of near-term work.

The Innovation and Planning Iteration protects the people from full utilization. Its article opens on the epigraph "100% utilization drives unpredictability", and it counts less burnout among the benefits of the iteration [safe-ip-iteration]. The eighth principle, "#8 – Unlock the intrinsic motivation of knowledge workers", rests on autonomy and purpose [safe-principles]. SAFe gives no measure of the energy of people (absent from the parts read of [safe-ip-iteration]).

## O7. Relations

The entities of SAFe are linked by four kinds of relation: ^relations

- **Containment.** The enterprise owns its portfolios, a portfolio is a set of value streams, and "Each DVS comprises one or more Agile Release Trains (ARTs)" [safe-dvs]. Multiple Agile Teams may form an ART, working from a shared ART backlog [safe-agile-teams].
- **Splitting.** Features are split into stories, as stated under [units of work](#^units-of-work). "Capabilities behave the same way as features", one level of abstraction higher [safe-features].
- **Service.** The development value streams serve the operational value streams, as stated under [outputs](#^outputs).
- **Alignment.** "ARTs and teams maintain alignment with business objectives by referencing strategic themes" when they define epics and features [safe-strategic-themes].

The relations of dependency are the following:

- PI Planning identifies "dependencies" and fosters cross-team and cross-ART collaboration [safe-pi-planning]. The ART planning board records them, as stated under [records](#^records).
- Value streams are mostly independent, but they have dependencies [safe-lpm-discipline].
- Nonfunctional requirements are "system qualities that guide the design of the solution" and often constrain the work across backlogs [safe-glossary].

## O8. Attributes

A backlog item carries the following attributes: ^attributes

- **Type.** Each item is a business item or an enabler, and each enabler has one of the four types stated under [units of work](#^enablers) [safe-enablers].
- **Size.** A **story point** is "a singular, relative number used to estimate the combination of volume, complexity" of a story, with knowledge and uncertainty [safe-glossary]. Its use is stated under [estimation](#^estimation).
- **Acceptance criteria.** "The acceptance criteria provide the information needed to ensure the story is implemented correctly" [safe-story].
- **Inputs of the [cost of delay](#^estimation).** SAFe re-prioritizes backlogs with "relative user and business value, time criticality, risk reduction and/or opportunity enablement, and job size" [safe-wsjf].
- **Quality of a story.** A good story is Independent, Negotiable, Valuable, Estimatable, Small and Testable [safe-story].

An epic also carries a Lean business case, "a structured format for describing epics, their MVPs, and projected business value" [safe-glossary].

The delivery date of a feature appears on the ART planning board, stated under [records](#^records). SAFe Team Kanban sorts work by classes of service, such as standard, fixed date and expedite (from memory, unchecked).

## O9. States and events

Partly addressed: each backlog is a Kanban system that moves its items through states [safe-glossary]: ^states

- The **portfolio Kanban** is "a method to visualize and manage the flow of portfolio epics" from ideation through analysis and implementation [safe-glossary]. Its states run from funnel through reviewing, analyzing, ready and implementing to done (from memory, unchecked). When a work item does not move forward, it is removed from the Kanban system at any point [safe-lpm-discipline]. ^removal
- The **ART backlog** is "a Kanban system used to capture and manage the features and enablers" of the ART [safe-art-backlog].
- The **team backlog** is "a Kanban system that is used to capture and manage the user stories and enablers" of the team [safe-team-backlog].

The states of the ART backlog and of the team backlog are not listed (absent from the parts read of [safe-art-backlog] and [safe-team-backlog]).

A story enters the team backlog under the rules stated under [intake](#^intake), and it counts toward velocity once it meets its [Definition of Done](#^definition-of-done), as stated under [capacity](#^capacity). A PI Objective becomes committed or uncommitted at PI Planning, as stated under [commitment](#^commitment).

SAFe uses "event" for a scheduled occasion such as PI Planning, whereas the fundamental questions use it for an occurrence that changes the state of an entity [safe-pi-planning].

## D1. Cadence

Under the seventh principle, "#7 – Apply cadence, synchronize with cross-domain planning", SAFe plans the work of the ART and the work of each team [safe-principles]. Cadence is a rhythmic pattern of events, and synchronization lets several perspectives be "understood, resolved, and integrated at the same time" [safe-cadence]. ^cadence

- **PI Planning** is "a cadence-based event for the entire ART that aligns teams and stakeholders to a shared mission and vision". Its timebox is stated under [units of time](#^iteration), and "PI Planning is led by the Release Train Engineer (RTE)". Teams plan the highest-value work for the coming PI and commit to PI Objectives. The principle of the event is that "the people who do the work plan the work" [safe-pi-planning]. Its outputs are stated under [commitment](#^commitment). ^pi-planning
- **Iteration Planning** is "a SAFe Scrum event where all team members determine how much of the Team Backlog" they can commit to deliver in the coming iteration [safe-glossary]. Its rules are stated under [commitment](#^iteration-planning).
- The **Team Sync**, held about daily, inspects progress toward the team goals and adjusts the coming work [safe-glossary].

Kanban teams "operate within the ART iteration cadence" [safe-glossary].

The portfolio plans on its own cadence [safe-lpm-discipline]:

- The **Strategic Portfolio Review** is held quarterly, at least one month before PI Planning, and it reviews the strategy, its implementation and the alignment of budgets [safe-lpm-discipline].
- The **Portfolio Sync** "is generally held monthly", and it reviews the progress of epics, KPIs, dependencies and impediments [safe-lpm-discipline].
- **Strategic Investment Planning**, formerly called Participatory Budgeting, is a "collaborative process for allocating the portfolio budget to its value streams" [safe-glossary].

A PI roadmap plans three PIs ahead. "The first represents the committed work, and the following two PIs are a forecast" [safe-roadmap].

## D2. Capacity

Capacity is measured in **normalized story points**. When teams launch, they calibrate a shared baseline so that one point means about the same across teams. The rule reads: "Give every developer-tester eight points for a two-week iteration", minus points for time off [safe-story]. ^capacity

**Velocity** "is the sum of the points of the completed stories that met their definition of done (DoD)". Teams average it over time to plan [safe-story]. Iteration Planning is "informed by the team's capacity and historical velocity" [safe-iteration-planning]. PI Planning matches "demand to capacity" [safe-pi-planning].

At the level of the portfolio, value-stream funding pays for a [fixed capacity](#^resources) of people, infrastructure and tools [safe-vs-funding].

## D3. Estimation

Partly addressed: size is estimated in relative story points. "Story points are relative, without a connection to any specific unit of measure". Teams estimate each story against the smallest story, often by estimating poker [safe-story]. ^estimation

Worth is estimated as the **cost of delay**, "the numerator in WSJF prioritization which represents the money or value" lost by delaying a job relative to other jobs [safe-glossary]. Its inputs are stated under [attributes](#^attributes), and its use under [ordering](#^ordering).

An epic needs an estimate of its cost and a Lean business case, as stated under [portfolio](#^portfolio). Business Owners assign a business value to each team PI Objective at PI Planning (from memory, unchecked).

Estimates are calibrated in two ways:

- The normalized baseline aligns story points across teams, and velocity averages past results, as stated under [capacity](#^capacity) [safe-story].
- The **ART Predictability Measure** is a measure by which the ART assesses its performance [safe-pi-objectives]. Its calculation is not given (absent from the parts read of [safe-pi-objectives]).

No rule calibrates the estimate of the cost of delay against realized value (absent from the parts read of [safe-wsjf]).

## D4. Portfolio

The portfolio backlog holds the business epics and the enabler epics, and the [portfolio Kanban](#^states) governs their flow [safe-glossary]. Portfolio Leadership develops and prioritizes this backlog, and the VMO and other stakeholders help manage it. Portfolio Leadership "carefully decides which will proceed to each subsequent step or be removed altogether". The Epic Owner coordinates the progress of an epic through the portfolio Kanban [safe-portfolio-kanban]. ^portfolio

An epic starts only under the following rules [safe-epic]:

- Epics "must be approved by Portfolio Leadership" [safe-epic].
- An epic needs a minimum viable product, a Lean business case and an estimate of its cost [safe-epic].
- "Business epics deliver value directly to the customer", whereas enabler epics "enhance the architectural runway" [safe-epic].

Portfolios "treat Epics as hypothesis-driven investments" and test them through Build-Measure-Learn cycles [safe-validating-investments]. A **minimum viable product** (MVP) is "an early and minimal version of a new solution sufficient to prove or disprove an epic hypothesis" [safe-glossary]. Leading indicators are preferred over profit and return on investment for strategic initiatives [safe-lpm-discipline].

Refinement of the portfolio backlog often occurs at the Portfolio Sync and the Strategic Portfolio Review. During refinement, less valuable epics are removed [safe-portfolio-kanban]. The guardrail on approving significant initiatives is stated under [allocation](#^guardrails).

SAFe uses "portfolio" for a set of value streams under one budget and governance, whereas the fundamental questions use it for the set of endeavors that are active [safe-portfolio].

## D5. Allocation

**Lean Budgets** is "a financial governance approach that funds value streams instead of projects" [safe-glossary]. Lean Portfolio Management and the portfolio stakeholders divide the total budget of the portfolio among the value streams [safe-guardrails]. This division runs through Strategic Investment Planning, stated under [cadence](#^cadence). ^allocation

The competency of managing a balanced portfolio addresses one stated business problem: "We struggle to balance long-term strategic investments with immediate demands" [safe-balanced-portfolio].

**Lean budget guardrails** "describe the policies and practices for budgeting, spending, and governance" of a portfolio. The guardrails keep investments in technology, infrastructure and maintenance from being routinely neglected [safe-guardrails]. SAFe names four guardrails [safe-guardrails]: ^guardrails

1. guiding investments by horizon;
2. applying capacity allocation to optimize value and solution integrity;
3. approving significant initiatives;
4. continuous Business Owner engagement.

The first two guardrails are quantitative and guide how investments are allocated within the approved budgets. The last two are mainly qualitative and govern how the budgets are overseen [safe-guardrails]. The content of each guardrail is not stated (absent from the parts read of [safe-guardrails]).

The two quantitative guardrails divide the work as follows:

- **Investment horizons** are a "structure for companies to analyze, understand, and allocate investments" across current and future business opportunities [safe-glossary].
- **Capacity allocation** is "an allocation of work by work item type for an upcoming planning period" [safe-glossary]. The ART backlog balances business features with technical enablers [safe-art-backlog], and teams "balance both system health and product functionality" in their backlog [safe-team-backlog].

The shares, the categories and the owner of capacity allocation are not stated (absent from the parts read of [safe-art-backlog] and [safe-guardrails]). When the demand exceeds the capacity, PI Planning matches the demand to the capacity, as stated under [capacity](#^capacity), and Weighted Shortest Job First sequences the work, as stated under [ordering](#^ordering).

## D6. Placement

Partly addressed: the Innovation and Planning Iteration "provides an estimating buffer for meeting PI Objectives" and reserves time for innovation, continuing education, PI Planning and Inspect and Adapt. No work is planned into it at PI Planning. Holding Inspect and Adapt and PI Planning during this iteration "avoids disrupting the flow of work" [safe-ip-iteration]. ^placement

The other events are placed as follows:

- PI Planning opens each PI [safe-pi].
- The [System Demo](#^system-demo) takes place at the end of each iteration [safe-system-demo].
- The [Iteration Review](#^iteration-review) is "the second-to-last event of the iteration" [safe-iteration-review].
- Scrum teams "hold a retrospective at the end of each iteration" [safe-iteration-retrospective].
- [Inspect and Adapt](#^adaptation) is held at the end of each PI [safe-inspect-and-adapt].
- The Strategic Portfolio Review precedes PI Planning, as stated under [cadence](#^cadence).

No rule places a category of work at a given time within a development iteration (absent from the parts read of [safe-iterations]).

## D7. Commitment and intake

PI Planning produces "committed PI objectives from the Agile Teams" and an ART planning board [safe-pi-planning]. Each PI Objective is either committed or uncommitted [safe-pi-objectives]. The Innovation and Planning Iteration provides an estimating buffer for meeting the PI Objectives, as stated under [placement](#^placement). ^commitment

Iteration Planning turns the committed objectives into the work of one iteration. The team selects "the stories from the team backlog that they believe they can complete to meet those goals". The team estimates these stories with the Product Owner. "The primary outcome is the mutual commitment between the Agile Team and the business to the iteration goals". The team commits to achieving the goals, and the business commits to keeping them stable for the timebox [safe-iteration-planning]. ^iteration-planning

Work enters the team backlog from three sources [safe-team-backlog]: ^intake

- features of the ART backlog [safe-team-backlog];
- the local context of the team [safe-team-backlog];
- "improvement stories that may have been identified during Retrospectives or Inspect and Adapt (I&A) events" [safe-team-backlog].

"All team members are encouraged to contribute stories to the team backlog" [safe-team-backlog]. The Product Owner approves stories into the team backlog [safe-story]. The team backlog holds desired work, not commitments [safe-team-backlog].

The fit of the committed work rests on the [capacity](#^capacity) of the teams. No rule drops an item of the team backlog or of the ART backlog (absent from the parts read of [safe-team-backlog] and [safe-art-backlog]). No rule treats an urgent repair (absent from the parts read of [safe-team-kanban]).

## D8. Ordering and work in progress

**Weighted Shortest Job First** (WSJF) is "a prioritization model used to sequence work for maximum economic benefit". WSJF is "estimated as the relative cost of delay divided by the relative job duration". In a flow-based system, priorities are updated continuously, and WSJF "conveniently and automatically ignores sunk costs" [safe-wsjf]. ^ordering

Each backlog has its own manager of the order:

- Product Management uses WSJF for features, and System Architects use it for enabler features. Features "are reviewed and prioritized at PI boundaries" [safe-features].
- Product Management manages and prioritizes the ART backlog [safe-pm].
- The Product Owner is "responsible for defining stories and prioritizing the backlog" of the team [safe-tta-discipline].
- Portfolio Leadership prioritizes the portfolio backlog, as stated under [portfolio](#^portfolio).

SAFe limits work in progress at every level:

- The portfolio Kanban limits work in process [safe-lpm-discipline].
- SAFe Team Kanban "helps teams visualize their workflows, establish work-in-process (WIP) limits, and measure throughput" [safe-tta-discipline].
- PI Planning eliminates "excess Work in Process (WIP)" [safe-pi-planning].
- **Flow load** is the "number of work items currently in progress (active or waiting)" [safe-glossary].

The sixth principle, "#6 – Make value flow without interruptions", names eight common properties of flow-based systems [safe-principles]. Its article also introduces eight flow accelerators [safe-flow]. Neither list is given (absent from the parts read of [safe-flow]).

## D9. Termination and acceptance

The **Definition of Done** "specifies the requirements for completeness of a work product or increment of value" [safe-glossary]. The acceptance criteria of a story state the confirmation that it was built correctly, including its functional and nonfunctional requirements. The Product Owner accepts stories into the system baseline [safe-story]. ^definition-of-done

Progress is evaluated on working systems at two events:

- The **Iteration Review** is an event in which the team "inspects the iteration increment, assesses progress, and adjusts the team backlog" [safe-glossary]. The team and its stakeholders take part, and the Scrum Master facilitates [safe-iteration-review]. ^iteration-review
- The **System Demo** provides "an integrated view of new features for the most recent iteration". All members of the ART attend, with Business Owners, key stakeholders and often customers. The RTE leads it. The System Demo "provides an objective measure of progress toward PI Objectives" [safe-system-demo]. ^system-demo

An MVP proves or disproves the hypothesis of an epic, as stated under [portfolio](#^portfolio). The removal of a stalled work item from the portfolio Kanban is stated under [states](#^removal). An iteration has a fixed duration [safe-iterations], and a PI is a timebox [safe-pi]. The actor who accepts a feature is not named (absent from the parts read of [safe-features] and [safe-pm]).

## D10. Coordination

Agile Teams are cross-functional, and they are designed with the "minimum possible constraints and dependencies" on other teams [safe-scrum]. The ART coordinates them when one team cannot deliver a product alone [safe-tta-discipline]. ^coordination

Within the ART, the teams coordinate at the following events:

- At [PI Planning](#^pi-planning), the teams identify their dependencies, as stated under [relations](#^relations).
- The **Coach Sync** "helps coordinate ART dependencies and provides visibility into progress and impediments" [safe-glossary].
- The **PO Sync** gives visibility "into the ART's progress toward meeting its PI objectives" [safe-glossary].
- The **ART Sync** combines the PO Sync and the Coach Sync [safe-glossary].

Impediments are removed by two roles:

- The Scrum Master/Team Coach "helps the team remove impediments" [safe-tta-discipline].
- The RTE "manages impediments and fosters continuous improvement" [safe-rte].

The **Solution Train** "is the organizational construct used to build large solutions" that require "the coordination of multiple ARTs and suppliers" [safe-glossary]. A common cadence aligns the trains, and the events of a large solution, such as solution demos and cross-ART planning, "should be determined" for each solution [safe-lsid-discipline]. ^solution-train

## D11. Maintenance

Partly addressed: **Built-in Quality** is "a set of practices to help ensure that the outputs of Agile teams" meet appropriate quality standards throughout value creation. SAFe applies it across five domains [safe-biq]. The five domains are not named (absent from the parts read of [safe-biq]). ^maintenance

Maintenance draws on three further elements stated under other questions:

- the architecture and infrastructure [enablers](#^enablers);
- the guardrails that protect investments in technology, infrastructure and maintenance, stated under [allocation](#^guardrails);
- the balance between system health and product functionality in the team backlog, stated under [allocation](#^allocation).

An ART "often operates" its solutions [safe-glossary]. A procedure for keeping an existing solution at its standard is not stated (absent from the parts read of [safe-biq]).

## D12. Adaptation

The Plan-Do-Check-Adjust cycle of each iteration is stated under [units of time](#^iteration). The **Iteration Retrospective** is "dedicated to identifying improvements for the upcoming iteration(s)". Kanban teams hold retrospectives as needed [safe-iteration-retrospective]. ^iteration-retrospective

**Inspect and Adapt** (I&A) is "a significant event held at the end of each PI". Inspect and Adapt has three parts [safe-inspect-and-adapt]: ^adaptation

- the PI System Demo [safe-inspect-and-adapt];
- a quantitative and qualitative measurement review [safe-inspect-and-adapt];
- a retrospective and problem-solving workshop [safe-inspect-and-adapt].

The workshop produces "a set of improvement backlog items". These items enter the ART backlog for the next PI Planning [safe-inspect-and-adapt].

The portfolio adapts as follows:

- The Strategic Portfolio Review and the Portfolio Sync review strategy, budgets and epics on the cadence stated under [cadence](#^cadence) [safe-lpm-discipline].
- OKRs and KPIs are reviewed at least quarterly, with the financial data [safe-lpm-discipline].
- Portfolios "need to evolve and be reviewed regularly" [safe-portfolio].
- Value-stream funding allows "Dynamic budget reallocation due to market changes" [safe-vs-funding].

**Measure and Grow** is the way in which SAFe enterprises "evaluate progress towards Business Agility and determine improvement actions" [safe-glossary]. The measures that Measure and Grow reads are stated under [ends](#^measures).

## D13. Risk

Partly addressed: the first principle makes visible the trade-offs among risk, cost of delay and the costs of development and operation [safe-principles]. Risk reduction and opportunity enablement is one input of the [cost of delay](#^attributes) [safe-wsjf]. ^risk

SAFe reduces uncertainty through the following elements:

- A spike reduces "the risk of a technical approach", as stated under [units of work](#^units-of-work) [safe-glossary].
- An MVP is designed to test a hypothesis with real customers, as stated under [portfolio](#^portfolio) [safe-validating-investments].
- Short iterations speed feedback and reduce risk, under the fourth principle, "#4 – Build incrementally with fast, integrated learning cycles" [safe-principles].
- "Milestones are crucial to monitor product development and related risks" [safe-roadmap].
- Business Owners help ensure that decisions about risk and trade-offs are made with a clear view of their business implications [safe-business-owners].
- The RTE facilitates "risk management" for the ART [safe-rte].

At PI Planning, the ART sorts each risk as resolved, owned, accepted or mitigated, a practice called ROAM (from memory, unchecked). No procedure identifies and rates an individual risk (absent from the parts read of [safe-pi-planning]).

## R1. Records and views

The records of SAFe are its three Kanban backlogs, stated under [states](#^states), with the following further records: ^records

- The ART planning board shows the delivery dates of features and their dependencies [safe-pi-planning].
- The PI Objectives record the commitment of each team and train [safe-pi-objectives].
- Roadmaps visualize "deliverables and milestones during a time frame", at the three horizons stated under [units of time](#^iteration) [safe-roadmap].
- The solution intent stores the knowledge of the solution, as stated under [outputs](#^outputs) [safe-glossary].
- The Lean business case records each epic, as stated under [attributes](#^attributes) [safe-glossary].

SAFe names six **flow metrics** [safe-glossary]:

| Metric | Definition |
| --- | --- |
| Flow distribution | the "proportion of work items by type in a system" |
| Flow velocity | the "number of completed work items over a time period" |
| Flow time | the "time elapsed from start to completion for a given work item" |
| Flow load | the work items in progress, as stated under [ordering](#^ordering) |
| Flow efficiency | the "ratio of the total time spent in value-added work activities divided by the total flow time" |
| Flow predictability | "how consistently teams, ARTs, and portfolios are able to meet their commitments" |

The views of SAFe are the demos, stated under [termination](#^definition-of-done), and the competency assessments. The assessment of the Lean Portfolio Management Discipline is available as a spreadsheet or online [safe-lpm-discipline].

## Aspects outside the questions

- **Lean-Agile principles.** Three of the ten principles answer none of the questions: "#2 – Apply systems thinking", "#3 – Assume variability; preserve options" and "#10 – Organize around value" [safe-principles].
- **Leadership and culture.** A Guiding Coalition of "influential, respected, and knowledgeable individuals" leads the change [safe-lc-discipline]. The LACE, stated under [actors](#^actors), coordinates it.
- **Continuous delivery pipeline.** The pipeline combines "continuous exploration (CE), continuous integration (CI), and continuous delivery (CD)", and each ART builds or shares one [safe-pdf-discipline].
- **Customer-centric design and product marketing.** The Product Development Flow Discipline covers design thinking, Lean UX and the timing of releases by market rhythms [safe-pdf-discipline].
- **Large-solution engineering.** Early specifications are "written in the language of intent", and large solutions often need other solutions to design, test, deploy, manufacture and operate them [safe-lsid-discipline].
- **Communities of Practice.** Communities of Practice are "organized groups of people with a common interest in a specific technical or business domain" [safe-glossary].

## Sources

- [safe-home] (whole page) [Scaled Agile, Inc., 2026, "Framework"](https://framework.scaledagile.com/)
- [safe-about] (whole page) [Scaled Agile, Inc., 2026, "About"](https://framework.scaledagile.com/about)
- [safe-configurations] (whole page; last update 3 September 2025) [Scaled Agile, Inc., 2025, "SAFe 6.0 Configurations"](https://framework.scaledagile.com/safe-6-0-configurations)
- [safe-whats-new] (whole page; last update stated as 9 April 2026, with entries to August 2026) [Scaled Agile, Inc., 2026, "What's new in SAFe?"](https://framework.scaledagile.com/whats-new-in-safe)
- [safe-glossary] (whole page, with the extended terms) [Scaled Agile, Inc., 2026, "SAFe Glossary"](https://framework.scaledagile.com/glossary)
- [safe-principles] (whole page; last update 4 May 2023) [Scaled Agile, Inc., 2023, "SAFe Lean-Agile Principles"](https://framework.scaledagile.com/safe-lean-agile-principles)
- [safe-cadence] (introduction only; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Principle #7 – Apply cadence, synchronize with cross-domain planning"](https://framework.scaledagile.com/apply-cadence-synchronize-with-cross-domain-planning/)
- [safe-flow] (introduction only; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Principle 6 – Make Value Flow without Interruptions"](https://framework.scaledagile.com/make-value-flow-without-interruptions/)
- [safe-lpm-discipline] (whole page; last update 31 March 2025) [Scaled Agile, Inc., 2025, "Lean Portfolio Management Discipline"](https://framework.scaledagile.com/lean-portfolio-management-discipline)
- [safe-pdf-discipline] (whole page; last update 3 April 2025) [Scaled Agile, Inc., 2025, "Product Development Flow Discipline"](https://framework.scaledagile.com/product-development-flow-discipline/)
- [safe-tta-discipline] (whole page; last update 1 April 2025) [Scaled Agile, Inc., 2025, "Team and Technical Agility Discipline"](https://framework.scaledagile.com/team-and-technical-agility-discipline)
- [safe-lsid-discipline] (whole page; last update 1 April 2025) [Scaled Agile, Inc., 2025, "Large Solution Integration and Delivery Discipline"](https://framework.scaledagile.com/large-solution-integration-and-delivery-discipline)
- [safe-lc-discipline] (introduction and list of competencies; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Leadership and Culture Discipline"](https://framework.scaledagile.com/leadership-and-culture-discipline)
- [safe-business-agility] (introduction only; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Business Agility"](https://framework.scaledagile.com/business-agility)
- [safe-art] (definition, summary and first section; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Agile Release Train"](https://framework.scaledagile.com/agile-release-train)
- [safe-agile-teams] (definition, summary and key takeaways; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Agile Teams"](https://framework.scaledagile.com/agile-teams)
- [safe-business-owners] (definition, first section and key takeaways; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Business Owners"](https://framework.scaledagile.com/business-owners)
- [safe-rte] (definition, summary and key takeaways; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Release Train Engineer"](https://framework.scaledagile.com/release-train-engineer)
- [safe-po] (definition, first section and key takeaways; last update 24 January 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Product Owner"](https://framework.scaledagile.com/product-owner)
- [safe-pm] (definition, first section and key takeaways; last update 15 October 2024; the rest behind the login wall) [Scaled Agile, Inc., 2024, "Product Management"](https://framework.scaledagile.com/product-management)
- [safe-solution-train] (definition, introduction and key takeaways; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Solution Train"](https://framework.scaledagile.com/solution-train)
- [safe-portfolio] (definition, introduction and key takeaways; last update 8 April 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Portfolio"](https://framework.scaledagile.com/portfolio)
- [safe-lpm] (definition and introduction; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Lean Portfolio Management"](https://framework.scaledagile.com/lean-portfolio-management)
- [safe-strategic-themes] (definition, first section and key takeaways; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Strategic Themes"](https://framework.scaledagile.com/strategic-themes)
- [safe-dvs] (definition, summary and key takeaways; last update 10 March 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Development Value Streams"](https://framework.scaledagile.com/development-value-streams)
- [safe-lean-budgets] (definition and introduction; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Lean Budgets"](https://framework.scaledagile.com/lean-budgets)
- [safe-guardrails] (definition, introduction and Figure 1; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Guardrails"](https://framework.scaledagile.com/guardrails/)
- [safe-vs-funding] (business problem, business outcomes and introduction; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Transitioning to Value Stream Funding Competency"](https://framework.scaledagile.com/lean-portfolio-management-discipline/transitioning-to-value-stream-funding-competency/)
- [safe-balanced-portfolio] (business problem, business outcomes and introduction; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Managing a Balanced Portfolio Competency"](https://framework.scaledagile.com/lean-portfolio-management-discipline/managing-a-balanced-portfolio-competency/)
- [safe-validating-investments] (business problem, business outcomes and introduction; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Validating Investment Opportunities Competency"](https://framework.scaledagile.com/lean-portfolio-management-discipline/validating-investment-opportunities-competency/)
- [safe-portfolio-kanban] (definition, first section and key takeaways; last update 11 March 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Portfolio Backlog"](https://framework.scaledagile.com/portfolio-kanban)
- [safe-epic] (definition, introduction and key takeaways; last update 11 March 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Epic"](https://framework.scaledagile.com/epic)
- [safe-wsjf] (definition and summary; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Weighted Shortest Job First"](https://framework.scaledagile.com/wsjf)
- [safe-art-backlog] (definition and key takeaways; last update 21 January 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "ART and Solution Train Backlogs"](https://framework.scaledagile.com/art-and-solution-train-backlogs)
- [safe-features] (definition, summary and key takeaways; last update 24 February 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Features and Capabilities"](https://framework.scaledagile.com/features-and-capabilities)
- [safe-enablers] (definition, the four types and key takeaways; last update 24 February 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Enablers"](https://framework.scaledagile.com/enablers)
- [safe-story] (whole page; last update 5 February 2025) [Scaled Agile, Inc., 2025, "Story"](https://framework.scaledagile.com/story)
- [safe-team-backlog] (definition, first section and key takeaways; last update 12 February 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Team Backlog"](https://framework.scaledagile.com/team-backlog)
- [safe-pi] (definition, summary and key takeaways; last update 25 February 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Planning Interval"](https://framework.scaledagile.com/planning-interval)
- [safe-pi-planning] (definition, summary, first section and key takeaways; last update 15 March 2026; the rest behind the login wall) [Scaled Agile, Inc., 2026, "PI Planning"](https://framework.scaledagile.com/pi-planning)
- [safe-pi-objectives] (definition and benefits; the rest behind the login wall) [Scaled Agile, Inc., 2026, "PI Objectives"](https://framework.scaledagile.com/pi-objectives)
- [safe-iterations] (definition, summary, first section and key takeaways; last update 25 February 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Iterations"](https://framework.scaledagile.com/iterations)
- [safe-ip-iteration] (definition, summary, first section and key takeaways; last update 25 February 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Innovation and Planning Iteration"](https://framework.scaledagile.com/innovation-and-planning-iteration)
- [safe-scrum] (definition and introduction; the rest behind the login wall) [Scaled Agile, Inc., 2026, "SAFe Scrum"](https://framework.scaledagile.com/safe-scrum)
- [safe-team-kanban] (definition, introduction and key takeaways; the rest behind the login wall) [Scaled Agile, Inc., 2026, "SAFe Team Kanban"](https://framework.scaledagile.com/safe-team-kanban)
- [safe-iteration-planning] (definition, summary, first sections and key takeaways; last update 18 March 2026; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Iteration Planning"](https://framework.scaledagile.com/iteration-planning)
- [safe-iteration-review] (definition, summary, first section and key takeaways; last update 18 March 2026; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Iteration Review"](https://framework.scaledagile.com/iteration-review)
- [safe-iteration-retrospective] (definition, first section and key takeaways; last update 18 March 2026; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Iteration Retrospective"](https://framework.scaledagile.com/iteration-retrospective)
- [safe-system-demo] (definition, summary and key takeaways; last update 18 March 2026; the rest behind the login wall) [Scaled Agile, Inc., 2026, "System Demo"](https://framework.scaledagile.com/system-demo)
- [safe-inspect-and-adapt] (definition, summary and key takeaways; last update 20 March 2026; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Inspect and Adapt"](https://framework.scaledagile.com/inspect-and-adapt)
- [safe-roadmap] (definition, the three roadmaps and key takeaways; last update 25 February 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Roadmap"](https://framework.scaledagile.com/roadmap)
- [safe-metrics] (definition, summary and key takeaways; last update 8 September 2025; the rest behind the login wall) [Scaled Agile, Inc., 2025, "Measure and Grow"](https://framework.scaledagile.com/metrics)
- [safe-biq] (definition, introduction and key takeaways; the rest behind the login wall) [Scaled Agile, Inc., 2026, "Built-In Quality"](https://framework.scaledagile.com/built-in-quality)
