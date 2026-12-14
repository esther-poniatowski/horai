---
tags:
  - index
index: "[horai documentation](docs/_index.md)"
aliases:
  - Architecture decisions
---
# Architecture decisions

Records the choices of method that later work on `horai` must respect, so that a reader can judge whether a changed constraint reopens one of them.

> [!IMPORTANT] Form of a decision record
> Each record states the decision, the constraints that forced it, the options weighed and its consequences. Its frontmatter states its status and its dates. A decision on the software itself may instead follow the [long template](adr-template.md).

## Ratified foundation

> [!IMPORTANT] Status of the records
> A record of status `accepted` was ratified by the author, and a record of status `superseded` was replaced by a ratified one. Every other record is a proposal.

- [Kernel with research first](kernel-with-research-first.md): decides for which agents the software is built first
- [Constraints of the software](software-constraints.md): decides the constraints that every part of the software respects
- [Python core and Obsidian plugin](python-core-and-plugin.md): decides where a plan lives and where its rules are computed
- [Ratified commitments](ratified-commitments.md): records which commitments of the method the author ratified, and the non-negotiable mark
- [Ratified ontology](ratified-ontology.md): records the objects that the software manipulates
- [Record formats](record-formats.md): decides in which files and notations the records of a plan are stored
- [Distributed records](distributed-records.md): decides how the records of a plan sit beside the projects and folders that they concern
- [Alignment with the time-management course](time-management-alignment.md): decides which methods of the course the method takes up, and how its terms relate to theirs
- [Typical week and types of deliverable](typical-week-and-deliverable-types.md): decides how the time of the agent and the kinds of its results are recorded
- [Explicit names](explicit-names.md): decides the names of the fields of the records and of their values
- [Appointments and stages](appointments-and-stages.md): decides how preparation, appointments without a slot, changes of one block and the stages of a deliverable are recorded
- [Buckets and capacity allocation](buckets-and-capacity-allocation.md): decides how each class of work receives its share of the time of the agent
- [Properties apart from the trigger](properties-apart-from-the-trigger.md): decides which properties of a stream govern the checks of energy, the overrun and the appointments
- [Dates, reviews and recurring tasks](dates-reviews-and-recurring-tasks.md): decides which records hold the departures of dates, the start of each week of commitment, and recurring work
- [Request windows and stages](request-windows-and-stages.md): decides how request windows are placed, and how a stage of a deliverable becomes a milestone
- [Stores of actions and life of a task](stores-of-actions-and-task-life.md): decides where a folder keeps its actions, and how a task states its wording, its life, its demand and its boundaries
- [Strategic review and recurrence rules](strategic-review-and-recurrence-rules.md): decides the procedure of the strategic review, and the rules by which a task recurs
- [Keyed records, groups of fields and requests](keyed-records-groups-and-requests.md): decides how the records of a store are identified, and how a task states its dates, risk, dependencies, exchanges and marks of the day
- [Answers, decisions and outputs](answers-decisions-and-outputs.md): decides how a task states the output that it produces and the fields that its activity calls for, and how a work package names its result
- [Settings, profiles and records](settings-and-profiles.md): decides where the settings of a plan sit apart from its records, and which file declares the vocabulary of a domain
- [Parties, derived deliverables and the lifetimes of the profile](parties-and-derived-deliverables.md): decides where a party is described, how a derived deliverable counts under the cap, and whether the situation carries a date
- [Uniform selection and recurrence](uniform-selection-and-recurrence.md): decides the single rule by which a cycle selects its items, the time of every stream with committed work, and the periods of appointments
- [Ratified core rules](ratified-core-rules.md): fixes the rules of the core before the first increment, and ratifies the amendments of its documentation gate
- [Roles, outputs and activities](roles-outputs-and-activities.md): decides how a piece of work is classified by its role, its outputs and its activities
- [Workstreams and direction](workstreams-and-direction.md): decides how the relation of a task to the capacity of the agent follows from its target output and its direction
- [Vocabulary of activities](activity-vocabulary.md): decides which activities the default domain profile declares, with their signatures and default directions
- [Aims and targets](aims-and-targets.md): decides what an aim states, and how the season planning compares each role with its targets and admits its deliverables
- [Classes of service](classes-of-service.md): decides what the class of service of a task names, and how the response to a request is named
- [Members and delegation](members-and-delegation.md): decides how the AI agent runs to which the user delegates work enter a plan
- [Plannings across cycles](plannings-across-cycles.md): decides how each planning takes in the proposals of every author and records its commitments
- [Fit of work to capacity](fit-of-work-to-capacity.md): decides how a planning fits the work that it commits to the time of each bucket
- [Wait records](wait-records.md): decides how an awaited response or event is recorded for the tasks that depend on it
- [Cycles, horizons and operations](cycles-horizons-and-operations.md): decides how a user declares the recurring periods of a plan, and the operations performed at the planning of each period
- [Outputs and capital](outputs-and-capital.md): decides into which classes the outputs of the work fall, and which bounded effort serves an asset
- [Aims, criteria and thresholds](aims-criteria-and-thresholds.md): decides on which objects an aim bears, and which kinds of criterion it states
- [Milestones and roadmaps](milestones-and-roadmaps.md): decides how the way of an endeavor to its completion is recorded and planned
- [Allocation by target output and direction](allocation-by-target-output-and-direction.md): decides along which axes the capacity allocation divides and bounds the time of the agent
- [Dates and urgency](dates-and-urgency.md): decides which records carry which dates, who sets each date, and which rule reads it
- [Decisions and events](decisions-and-events.md): decides which decisions a planning takes on each record examined, and how each record keeps their history
- [Standing outputs and endeavors](standing-outputs-and-endeavors.md): decides which outputs stand and which complete, and how a bounded effort names the output changed by it

## Division of the software

- [Tracking and planning](tracking-and-planning.md): decides which part of the software owns each field of the records, so that an agent records its work before it adopts the planning method

## Architecture of the method

- [Three-layer architecture](three-layer-architecture.md): decides how the general method is separated from the values and the processes of a domain
- [Extensions of the kernel](kernel-extensions.md): decides how reactive work, external parties, imposed deadlines and quantified cost enter a method for one agent

## Decisions of the first review

> [!NOTE] Vocabulary of these records
> The five decisions below were taken on the research instance, before the generalization, and keep its vocabulary: the streams P, T, B and L are those of the [research profile](../profiles/research.md), now identified as `inquiry`, `tools`, `bibliography` and `training`, of the former stream roles production, tooling, survey and training. Each decision holds for the kernel.

- [Variance classes in place of a Pareto law](variance-classes.md): decides on which work an appetite replaces an estimate
- [Phase-dependent planning](phase-dependent-planning.md): decides where a plan states milestones and their graph
- [Constraint logic for enablement](enablement-constraint-logic.md): decides how the time given to means is bounded
- [Weekly note in place of a milestone invariant](weekly-note.md): decides how the progress of a week is attested
- [Day theming](day-theming.md): decides the unit of time to which a stream is assigned

## Decisions of the second review

- [Cumulative feasibility of deadlines](cumulative-feasibility.md): decides how several deadlines are tested against one capacity
- [Valuation at the milestone](milestone-level-valuation.md): decides at which level worth is compared, and how a renewal is judged on worth
- [Policies and estimates](policies-and-estimates.md): decides which parameters the logs may revise
- [Minimal core](minimal-core.md): decides how the overhead of the method is bounded
- [Additional dimensions](additional-dimensions.md): decides which features of the agent and of its relations the kernel represents
