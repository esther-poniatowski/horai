---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Fundamental questions
  - Questions of the model
---
# Fundamental questions

> [!QUESTION] Goal: which questions must the model of `horai` answer, in which order, so that every framework is read and every strategy is compared on the same questions?

The model answers the [root question](../kernel/foundations/overview.md#^root-question) of the method. That root question is divided here into the questions that the model must answer. Each framework is recorded under these questions in the [inventory of the frameworks](frameworks/_index.md), and each [comparison of strategies](strategies/_index.md) bears on one of them.

## Criteria

- **Necessity.** A question belongs to the list when the model must answer it. A question that every framework answers alike is kept: its strategy note records the consensus that the model adopts.
- **Order of prerequisites.** A question may presuppose the answers to other questions. Each question names its prerequisites, and the questions are settled layer by layer, in the order of the layers below.
- **Groups settled together.** Some questions presuppose each other, so no order can separate them. Such a group is decided at once, and the prerequisites inside the group give only the order of exposition. The layer of the ontology is one group, because an aim counts the milestones of a type of output. D5 and D7 form a group, because the fit of a commitment reads the buckets and the reserve of a preparation reads the commitments. D12 and R1 form a group, because adaptation reads the records and the records serve adaptation. In the tables, "with" names the other members of the group of a question.
- **Exhaustive ontology.** The ontology covers four aspects of a model: the entities, their attributes, their relations, and the states through which events move them.

## Layer 0: scope

| Id | Question | Prerequisites |
| --- | --- | --- |
| Q0 | **Scope and variation.** Which situations does the model address, along which features do those situations vary, and which part of the model does each feature turn on? | none |

## Layer 1: ontology

Every question of this layer presupposes Q0.

| Id | Question | Prerequisites |
| --- | --- | --- |
| O1 | **Actors and authority.** Who acts on the work, or is concerned by it, such as the agent, the roles of the agent, the parties and the members, and which decisions on the work does each actor hold, such as approving or accepting? | Q0 |
| O2 | **Ends.** What is the work for, such as the missions of a role, the aims and their criteria? | O1 |
| O3 | **Outputs.** What does the work produce or keep, and in which classes, kinds and natures? | O2 |
| O4 | **Units of work.** Into which units does the work decompose, such as an endeavor, a milestone, a work package, a task and an activity, and in which order do the milestones of an endeavor fall? | O3 |
| O5 | **Units of time.** Which units structure time, such as a cycle, an iteration, a horizon, a block and an appointment? | Q0 |
| O6 | **Resources and conditions.** What does the work consume, such as the time and the energy of the agent or external resources, and under which conditions can it run? | O4, O5 |
| O7 | **Relations.** Which relations link the entities, such as charging, dependency, waiting, derivation and service? | O1 to O6 |
| O8 | **Attributes.** Which properties of the entities do the rules read, such as the effect of the work, its predictability, its class of service, its importance, its worth and its deadline? | O1 to O6 |
| O9 | **States and events.** Through which states does each entity pass, and which events change them? | O1 to O6 |

## Layer 2: decisions

Every question of this layer presupposes the layer of the ontology.

| Id | Question | Prerequisites |
| --- | --- | --- |
| D1 | **Cadence.** Which cycles plan, over which horizons, and with which operations? | layer 1 |
| D2 | **Capacity.** How much time is available, and how is it measured? | layer 1 |
| D3 | **Estimation.** How long will a unit of work take, what will its result be worth, and how are both estimates calibrated? | layer 1 |
| D4 | **Portfolio.** Which endeavors, on deliverables and on assets, are active, which start, and which are paused or dropped? | D1, D3, D5 |
| D5 | **Allocation.** How is the capacity divided among the categories of work, and how is it divided when the demand exceeds it? | D2, with D7 |
| D6 | **Placement.** When, within a cycle, does each category of work receive its time? | D1, D5, D7 |
| D7 | **Commitment and intake.** Which work is promised for an iteration, and to whom, does it fit the capacity and its deadlines, and how does work enter a plan between two plannings? | D1, D2, D3, with D5 |
| D8 | **Ordering and work in progress.** Which task comes next, and how many units of work may stand started and unfinished at once, at each level? | D7, D10 |
| D9 | **Termination and acceptance.** When does a unit of work stop, and who checks its result against the criteria of its aim? | D3 |
| D10 | **Coordination.** On whom does the work wait, who waits on it, and who performs it? | layer 1 |
| D11 | **Maintenance.** How are the existing outputs kept at their standard? | D5 |
| D12 | **Adaptation.** How are the estimates, the policies and the plans revised from what happened? | D3, with R1 |
| D13 | **Risk.** Which uncertain events threaten an end, a date or a wait of the plan, and how is each event treated? | D3, D10 |

## Boundaries between questions

Each decision has one home, and the other questions that bear on it supply its inputs:

- the four decisions on a candidate, commit, defer, delegate and drop, belong to D7; D10 supplies the performers;
- sending a fault to an urgent repair, or deferring it, belongs to D7; D11 supplies the nature of the fault;
- dropping an endeavor belongs to D4, and the stop of a unit of work belongs to D9.

The introduction of the method from the current practice of the agent belongs to the user documentation, and not to the model.

## Layer 3: representation

| Id | Question | Prerequisites |
| --- | --- | --- |
| R1 | **Records and views.** Which facts are recorded, and by whom, so that every rule reads a recorded fact, and which views present them to the agent and to the parties? | layer 1, D1 to D11 and D13, with D12 |

## Method

The questions are built and settled by the method that the meta-framework [daedala](https://github.com/esther-poniatowski/daedala/blob/d71ed86fcfc260deb96bfdbc3d89dec25eb966d2/docs/methodology/_index.md) stated on 2026-11-22. The [lifecycle](https://github.com/esther-poniatowski/daedala/blob/d71ed86fcfc260deb96bfdbc3d89dec25eb966d2/docs/methodology/lifecycle.md) of that method orders the states of the work, and its [references](https://github.com/esther-poniatowski/daedala/blob/d71ed86fcfc260deb96bfdbc3d89dec25eb966d2/docs/references/_index.md) state its grounds. Daedala retired that method on 2026-11-24 and rebuilds it in its [design workspace](../../../daedala/docs/design/_index.md). This note holds only the instance of the retired method for `horai`.

> [!WARNING] Method paused
> The author paused the work on 2026-11-22. The method restarts from its first state under the lifecycle of daedala, with the schemas, templates, checks and commands that daedala is to provide. Until then, the artifacts below are provisional.

| State of the lifecycle of daedala | Artifact of `horai` | Status on 2026-11-22 |
| --- | --- | --- |
| Situation framed | the [class of problems](../kernel/foundations/problem-class.md) and the question Q0 | partial: no situation record states the purpose, the accepting authority, the users, the boundary, the constraints and the governance |
| Uses declared | the situations of the [profiles](../profiles/_index.md) and of the plan of the author | pending: the situations are not converted into acceptance questions with their pass rules |
| Evidence and sources appraised | the [inventory of the frameworks](frameworks/_index.md), the [search of the frameworks](frameworks/search.md), and the [status of the evidence](../kernel/foundations/evidence-status.md) | partial: the first wave is written; no record states what `horai` takes from each framework |
| Criteria admitted, and route-local choices resolved | the [comparisons of strategies](strategies/_index.md) and the decision records | pending: no comparison is written under the decision records of daedala |
| Semantics controlled | the concordance of terms | not started |
| Framework assembled | the kernel and the specification | written before the method |
| Framework evaluated | none | not started |
| Baseline accepted, and revision | the decision records, amended in place | pending: revision is to follow the impact sets of the change control of daedala |

The questions above, their layers, their groups and their boundaries are the design questions of this instance. The protocol below is the record of discovery and of the appraisal of sources of this instance.

## Inclusion of the frameworks

- **Domains.** The inventory covers project management, agile and flow methods, personal organization, objectives and results, operations and maintenance, accounting and capital, the modeling of functions, and the typologies of problems.
- **Search.** The search covers the standards bodies, the guides published by the authors of the frameworks, the bibliographic databases and the practitioner literature of each domain. The note on the [search of the frameworks](frameworks/search.md) records the sources searched, the search terms, the log of the queries and the verdicts, so that the completeness of the inventory can be assessed.
- **Sources.** A framework is read in its primary source: its standard, its guide, or the book of its authors. A secondary source is used only when no primary source is accessible, and the note marks it.
- **Admission.** A framework is admitted when it prescribes an answer to at least one question of layers 1 to 3. A theory is admitted when it establishes a result on one of those questions.
- **Tiers.** A framework that prescribes answers to at least five questions of layers 1 to 3 receives a full note. Any other admitted framework receives a short note, which holds only the overview and the sources, and which the comparisons may still cite.
- **Theories outside the domains.** The classes of candidates outside the domains above, such as operations research, decision analysis and the psychology of goals, are not searched as domains. Their theories enter the inventory of theories when a comparison needs them as grounds.
- **Order.** Within each domain, the frameworks expected to answer the most questions are read first.
- **Completeness.** Every framework that the search finds and that meets the criterion of admission is read. The inventory has no rule of saturation.
