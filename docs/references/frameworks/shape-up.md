---
tags:
  - reference
index: "[Frameworks](docs/references/frameworks/_index.md)"
aliases:
  - Shape Up
---
# Shape Up

> [!QUESTION] Goal: how does Shape Up answer the fundamental questions of the model, on its own terms?

Shape Up is "a guide to how we do product development at Basecamp", and also "a toolbox full of techniques that you can apply in your own way to your own process". The book addresses software companies, and names as its readers the founder, the CTO, the product manager, the designer and the developer. Ryan Singer, who worked at Basecamp on design, programming and product strategy, wrote it from the practice of the Basecamp product team. The primary source of this note is his book, read in the PDF version that Basecamp offers on the website of the book [singer2019]. The book first appeared in 2019 (from memory, unchecked), and the version read reports events of 2020 [singer2019].

## Overview

| Question | Strategy of the framework |
| --- | --- |
| [Q0. Scope and variation](#^scope) | addresses software product development and the risk of not shipping on time, with features of variation tied to the stage of the product and the size of the organization |
| [O1. Actors and authority](#^actors) | separates the shapers, the betting table and the team, and gives the choice of bets to the betting table and the tasks and scope cuts to the team |
| [O2. Ends](#^ends) | partly: gives each project a problem, a payout and a baseline, and each role a task, with no long-term aim recorded |
| [O3. Outputs](#^outputs) | produces working software deployed at the end of a cycle, and pitches on the shaping track |
| [O4. Units of work](#^units-of-work) | partly: decomposes the work into projects, scopes and tasks, with scopes discovered during the work and no milestones within a project |
| [O5. Units of time](#^cycle) | divides time into cycles of six weeks, each followed by a cool-down of two weeks |
| [O6. Resources and conditions](#^resources) | partly: consumes the uninterrupted time of a team of standard size, under the buy-in of the top of the company, with no external resource |
| [O7. Relations](#^relations) | partly: derives the scopes from the interdependencies of the parts, and links each pitch to its problem, with no dependency between projects |
| [O8. Attributes](#^attributes) | reads the appetite of a project, the position of a scope on the hill and the must-have or nice-to-have mark of a task |
| [O9. States and events](#^states) | moves an idea from raw to shaped, pitched and bet, and a scope from uphill to downhill to done |
| [D1. Cadence](#^betting-table) | plans one cycle at a time at a betting table held during the cool-down |
| [D2. Capacity](#^capacity) | measures capacity in teams of standard size for cycles of standard length, without counting hours |
| [D3. Estimation](#^appetite) | partly: replaces the estimate by an appetite, the time that a piece of work is worth, and fixes the time while the scope varies, with no calibration |
| [D4. Portfolio](#^portfolio) | chooses a few shaped pitches at each betting table, lets the others go, and bets on a multi-cycle product one cycle at a time |
| [D5. Allocation](#^allocation) | divides the work into a shaping track and a building track, big and small batches, the cool-down and dedicated teams |
| [D6. Placement](#^placement) | partly: places the betting table in the cool-down and the QA toward the end of a cycle, and leaves the rest to the team |
| [D7. Commitment and intake](#^bet) | commits a team to a project for a whole cycle without interruption, defers every bug short of a crisis, and answers a raw idea with a soft "no" |
| [D8. Ordering and work in progress](#^ordering) | builds a core, small and novel piece first, pushes the most unknown scopes uphill first, and finishes one scope at a time |
| [D9. Termination and acceptance](#^done) | ends a project when it is deployed within its cycle, cancels it by default otherwise, and stops each scope by comparison with the baseline |
| [D10. Coordination](#^assignment) | assigns whole projects to small teams that define their own tasks, with status read from the hill chart |
| [D11. Maintenance](#^maintenance) | judges each bug by its severity, and keeps basic quality with the designers and programmers |
| [D12. Adaptation](#^adaptation) | partly: reshapes a project that did not ship and redraws stuck scopes, with no event that inspects the process and no calibration of appetites |
| [D13. Risk](#^risk) | targets the risk of not shipping on time by removing rabbit holes before a bet, capping each bet and integrating early |
| [R1. Records and views](#^records) | records each project as a pitch, each scope as a to-do list, and the status of the scopes on a hill chart, with no central backlog |

## Q0. Scope and variation

Shape Up addresses product development in software companies. "At every step of the process we target a specific risk: the risk of not shipping on time". "This book isn't about the risk of building the wrong thing". The book is "two books in one": "a book of basic truths", and "the specific processes we're using to make meaningful progress on our products at our current scale" [singer2019]. ^scope

The basic truths hold "regardless of the size of your organization" [singer2019]:

- [Shaping](#^shaped-work): "Work has to come from somewhere, and it takes work to figure out what the right work is" [singer2019].
- Betting: "Regardless of the specific time frame we bet on, we should be deliberate about what we bet on and cap our downside with a circuit breaker" [singer2019].
- Building: "We need to distinguish the knowns from the unknowns so we can sequence the work in the right order and reserve capacity for the unknowns" [singer2019].

The situations of Shape Up vary along the following features, each of which turns on one part of the method:

- **Stage of the product.** "Depending on whether we're improving an existing product or building a new product, we're going to set different expectations about what happens during the six-week cycle". On an existing product, the team shapes the work, bets on it, and is expected to ship "some version of the shaped work by the end of the cycle". A new product passes through three modes "over the course of multiple cycles", stated below [singer2019]. ^modes
- **Size of the organization.** The specific practices "are scale-dependent". A team of two or three "can throw out most of the structure": it needs no six-week [cycle](#^cycle), no [cool-down](#^cool-down), no formal [pitch](#^pitch) and no [betting table](#^betting-table). In that case, the same people alternate between shaping and building, and their bets "might be different sizes each time". After a company hires more people, "it makes sense to take on the structure of six-week cycles, cool-downs, and a formal betting table". Some roles also appear with size: "For years we didn't have a QA role", until edge cases began to affect many users [singer2019]. ^size

The three modes of a new product change the shaping, the team and the end of a cycle [singer2019]:

| Mode | Shaping | Team | End of a cycle |
| --- | --- | --- | --- |
| **R&D mode** | "much fuzzier": the time is bet "on spiking some key pieces of the new product idea" | the senior people of the company | "The aim is to spike, not to ship" |
| **Production mode** | "deliberate again" | other people, and possibly "multiple teams in parallel" | shipping means "merging into the main codebase and expecting not to touch it again" |
| **Cleanup mode** | "There's no shaping" | "There aren't clear team boundaries" | work is merged "continuously in as small bites as possible" |

Cleanup "shouldn't last longer than two cycles". In cleanup mode, "leadership makes those 'final cut' decisions" on the features of the first version. An experimental feature on an existing product may be framed "more like a production mode bet on a new product" [singer2019]. The bets of every mode still cover one cycle at a time, as stated under [cadence](#^horizon).

## O1. Actors and authority

Shape Up names the following actors: ^actors

- The **shapers** form "a small senior group" that "works in parallel to the cycle teams". Shaping "requires combining interface ideas with technical possibilities with business priorities", so a shaper is a generalist or works with "one or two other people". "You don't need to be a programmer to shape, but you need to be technically literate" [singer2019]. ^shapers
- The members of the [betting table](#^betting-table) are stakeholders. At Basecamp, they are "the CEO (who in our case is the last word on product), CTO, a senior programmer, and a product strategist" [singer2019].
- A project **team** consists "of either one designer and two programmers or one designer and one programmer". The team is joined by "a QA person who does integration testing". The team members come from a pool, the "Core Product" team, and "work with each other for the whole cycle" [singer2019]. ^team
- The **QA** person hunts "for edge cases outside the core functionality". The timing of QA is stated under [placement](#^placement) [singer2019].
- **Technical experts** review a concept before it is pitched, as stated under [rabbit holes](#^rabbit-holes).
- **Managers** read the status of a project from the [hill chart](#^hill-chart) [singer2019].
- **Other departments**, such as Support, keep their own lists and lobby for ideas, as stated under [records](#^lists). Dedicated teams handle the work that would interrupt the project teams, as stated under [allocation](#^dedicated-teams).
- **Customers** supply the [raw ideas](#^raw-idea), through requests and feedback, and the [baseline](#^baseline) against which a solution is judged [singer2019].

Each actor holds the following decisions, linked to the questions that state them: ^authority

- The betting table decides which pitches to [bet on](#^bet) and [who works on each project](#^assignment). "There's no 'step two' to validate the plan or get approval. And nobody else can jump in afterward to interfere or interrupt the scheduled work" [singer2019].
- The shapers set the [appetite](#^appetite) and the boundaries of a project, and settle its [rabbit holes](#^rabbit-holes). Before a bet, the shapers may shelve or drop their work, as stated under [portfolio](#^drop).
- The team defines its own [tasks](#^tasks), maps the [scopes](#^scopes), and cuts the scope by [scope hammering](#^stop). The team also triages the issues found by QA, as stated under [termination](#^qa).
- Leadership makes the final-cut decisions in cleanup mode, as stated under [modes](#^modes).
- Any person may advocate for a pitch. That person tracks the pitch "their own way", and lobbies for it at a later betting table [singer2019].

## O2. Ends

Partly addressed: each project serves a problem, and a [bet](#^bet) on it has a payout. "Bets have a payout". "The pitch defines a specific payout that makes the bet worth making". The end of the method as a whole is shipping: "When projects ship on time and everyone feels they made progress, that's the success" [singer2019]. ^ends

The **problem** of a pitch states the need that the project serves. "The best problem definition consists of a single specific story that shows why the status quo doesn't work". Without a problem, "there's no test of fitness to judge whether one solution is better than the other". The [appetite](#^appetite) is "another part of the problem definition" [singer2019]. ^problem

The shapers question the problem before they design its solution, with questions such as "What are we trying to solve?" and "What counts as success?". When a problem must be narrowed, "we flip from asking 'What could we build?' to 'What's really going wrong?'". For the request of a calendar, the need was narrowed "from 'do everything a calendar does' to 'help me see free spaces so I can figure out when to schedule something'" [singer2019].

The **baseline** is "what customers are doing without the thing we're currently building". The baseline serves as the criterion of a result, as stated under [termination](#^stop) [singer2019]. ^baseline

Shape Up records no aim above the cycle: "Even if we have some kind of road map in our heads at the time scale above cycles, we keep it in our heads and in our side-channel discussions" [singer2019]. The tasks of the roles are stated with each actor. The shapers and QA are stated under [actors](#^actors), and the dedicated teams under [allocation](#^dedicated-teams). The basic quality kept by the team is stated under [maintenance](#^maintenance).

## O3. Outputs

The building track produces working software, deployed at the end of a cycle. "We intentionally shape work into a six-week box so there's something meaningful finished at the end". A team builds "vertical slices of the product one at a time" [singer2019]. ^outputs

The outputs differ by the stage of the product:

- On an existing product, a new feature fills "a kind of empty space" defined by "all of the existing code and design that isn't going to change" [singer2019].
- In R&D mode, the output is "some load-bearing structure: the main code and UI decisions that will define the form of the product going forward" [singer2019].
- In production mode, a feature is merged into the main codebase without being shipped to customers, as stated under [modes](#^modes).

The shaping track produces the **elements** of a solution, and then a [pitch](#^pitch). For a calendar, the elements were "a 2-up monthly calendar grid", "dots for events, no spanned pills", and an "agenda-style list of events below that scrolls an event into view when you tap a dot" [singer2019].

For most projects, help documentation, marketing updates and announcements are not expected within the cycle. These updates "are mostly handled by other teams", and Basecamp often publishes an announcement "during cool-down after the cycle" [singer2019].

## O4. Units of work

Partly addressed: the work decomposes into the following units, from the largest to the smallest: ^units-of-work

- A **project** is the unit that is shaped, pitched and bet on. A **big batch** is "one project that occupies a team for a whole cycle and ships at the end". A **small batch** is "a set of 1-2 week projects that a single team ships by the end of a six week cycle" [singer2019]. ^project
- A **scope** is one of the "parts of a project that can be built, integrated, and finished independently of the rest of the project". Scopes "are bigger than tasks but much smaller than the overall project", and each can be completed "in a short period of time—a few days or less" [singer2019]. ^scopes
- A **task** is defined by the team. **Imagined tasks** are the work that the team decides it needs "after just thinking about the project". **Discovered tasks** are the tasks that it discovers "after they start getting involved in the real work" [singer2019]. ^tasks

The scopes are discovered during the work. "Scope mapping isn't planning. You need to walk the territory before you can draw the map". "Scopes arise from interdependencies", so accurate scopes are "more likely" to appear "at the end of week one or start of week two". The tasks are organized "by structure, not by person", so that each scope can be finished apart from the others [singer2019]. ^scope-discovery

Three signs show that the scopes are right, and three show that they should be redrawn [singer2019]:

| The scopes are right when | The scopes should be redrawn when |
| --- | --- |
| "nothing important that worries you is hidden down in the details" | "it's hard to say how 'done' a scope is" |
| "conversations about the project become more flowing" | "the name isn't unique to the project, like 'front-end' or 'bugs'" |
| "when new tasks come up, you know where to put them" | "it's too big to finish soon" |

When a task fits no scope, the team puts it on a **chowder** list. "If it gets longer than three to five items, something is fishy and there's probably a scope to be drawn somewhere" [singer2019].

A **grab-bag** is a proposal that is "not a project", such as "redesign the Files section". One sign of a grab-bag is a "2.0" label. Grab-bags are "'redesigns' or 'refactorings' that aren't driven by a single problem or use case". Basecamp recovered from a "Files 2.0" project "by splitting the project into smaller projects", each with an appetite [singer2019]. ^grab-bag

When a feature needs more than one cycle, the shapers define "a specific six week target, with something fully built and working at the end of that six weeks". The next target is decided after the current cycle, and may change: "we could define a very different project" [singer2019]. ^multi-cycle

Above the project, a new product passes through three modes in a fixed order, as stated under [modes](#^modes). Shape Up defines no milestone within a project (absent from a full reading of [singer2019]).

Shape Up uses "scope" for a part of a project, and also for the whole extent of a project, as in "variable scope" [singer2019]. The fundamental questions use "scope" for the situations that the model addresses.

## O5. Units of time

A **cycle** is "a six week period of time where teams work uninterruptedly on shaped projects". The reason for six weeks is stated under [cadence](#^cadence-length) [singer2019]. ^cycle

After each cycle, "we schedule two weeks for cool-down". The **cool-down** is "a period with no scheduled work where we can breathe, meet as needed, and consider what to do next". During cool-down, the designers and programmers "are free to work on whatever they want" [singer2019]. ^cool-down

The **time horizon** is "the longest period of time where we can feel a deadline pushing on us from the beginning. Six weeks" [singer2019]. ^time-horizon

Within and across cycles, Shape Up names further spans of time:

- a small batch project "usually" runs "one or two weeks each" [singer2019];
- one cycle a year, "usually around the holidays", is a bug smash, as stated under [intake](#^bugs);
- cleanup mode lasts at most two cycles, as stated under [modes](#^modes).

Shape Up uses "cycle" both for the recurring period of six weeks and for each occurrence of it [singer2019]. The fundamental questions name the cycle and the iteration as two units of time.

Shape Up uses "time horizon" for the longest period over which a deadline is felt [singer2019]. The fundamental questions use "horizon" for the span that a cycle plans.

## O6. Resources and conditions

Partly addressed: the work consumes the time of a team of standard size. The appetite is "a time budget for a standard team size". The time must be uninterrupted, because "momentum and progress are second-order things, like growth or acceleration". "Losing the wrong hour can kill a day. Losing a day can kill a week" [singer2019]. ^resources

The method runs under the following conditions:

- The decisions of the betting table need the support of the top of the company: "This buy-in from the very top is essential to making the cycles turn properly" [singer2019].
- A project needs shaped work: "We don't give a project to a team that still has rabbit holes or tangled interdependencies" [singer2019].
- The project teams work without interruption from other work. The dedicated teams under [allocation](#^dedicated-teams) take that other work [singer2019].

The morale of the teams enters the choice of the right time for a bet, as stated under [portfolio](#^betting-questions). Shape Up names no external resource consumed by the work (absent from a full reading of [singer2019]).

## O7. Relations

Partly addressed: the relations named by Shape Up are the following: ^relations

- The parts of a project depend on each other, and these interdependencies define the scopes. "The way parts depend on each other determines when you can say a given piece of the work is 'done'" [singer2019].
- A pitch links a problem to a solution. "It's only ready to bet on when problem, appetite, and solution come together. Then you can scrutinize the fit between problem and solution" [singer2019].
- A bet links a team, a project and a cycle, as stated under [commitment](#^bet).
- A task belongs to at most one [scope](#^scopes), and loose tasks go to the chowder list. A bug should be filed "under a specific scope", and an issue found by QA and judged a [must-have](#^must-haves) goes to "the list for the relevant scope it affects" [singer2019].

Shape Up records no dependency or waiting between projects (absent from a full reading of [singer2019]).

## O8. Attributes

The rules of Shape Up read the following attributes: ^attributes

- A project carries an [appetite](#^appetite), and its size is a big batch or a small batch, as stated under [units of work](#^project).
- A project also carries a risk profile, thin-tailed or heavy-tailed, as stated under [risk](#^risk).
- A scope carries a position on the hill, uphill or downhill, as stated under [states](#^hill-positions).
- A scope is a **layer cake**, "a scope of work you can estimate by looking at the surface area of the UI", or an **iceberg**, "a scope of work where the back-end work is much more complex than the UI or vice versa" [singer2019].
- A task is imagined or discovered, as stated under [units of work](#^tasks).
- A task is a **must-have** or a **nice-to-have**. Must-haves are "tasks that must be completed for a scope to be considered done". Nice-to-haves are "marked with a '~' at the beginning" and "get cut" when time runs out [singer2019]. ^must-haves
- A candidate for the first piece of work is judged as core, small and novel, as stated under [ordering](#^ordering).
- A bug carries a severity, as stated under [intake](#^crisis).

The deadline of a project is the end of its cycle, as stated under [commitment](#^bet). Shape Up gives no project a deadline apart from its cycle (absent from a full reading of [singer2019]).

## O9. States and events

An idea passes through the following states: ^states

- A **raw idea** is a request or feature idea "expressed in words" that has not been shaped. The first response to it is stated under [intake](#^raw-ideas) [singer2019]. ^raw-idea
- To **shape** is to "make an abstract project idea more concrete by defining key elements of the solution before betting on it". **Shaped work** has three properties: "It's rough", "It's solved" and "It's bounded" [singer2019]. ^shaped-work
- Shaping has four steps: "Set boundaries", "Rough out the elements", "Address risks and rabbit holes" and "Write the pitch". The pitch "goes to the betting table for consideration" [singer2019].
- At the betting table, a pitch is bet on, or else let go, as stated under [portfolio](#^betting-table).
- A project that is bet on starts at its [kick-off](#^kick-off). The project ends deployed, or is cancelled by the [circuit breaker](#^circuit-breaker).

A scope moves along a hill. "Every piece of work has two phases". **Uphill** is "the phase of a task, scope or project where there are still unkowns [sic] or unsolved problems". **Downhill** is the phase "where all unknowns are solved and only execution is left". The uphill phase is divided in thirds: "I've thought about this", "I've validated my approach", and "I'm far enough with what I've built that I don't believe there are other unknowns" [singer2019]. ^hill-positions

A scope may slide back down the hill. Backsliding occurs "when they uncover an unexpected unknown", often "because somebody did the uphill work with their head instead of their hands" [singer2019].

A scope is done when its must-haves are finished, and nice-to-haves "can linger on a scope after it's considered done" [singer2019]. A task list grows during the work: "to-do lists actually grow as the team makes progress" [singer2019].

## D1. Cadence

The **betting table** is "a meeting held during cool-down where stakeholders decide what to do in the next cycle". The members study the pitches in advance, and the call "rarely goes longer than an hour or two". "The output of the call is a cycle plan" [singer2019]. ^betting-table

The planning horizon is one cycle. "This is why it's so important to only bet one cycle ahead. This keeps our options open to respond to these new issues" [singer2019]. ^horizon

Shape Up holds no daily meeting and no review of the road map every two weeks: "We don't have daily meetings. We don't rethink our roadmap every two weeks" [singer2019].

The length of six weeks has a stated reason. Two-week cycles are "too short to get anything meaningful done", and "extremely costly due to the planning overhead". A cycle must also be "short enough to see the end from the beginning", since "if the deadline is too distant and abstract at the start, teams will naturally wander" [singer2019]. ^cadence-length

The shaping work has no planning event, as stated under [allocation](#^two-tracks). After the bets are made, a kick-off message announces them, as stated under [records](#^kick-off-message).

## D2. Capacity

Capacity is measured in teams of standard size for cycles of standard length. "A cycle gives us a standard project size both for shaping and scheduling". With the standard [teams](#^team) and batch sizes, "we have a standard way to think about capacity" [singer2019]. ^capacity

Cycles spare the planners from fitting each project to the availability of each person. "When people are available at different times due to overlapping projects, project planning turns into a frustrating game of Calendar Tetris. Working in cycles drastically simplifies this problem" [singer2019].

Shape Up does not count hours: "We don't count hours or question how individual days are spent". The availability of individuals still enters each bet: "Vacations or sabbaticals affect which projects we can schedule in the coming cycle" [singer2019].

The basic truths require a reserve of capacity "for the unknowns", as stated under [scope and variation](#^scope). In a new product, "we reserve some capacity at the end for the unexpected" through cleanup mode [singer2019].

## D3. Estimation

Partly addressed: an **appetite** is "the amount of time we want to spend on a project, as opposed to an estimate". "Estimates start with a design and end with a number. Appetites start with a number and end with a design". Thus, the appetite states the worth of a project in time: "How much time do we want to spend? How much is this idea worth?" [singer2019]. ^appetite

Basecamp usually sets the appetite in two sizes, a small batch of one or two weeks and a big batch of six weeks, as defined under [units of work](#^project). A project too big for six weeks is narrowed, or "we'll break off a meaningful part of the project that we can shape to a six-week appetite" [singer2019].

The principle of **fixed time, variable scope** uses the appetite "as a creative constraint on the design process". The principle applies at each stage: "the appetite constrains what kind of a solution we design during the shaping process", and later "the fixed time box pushes them to make decisions about what is core" [singer2019]. ^fixed-time

The worth of a solution is judged relative to the appetite. "There's no absolute definition of 'the best' solution. The best is relative to your constraints". The appetite also bounds research: it "can also tell us how much research is worthwhile" [singer2019].

The fit of a concept to its appetite is checked with technical experts. "Instead of asking 'is it possible to do X?' ask 'is X possible in 6-weeks?'" [singer2019].

Shape Up rejects estimates for reporting status, because "estimates don't show uncertainty". Two tasks of four hours differ when the first is familiar and the second "has unclear interdependencies" [singer2019]. At the top of the hill, an estimate becomes possible: "From this vantage point, you can see all of the steps that are left. It's even fair to estimate how long all the work will take" [singer2019].

A project that overruns its appetite points to a defect of shaping, as stated under [adaptation](#^adaptation). Shape Up gives no procedure to calibrate an appetite against the time spent (absent from a full reading of [singer2019]).

Shape Up opposes the appetite to an estimate [singer2019]. The fundamental questions count the worth of a unit of work as one of the two estimates of question D3.

## D4. Portfolio

The portfolio is chosen at each betting table among a few pitches. The candidates are "pitches from the last six weeks — or any pitches that somebody purposefully revived and lobbied for again". "There's no giant list of ideas to review". "If we decide to bet on a pitch, it goes into the next cycle to build. If we don't, we let it go" [singer2019]. ^portfolio

The members of the betting table debate five questions, each with its own criterion [singer2019]: ^betting-questions

- "Does the problem matter?" Problems are weighed against each other, "because there will always be more problems than time to solve them" [singer2019].
- "Is the appetite right?" A stakeholder may refuse the time of a pitch because of an objection to its solution or its implementation. The shaper may add knowledge, let the idea go, work on "a smaller version (for a shorter appetite)", or do more research [singer2019].
- "Is the solution attractive?" A solution may carry "an invisible cost", such as the space that it takes on the screen [singer2019].
- "Is this the right time?" A project may be passed over "even though it's perfectly well shaped and valuable", because of the projects done recently. For instance, when the teams spent the last cycles in one area of the application, "their morale may dip" [singer2019].
- "Are the right people available?" This question is stated under [coordination](#^assignment).

For a product that needs many cycles, the betting table may hold an overall appetite without committing to the content of later cycles. For the email service HEY, the betting table "grew a big-picture appetite for how many cycles they were willing to spend". The betting table "made no specific commitments about what would go into those cycles", and a return to the existing product "was always on the table" [singer2019].

A multi-cycle feature may be paused: "we could put the multi-cycle thing on pause and do something urgent that came up" [singer2019]. An idea under shaping may be dropped before any bet: "at this stage, we could walk away from the project". The shapers have "the option to put work-in-progress on the shelf or drop it when it's not working out" [singer2019]. ^drop

Shape Up distinguishes the work on an existing product from the work on a new product, as stated under [modes](#^modes). Shape Up distinguishes no endeavor on an asset from an endeavor on a deliverable (absent from a full reading of [singer2019]).

## D5. Allocation

The capacity is divided among the following categories of work: ^allocation

- Shaping and building run on two tracks. "You can't really schedule shaping work because, by its very nature, unshaped work is risky and unknown. For that reason we have two separate tracks: one for shaping, one for building" [singer2019]. ^two-tracks
- The building track holds a **big batch team**, "the team that spends the cycle doing one project". The building track also holds a **small batch team**, "the team working on a set of smaller projects". "Small batch projects aren't scheduled individually" [singer2019].
- The cool-down gives two weeks of every eight to unscheduled work, such as fixing bugs and exploring ideas, as stated under [units of time](#^cool-down).
- One cycle a year goes to a bug smash, as stated under [intake](#^bugs).
- Dedicated teams take the work that would interrupt the project teams. At Basecamp, a team called SIP "handles technical work that's lower in the stack", the Ops team "keeps the lights on", and technical people on the Support team investigate customer problems [singer2019]. ^dedicated-teams

When the demand exceeds the capacity, the betting table weighs the problems against each other, as stated under [portfolio](#^betting-questions). Within a project, the team cuts the scope to fit the time, as stated under [termination](#^stop).

## D6. Placement

Partly addressed: Shape Up fixes the position of the following work within a cycle: ^placement

- The cool-down follows each cycle, and the betting table is held during the cool-down [singer2019].
- QA comes "toward the end of the cycle" [singer2019].
- "Any testing and QA needs to happen within the cycle" [singer2019].
- The team "should aim" to finish its first integrated piece of work "early—in the first week or so" [singer2019].
- The announcements of a new feature often come during the cool-down after the cycle, as stated under [outputs](#^outputs).
- The bug smash falls "usually around the holidays", when "it's hard to get a normal project done" [singer2019].

The team places the rest of its work within the cycle. A small batch team decides "how to juggle the work so they all ship before the end of the cycle" [singer2019]. No rule places a category of work at a given time within a week or a day (absent from a full reading of [singer2019]).

## D7. Commitment and intake

A **bet** is "the decision to commit a team to a project for one cycle with no interruptions and an expectation to finish". "Bets are commitments. If we bet six weeks, then we commit to giving the team the entire six weeks to work exclusively on that thing with no interruptions". A bet also has "a cap on the downside": "the most we can lose is six weeks" [singer2019]. ^bet

The fit of a bet to the capacity rests on shaping. A pitch is shaped to its appetite and cleared of [rabbit holes](#^rabbit-holes) before the betting table [singer2019]. The deadline of every bet is the end of its cycle, as stated under [termination](#^done).

Between two betting tables, no work enters a project. "If people interrupt the team with requests, that breaks our commitment". "The maximum time we'd have to wait is six weeks before being able to act on the new problem or idea" [singer2019]. ^intake

A real crisis is the exception. "If it's a real crisis, we can always hit the brakes. But true crises are very rare". "All software has bugs. The question is: how severe are they?" For bugs, a crisis is a case where "data is being lost, the app is grinding to a halt, or a huge swath of customers are seeing the wrong thing", and then "we'll drop everything to fix it" [singer2019]. ^crisis

Apart from a crisis, a bug waits, and takes one of three routes [singer2019]: ^bugs

- "Use cool-down": "two weeks every six weeks actually adds up to a lot of time for fixing them" [singer2019].
- "Bring it to the betting table": a bug "too big to fix during cool-down" is shaped in a pitch and "can compete for resources at the betting table" [singer2019].
- "Schedule a bug smash": "once a year—usually around the holidays—we'll dedicate a whole cycle to fixing bugs" [singer2019].

A raw idea receives a soft refusal. "Our default response to any idea that comes up should be: 'Interesting. Maybe some day.'" The reason is stated: "If we always say 'yes' to incoming requests we'll end up with a giant pile of work that only grows" [singer2019]. ^raw-ideas

After a release, the feedback is treated as raw ideas:

- The team waits: "Give it a few days and allow it to die down" [singer2019].
- The team commits to nothing: "The way to handle them is with a gentle 'no.'" "If this part of the product needs more time, then it requires a new bet" [singer2019].
- The feedback is shaped before any bet: "If a request is truly important, you can make it your top priority on the shaping track of the next cycle" [singer2019].

Unfinished work does not carry over. The clean slate means "never carrying scraps of old work over without first shaping and considering them as a new potential bet" [singer2019].

Work that would interrupt a project team goes to the dedicated teams, as stated under [allocation](#^dedicated-teams). Announcements and help documentation mostly go to other teams, as stated under [outputs](#^outputs).

## D8. Ordering and work in progress

Within a project, the team orders the work. The first piece of work should be built end-to-end, and chosen by three criteria [singer2019]: ^ordering

- "It should be core": without it, "the other work wouldn't mean anything" [singer2019].
- "It should be small": the point is "to finish something meaningful in a few days and build momentum" [singer2019].
- "It should be novel": among core and small parts, "prefer the thing that you've never done before" [singer2019].

The team starts in the middle of the problem. The team builds the core interaction first and stubs the rest: "They jumped straight into the middle where the interesting problem was and stubbed everything else to get there" [singer2019].

The scopes are ordered by their unknowns. The team asks which scope "might prove to be harder than we think". That question "motivates the team to push the scariest work uphill first". "They choose the most important problems first with the most unknowns, get them to the top of the hill, and leave the things that are the most routine or least worrisome for last" [singer2019].

Work in progress is limited at three levels: ^wip

- A big batch team works on one project for the whole cycle, as stated under [allocation](#^allocation).
- The team integrates one slice at a time, so that "there isn't half-finished work lying around" [singer2019].
- A scope that grows "with too many tasks" is broken up, "so there are victories along the way" [singer2019].

Shape Up sets no numeric limit on the tasks in progress (absent from a full reading of [singer2019]).

## D9. Termination and acceptance

A project ends when its work is deployed within its cycle. "Done means deployed": "at the end of the cycle, the team will deploy their work". A small batch team deploys each project "as they see fit as long as it happens before the end of the cycle". "The project needs to be done within the time we budgeted; otherwise, our appetite and budget don't mean anything" [singer2019]. ^done

The **circuit breaker** is "a risk management technique: [c]ancel projects that don't ship in one cycle by default instead of extending them by default". "Teams have to ship the work within the amount of time that we bet. If they don't finish, by default the project doesn't get an extension" [singer2019]. The circuit breaker has three stated effects: ^circuit-breaker

- The circuit breaker "eliminates the risk of runaway projects" [singer2019].
- The circuit breaker "pushes us to reframe the problem", as stated under [adaptation](#^adaptation).
- The circuit breaker "motivates teams to take more ownership over their projects" [singer2019].

An extension is admitted "in very rare cases", "by a couple weeks", under two conditions. "First, the outstanding tasks must be true must-haves that withstood every attempt to scope hammer them. Second, the outstanding work must be all downhill". Even then, "the two-week cool-down usually provides enough slack", and running into it "shouldn't become a habit" [singer2019]. ^extension

The team decides when the work is good enough by comparison with the baseline. "Instead of comparing up against the ideal, compare down to baseline—the current reality for customers". **Scope hammering** is "forcefully questioning a design, implementation, or use case to cut scope and finish inside the fixed time box". "The scope isn't considered 'done' until those tasks are finished", and of the nice-to-haves, "usually they never get built" [singer2019]. ^stop

Scope hammering asks eight questions of each new piece of work [singer2019]:

- "Is this a 'must-have' for the new feature?"
- "Could we ship without this?"
- "What happens if we don't do this?"
- "Is this a new problem or a pre-existing one that customers already live with?"
- "How likely is this case or condition to occur?"
- "When this case occurs, which customers see it?"
- "What's the actual impact of this case or condition in the event it does happen?"
- "When something doesn't work well for a particular use case, how aligned is that use case with our intended audience?"

The team checks its own result against the shaped concept. "Programmers write their own tests, and the team works together to ensure the project does what it should according to what was shaped" [singer2019]. ^acceptance

No reviewer gates the result. QA is "a level-up, not a gate or a check-point that all work must go through". "QA generates discovered tasks that are all nice-to-haves by default", and the team "elevates some of them to must-haves". Code review follows the same rule: "The team can ship without waiting for a code review" [singer2019]. ^qa

Shape Up names no actor who accepts a project on behalf of its stakeholders (absent from a full reading of [singer2019]). The end of a cycle in R&D mode and in production mode is stated under [modes](#^modes).

## D10. Coordination

The betting table chooses the performers of each project. "As part of the betting process we choose who specifically will play which role on each team". The choice reads the expertise that a project needs, the work that each person did recently, and "a little Calendar Tetris with peoples' availability" [singer2019]. ^assignment

Some companies let the team members choose their projects instead. Basecamp does not, being "too meeting-averse for this extra step", although "it can work well for some teams" [singer2019].

The team receives a whole project. "We don't start by assigning tasks to anyone. Nobody plays the role of the 'taskmaster' or the 'architect' who splits the project up into pieces for other people to execute". "The team is going to define their own tasks and their own approach to the work" [singer2019]. ^whole-project

A project starts at its **kick-off**. The shaped concept is posted to the project, and a kick-off call "gives the team a chance to ask any important questions that aren't clear from the write-up" [singer2019]. ^kick-off

The first days of a project are given to orientation. "It's important for managers to respect this phase". "If the silence doesn't start to break after three days, that's a reasonable time to step in and see what's going on" [singer2019].

Within the team, design and programming proceed together. "Programmers don't need to sit idle waiting for design when the project starts". "Instead of one big hand-off, take turns layering in affordances, code, and visual styling" [singer2019].

Managers coordinate through the [hill chart](#^hill-chart) without asking for status. A stuck scope is addressed "with help from someone senior or by reworking the concept" [singer2019].

Across departments, ideas pass through "regular but infrequent one-on-ones between departments". Communication is asynchronous by default: "We prefer asynchronous communication by default and escalate to real-time only when necessary" [singer2019].

## D11. Maintenance

The existing product is kept at its standard by judging each bug by its severity, and by keeping basic quality with the team. "There is nothing special about bugs that makes them automatically more important than everything else". "The vast majority of bugs can wait six weeks or longer, and many don't even need to be fixed" [singer2019]. ^maintenance

The severity of a bug decides its route, which is stated under [intake](#^crisis).

The basic quality of new work stays with the team. "QA can limit their attention to edge cases because the designers and programmers take responsibility for the basic quality of their work" [singer2019]. The structural technical work goes to dedicated teams, as stated under [allocation](#^dedicated-teams).

Variable scope does not lower quality: "We are extremely picky about the quality of our code, our visual design, the copy in our interfaces, and the performance of our interactions" [singer2019]. A redesign or a refactoring enters the work only with a single problem behind it, as stated under [grab-bag](#^grab-bag).

## D12. Adaptation

Partly addressed: Shape Up revises its plan once per cycle. "Each six weeks we learn what's working and what isn't, what's important and what's not" [singer2019]. ^adaptation

When a project does not finish, its concept can return to shaping. "If a project doesn't finish in the six weeks, it means we did something wrong in the shaping". Then, the shapers use the next cycle "to come up with a new or better solution", and the betting table reviews the new pitch "to see if it really changes our odds of success" [singer2019].

When a project runs into the cool-down, the overrun is read as a symptom: "Running into cool-down either points back to a problem in the shaping process or a performance problem with the team" [singer2019].

Within a project, the scopes are revised from the hill chart. A stuck scope may reveal that "the problem is in how the lines of the scope were drawn". In that case, the team breaks the scope "into smaller scopes that can move independently" [singer2019].

Shape Up holds no event that inspects the process of the team (absent from a full reading of [singer2019]). The calibration of appetites is stated as absent under [estimation](#^appetite).

## D13. Risk

The method treats the risk of not shipping on time, named under [scope and variation](#^scope). The method reduces that risk at three steps [singer2019]: ^risk

- In shaping, "by solving open questions before we commit the project to a time box" [singer2019].
- In planning, "by capping our bets to six weeks", through the [circuit breaker](#^circuit-breaker) [singer2019].
- In building, "by integrating design and programming early", in the order stated under [ordering](#^ordering) [singer2019].

Shape Up reads the risk of a project as the tail of a probability distribution of its duration. "Well-shaped work looks like a thin-tailed probability distribution". With rabbit holes, "the project could take multiple times the original appetite to complete. The right tail stretches out" [singer2019].

A **rabbit hole** is "part of a project that is too unknown, complex, or open-ended to bet on". Rabbit holes include "technical unknowns, unsolved design problems, or misunderstood interdependencies". To **de-risk** is to "improve the odds of shipping within one cycle by shaping and removing rabbit holes" [singer2019]. ^rabbit-holes

The shapers find rabbit holes by walking through "a use case in slow motion", and by asking four questions [singer2019]:

- "Does this require new technical work we've never done before?"
- "Are we making assumptions about how the parts fit together?"
- "Are we assuming a design solution exists that we couldn't come up with ourselves?"
- "Is there a hard decision we should settle in advance so it doesn't trip up the team?"

The book describes four further steps of de-risking [singer2019]:

- **Patch.** The shapers dictate a solution in the shaped concept, for a trade-off "that's difficult to make when you're working inside the cycle under pressure" [singer2019].
- **Out of bounds.** The shapers exclude named cases from the project, "to keep the project well within the appetite" [singer2019].
- **Cut back.** The shapers cut the parts of the solution "that aren't really necessary". A part cut back may still be mentioned to the team "as a nice-to-have" [singer2019].
- **Present to technical experts.** The shapers walk experts through the concept to find remaining risks. "We're really hunting for time bombs that might blow up the project once it's committed to a team" [singer2019].

During the build, the hill chart exposes hidden uncertainty. "Nobody wants to raise their hand to management and say 'I don't know how to solve this problem.' This causes teams to hide uncertainty and accumulate risk" [singer2019]. The reading of the chart is stated under [records](#^hill-chart).

Shape Up gives no procedure to rate an individual uncertain event (absent from a full reading of [singer2019]).

## R1. Records and views

Shape Up records each candidate project as a pitch. "Work on the shaping track is kept private and not shared with the wider team until the commitment has been made to bet on it" [singer2019]. ^records

A **pitch** is "a document that presents a shaped project idea for consideration at the betting table". A pitch has five ingredients [singer2019]: ^pitch

1. "Problem — The raw idea, a use case, or something we've seen that motivates us to work on this";
2. "Appetite — How much time we want to spend and how that constrains the solution";
3. "Solution — The core elements we came up with, presented in a form that's easy for people to immediately understand";
4. "Rabbit holes — Details about the solution worth calling out to avoid problems";
5. "No-gos — Anything specifically excluded from the concept: functionality or use cases we intentionally aren't covering to fit the appetite or make the problem tractable".

A pitch may present its solution with embedded sketches or annotated [fat marker sketches](#^shaping-techniques), and avoids wireframes. Wireframes and high-fidelity mockups "box in the designers who do the work later" [singer2019]. A pitch is posted for asynchronous reading, and people comment on it "not to say yes or no — that happens at the betting table — but to poke holes or contribute missing information" [singer2019].

Shape Up keeps no backlog. "Backlogs are a big weight we don't need to carry". Each person or department may keep a list instead: "Support can keep a list of requests", "Product tracks ideas", and "programmers maintain a list of bugs". "None of these lists are direct inputs to the betting process" [singer2019]. ^lists

After the betting table, "someone from the betting table will write a message that tells everyone which projects we're betting on for the next cycle and who will be working on them" [singer2019]. ^kick-off-message

Within a project, each scope is recorded as a to-do list. "Each scope corresponds to a list name. Then any tasks for that scope go in that list". Loose tasks go to the chowder list. "The most rigorous way" to handle incoming QA issues is to collect them "on a separate to-do list". When the team reports status, it "uses the language of scopes to explain what's done and what's not done" [singer2019]. ^scope-lists

The **hill chart** is "a diagram showing the status of work on a spectrum from unknown to known to done". The team members "intuitively drag the scopes into position, and save a new update that's logged on the project". "For managers, the ability to compare past states is the killer feature". "A dot that doesn't move is effectively a raised hand" [singer2019]. ^hill-chart

At Basecamp, the records live in the Basecamp application [singer2019]:

- a Basecamp Team for shaping, called "Product Strategy", holds the pitches as messages [singer2019];
- each project of a cycle has a Basecamp Project, with a name such as "Cycle 4: Autopay" [singer2019];
- each scope is a To-Do List, tracked on the Hill Chart, whose history shows every update [singer2019].

## Aspects outside the questions

- **Level of abstraction.** Shaping works "at the right level of abstraction: not too vague and not too concrete". "Wireframes are too concrete" and "words are too abstract" [singer2019].
- **Techniques of shaping.** A **breadboard** is "a UI concept that defines affordances and their connections without visual styling". A breadboard draws places, affordances and connection lines. A **fat marker sketch** is "a sketch of a UI concept at very low fidelity drawn with a thick line" [singer2019]. ^shaping-techniques
- **Techniques of building.** A designer gives a programmer affordances "before pixel-perfect screens", and back-end work "can be strategically patchy". "First make it work, then make it beautiful" [singer2019].
- **Virtuous circle.** "When teams are more autonomous, senior people can spend less time managing them. With less time spent on management, senior people can shape up better projects" [singer2019].
- **Method as a whole.** "The Shape Up method presented in this book is tightly interwoven". The conclusion lists ten concepts as "things to take home immediately" [singer2019].
- **Introduction of the method.** Three options start the method: "One six-week experiment", "Start with shaping" or "Start with cycles". The book places shipping before research and discovery: "Fix shipping first" [singer2019].
- **Position toward other methods.** The foreword by Jason Fried states: "we're not into waterfall or agile or scrum". The foreword also names "no backlogs, no Kanban, no velocity tracking" [singer2019].

## Sources

- [singer2019] (the whole book, pp. 8–176 of the PDF version offered on the website of the book, dated April 2021 in its metadata, which reports events of 2020) [Singer, 2019 (year from memory, unchecked), *Shape Up: Stop Running in Circles and Ship Work that Matters*, Basecamp](https://basecamp.com/shapeup)
