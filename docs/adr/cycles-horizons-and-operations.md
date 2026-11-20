---
tags:
  - decision
status: accepted
created: 2026-11-19
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Cycles, horizons and operations
  - Cycle
  - Horizon of a planning
  - Operation of a planning
  - Round
  - Season
  - Cool-down
  - Adjust
  - Unscheduled planning
---
# Cycles, horizons and operations

> [!QUESTION] Goal: how does a user declare the recurring periods at which a plan is redone, so that one procedure of planning serves every cycle and reproduces the default day, week, round and season?

The decision on [plannings across horizons](plannings-across-cycles.md) made one policy common to the four plannings of the method, and first listed six parameters by which the plannings differ. The author found five defects that remained:

- **Fixed levels.** The method fixed four levels, the day, the week, the cycle and the strategic level. A user could neither add a level, such as a teaching semester, nor declare the period of one. The cadence of the strategic level was stated twice: the research profile stated a strategic horizon of a quarter, and the task of the strategic planning recurred by its own rule.
- **Two meanings of "horizon".** The term named both how often a plan is redone and how far ahead a planning looks. A strategic planning held every two cycles tests deadlines further ahead than its period.
- **"Cycle" for one level.** Every level recurs, yet only the level of four to six weeks was called a cycle.
- **A cool-down of one level.** Only the cycle had a cool-down, and the cool-down also held the strategic planning and the cycle planning. Therefore, the placement of a planning depended on a cool-down.
- **No retrospective step.** The common policy held no step that reviews the ending period, although the activity *reviewing* names the retrospective step of a planning.

## Decision

- **Cycle.** A **cycle** is a recurring period at which a plan is redone. The user declares the cycles. Each occurrence of a cycle is an **iteration** of that cycle, and the **period** of the cycle is the length of one iteration.
  - A cycle contained in a longer declared cycle names that cycle as its parent.
  - The period of a parent holds a whole number of the periods of its child.
- **Horizon.** The **horizon** of a planning is the span ahead that the planning examines. The horizon is distinct from the period of the cycle, and may exceed it, so that a plan is redone before its horizon ends.
- **Default cycles.** The default profile declares four cycles: the day, the week, the **round**, formerly the cycle, and the **season**, formerly the strategic level. Their plannings are the day planning, the week planning, the **round planning**, formerly the cycle planning, and the **season planning**, formerly the strategic planning.
- **Declaration of a cycle.** A cycle states the properties below:
  - its key, its period, its parent and its horizon;
  - the kind of record that its planning commits: endeavors, work packages or tasks;
  - the operations of its planning, and the records that its review examines;
  - the placement and the duration of its planning.
- **Records committed.** Two cycles may commit the same kind of record. Endeavors, work packages and tasks are each committed by at least one declared cycle; every endeavor is committed alike, as the decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) states.
- **Reference to the commitments.** Each commitment of a record adds an event `committed` to the record, and the field `in` of the event names the entry of the log of plannings. For example, a task committed by a declared fortnight and by the week holds two events `committed`, in `2026-11-09/fortnight` and in `2026-11-16/week`. The events replace the field `committed_in`, formerly `committed_by`, as the decision on [decisions and events](decisions-and-events.md) states.
- **Review.** Every planning reviews the ending iteration before it takes in the proposals. Each cycle declares the records that its review examines.
- **Candidates of a commitment.** The step of the common policy that commits records takes its candidates from two sources: the proposals first, then the records drawn from the plan of the cycle above, by rank and dependencies. No operation selects them. The operation *allocate* bounds the commitment. At the planning whose cycle commits endeavors, the cap of a bucket, the order of the candidates and the commitment criteria also bound it.
- **Operations.** A planning performs operations drawn from one catalog, and each cycle declares the operations of its planning.
  - **Assess:** compare the thresholds of the aims, and the hard and soft deadlines, with the recorded work. Test the feasibility of the deadlines within the horizon of the planning, at the grain of the cycle below, as the decision on [dates and urgency](dates-and-urgency.md) states.
  - **Allocate:** fit the work to the amounts of the buckets.
  - **Distribute:** place the work in time, in blocks, request windows and appointments.
  - **Take in:** decide the unexpected tasks, from the inbox, the [lateral entries](../kernel/processes/plannings.md#^lateral-entries) and the test of urgency.
  - **Adjust:** restore a plan whose commitments no longer fit, by the order of adjustments.
  - **Acknowledge:** read the events of members, and record whether the user has understood each task authored by another than the user, `understood` or `needs_clarification`.
  - **Focus:** choose a main task and other marks among the committed tasks. The marks order the work and commit nothing.

  The operation *admit* is retired: its rules apply at the step of commitment of the planning whose cycle commits endeavors, the season by default, as the decision on [decisions and events](decisions-and-events.md) states.
- **Procedure of an operation.** Each operation declares a procedure of steps. Each step names its performer, the user, a member or a tool, and the records that it reads and writes. horai ships a default procedure for each operation, and the settings assign the performers.
- **Unscheduled planning.** An **unscheduled planning** is a planning triggered by an event, not by the calendar, such as a failed feasibility test, an unexpected task that does not fit, or an overrun. It performs the operation *adjust*.
  - A cycle adjusts its plan only when it declares *adjust*. A cycle that declares *adjust* holds an unscheduled planning when one of its commitments breaks.
  - Every default cycle declares *adjust*.
  - A failure that a cycle cannot absorb passes to its parent.
  - An unscheduled planning writes its own entry in the log of plannings.
- **Events of members.** Every planning may read the events of members to plan the coming iterations.
- **Placement of a planning.** Each cycle declares where its planning sits in its iteration, independently of any cool-down. Plannings that fall on one date are held from the longest cycle to the shortest.
- **Time of a planning.** A cycle longer than the week reserves the duration of its planning in the week that holds the planning. The reserve is set aside before the shares are divided, as the budget of a preparation is, and belongs to the overhead. The reserve of the overhead per week covers the day plannings, the week planning and the close of each day, `PT1H25M` by default.
- **Cool-down.** A **cool-down** is one span at the end of each iteration of a cycle, served by the reserves placed there. Each such reserve keeps the form of a bucket and adds only its placement. A cool-down is optional at every cycle, the round included.
  - A cool-down serves the work on debt, and absorbs overrun.
  - Every work package under a budget may draw on the cool-down of its cycle when it overruns. A work package that states a question never draws on it, since it ends at its appetite.
- **Rules stated on a cycle.** A rule designates a cycle by an operation or a kind of record of its declaration. For example, a rule names "the cycle that allocates on the outer side", which is the round by default. The keys of the default cycles appear only in the default declarations and in the default procedures.
- **Iterations in the calendar.** The calendar records an iteration of any declared cycle in a record of type `horai:iteration@1` under `calendar/iterations/`, which names its cycle. The record of a cycle, `horai:cycle@1` under `calendar/cycles/`, is retired.
- **Parameters counted in iterations.** The parameter `cycle_length` is retired, since the declaration of the round states its period. The parameters `stall_cycles` and `orphan_cycles` become `stall_iterations` and `orphan_iterations`, counted in iterations of the cycle that commits the work packages, the round by default.
- **Recurrence.** A rule of recurrence counts the iterations of a named cycle, such as two iterations of the round. The default rules `daily`, `weekly` and `cycle` become the keys of declared cycles, `day`, `week` and `round`, and the designator `C` is retired.
- **States of commitment.** A state of commitment that names a cycle is the key of a declared cycle: the state `cycle` becomes `round` by default, and the state `week` keeps its name.
- **Durations of the plannings.** The parameter `ritual_durations` is retired, since the declaration of each cycle states the duration of its planning. The task of the overhead that holds a planning is named `<key>-planning` after the key of its cycle.

## Constraints that decide the design

- **One process at every cycle.** The author requires a process as uniform as possible across the agents, the users and the cycles.
- **The log of plannings already names the cycle.** The entry of the log of plannings is keyed by its date and its cycle, and a committed record names that entry. Therefore, a declared cycle changes neither the form of a log entry nor that of a committed record.
- **A rule follows the kind of record committed, not the length of the period.** The marks of the day commit nothing. A committed endeavor stays committed until it is paused, dropped or completed, as the decision on [milestones and roadmaps](milestones-and-roadmaps.md) states. A recurring task is always in the state `week`. Moreover, two default cycles already commit tasks: the week planning commits the tasks of the week, and the day planning commits the urgent tasks that it takes into the week.
- **A property is stated once.** A cool-down that restated an amount, a bound and buckets would duplicate the form of a bucket.
- **The method stays separate from the values of a domain,** as the decision on the [three-layer architecture](three-layer-architecture.md) states, so the cycles of a domain are declared, not built into the method.
- **A term of the references is kept where one exists,** as the [explicit names](explicit-names.md) state. In operations research, the planning horizon is the span that a plan covers, and a plan redone at each period over a longer horizon is a rolling horizon. Outside the reference notes, see Sethi and Sorger, "A theory of rolling horizon decision making", *Annals of Operations Research* 29 (1991), pages 387 to 415.

## Options weighed

- **Four fixed levels, with configurable periods, cool-downs and reviews, and extra levels that only review.** Rejected: no level that commits work could be added or removed, such as a teaching semester that commits courses.
- **"Ritual" or "iteration" for the recurring period.** Rejected by the author in favour of "cycle". "Ritual" names the meeting, and the method already calls that meeting a planning.
- **"Role" for the acts of a planning.** Rejected by the author: the agent settings name the roles of the agent, and the term merged the kind of record committed with the operations of a planning.
- **"Activity" for an operation.** Rejected by the author: an activity is the verb of a task, with a signature and a complexity, and a planning is itself a task of the activity *planning*.
- **A fixed role per level, among them "mark the day".** Rejected by the author: marking became the operation *focus*, available to any cycle.
- **One cycle per kind of record committed.** Rejected by the author.
- **A kind of record committed by no cycle.** Rejected by the author: the kind would not be operational.
- **Periods that need not nest.** Rejected by the author: a week that lies across two calendar months has no single plan above it to read.
- **A mandatory cool-down that holds the planning of its cycle.** Rejected by the author: at the day, the cool-down would shrink to the planning and serve neither debt nor overrun, and a cycle without slack would have to hold one.
- **A cool-down as a mechanism of its own.** Rejected by the author: it would restate the form of a bucket.
- **A cool-down only at a cycle that allocates.** Rejected: a placed reserve is available at any cycle over which reserves are stated.
- **Adjustment only at the round.** Rejected by the author: an unscheduled planning is triggered by an event at any cycle.
- **"Readjust" and "readjustment".** Rejected by the author in favour of *adjust*, which applies the order of adjustments and records the adjustment entries. The planning that an event triggers is named an unscheduled planning, since "an adjustment" already names one recorded change of that order.
- **Adjustment without a declared operation.** Rejected by the author: a cycle adjusts its plan only when it declares *adjust*.
- **An operation *select* or *pull* that draws the candidates from the plan above.** Rejected by the author: every cycle that commits records draws its candidates in the same way, so the draw belongs to the common policy. Moreover, "selection" already names the choice of the next task inside a block.
- **The time of a planning drawn from the cool-down, or a larger reserve of the overhead per week.** Rejected by the author: the first draws on two sources depending on the placement, and a week that holds a season planning would exceed the second.
- **Overrun drawn only by non-negotiable work packages.** Rejected by the author: non-negotiable work packages are rare.
- **`committed_by`.** Rejected by the author: the name evokes a person, whereas the value names an entry of the log. `committed_at` was rejected as well, since it suggests a timestamp.
- **The former names of the cycle renamed after the round,** such as `horai:round@1` and `round_length`. Rejected by the author in favour of names counted in the iterations of a declared cycle: names after the round hold only for the default cycles.
- **"Period" for an occurrence of a cycle.** Rejected by the author in favour of "iteration": "period" also names a length, the span of a target and an ISO 8601 duration. "Iteration" was earlier rejected for the cycle itself, and names here one occurrence of a cycle.
- **A weekly reserve of the overhead that also covers the round and season plannings.** Rejected by the author: those plannings are reserved in their own week, so the weekly reserve would count them twice.
- **"Phase", "stage", "sprint" or "increment" for the round.** Rejected: a phase and a stage belong to a deliverable, and a sprint carries the meaning of Scrum.

## Consequences

- This decision amends in place:
  - the decision on [plannings across cycles](plannings-across-cycles.md): the names of the plannings, the review step, the candidates of a commitment, the values of a proposal, the events of members, and the declaration of a cycle in place of the parameters of a horizon;
  - the decision on the [fit of work to capacity](fit-of-work-to-capacity.md): the round, and the cool-down that absorbs overrun;
  - the decision on [buckets and capacity allocation](buckets-and-capacity-allocation.md): a reserve may be placed in a cool-down, and the time of a planning longer than the week is reserved in its week;
  - the decision on [members and delegation](members-and-delegation.md): every planning may read the events of members;
  - the [explicit names](explicit-names.md);
  - the decisions on the [ratified ontology](ratified-ontology.md), on [aims and targets](aims-and-targets.md), on the [vocabulary of activities](activity-vocabulary.md), on [stores of actions and the life of a task](stores-of-actions-and-task-life.md) and on [settings, profiles and records](settings-and-profiles.md): the names of the round and of the season planning, the rules stated on a cycle, and the record of an iteration.
- This decision replaces points of three older decisions, each naming it in a callout:
  - the placement of the strategic review in a cool-down, the designator `C` and the default rule `cycle`, stated by the decision on [strategic review and recurrence rules](strategic-review-and-recurrence-rules.md);
  - the default rules `daily`, `weekly` and `cycle` of `recurs`, stated by the decision on [dates, reviews and recurring tasks](dates-reviews-and-recurring-tasks.md);
  - the parameter `ritual_durations` and the count of `orphan_cycles`, stated by the [ratified core rules](ratified-core-rules.md).
- The value of `proposed_for`, the key of an entry of the log of plannings and the field `per` of a bucket become the key of a declared cycle: `day`, `week`, `round` or `season` by default.
- In the records written before this decision, "cycle" names the round, such as a work package "finished within one cycle".
- Each operation has a default procedure of its own. The procedure of a planning composes the common policy with the procedures of the operations that its cycle declares.
- The current plannings correspond to the default declarations below. The restated procedures will state these declarations.

  | Cycle | Period | Records committed | Operations |
  | --- | --- | --- | --- |
  | Season | two rounds | endeavors | assess, adjust |
  | Round | four to six weeks, whose last week is the cool-down | work packages | assess, allocate on the outer side, distribute the request windows, adjust |
  | Week | one week | tasks | assess, take in, allocate on the inner side, distribute, acknowledge, adjust |
  | Day | one day | tasks committed into the week | take in, acknowledge, focus, adjust |

- The kernel notes, the procedures, the specification and the profiles adopt the cycles, the horizon, the operations and the new names when they are restated. At that restatement, the procedures on the cycle planning and the strategic planning are renamed.
- The decision on [milestones and roadmaps](milestones-and-roadmaps.md) retires the phase and the stages of a deliverable, and replaces the rule that stopped a deliverable on its phase by a signal for a decision.
- The decision on [decisions and events](decisions-and-events.md) amends this decision in place: it retires the operation *admit*, restates *acknowledge* as the understanding of a task, and replaces `committed_in` by the events. The decision on [dates and urgency](dates-and-urgency.md) amends it in place: the test of feasibility belongs to *assess*. The decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) amends it in place: the endeavors replace the deliverables and investments among the records committed.
- Sixteen questions remain open:
  - the names of the fields of a declaration of a cycle, and the identifiers of the operations;
  - the file that holds the declarations of the cycles, the domain profile or the agent settings, since the decision on [settings, profiles and records](settings-and-profiles.md) leaves the place of the lengths open;
  - whether the cycles form one chain, or whether two cycles may share a parent, and whether each iteration of a child must start with an iteration of its parent;
  - whether a cycle may commit no kind of record, and the check of the declarations that leave a kind of record uncommitted;
  - the default horizon of each cycle, such as a horizon equal to the period, and the horizon of the season;
  - the notation of a rule of recurrence that counts the iterations of a named cycle, and the fields of the record of an iteration;
  - whether the cadence of a planning is the period of its cycle or the rule of recurrence of its task of the overhead, which the decision on [strategic review and recurrence rules](strategic-review-and-recurrence-rules.md) chose for the strategic review;
  - the form in which a cycle states the placement of its planning, and the field by which a reserve is placed in a cool-down;
  - the steps of the common policy that an unscheduled planning follows, since no iteration ends at it, and the key of its log entry when it falls on the date of a scheduled planning of its cycle;
  - the candidates of the longest cycle, which has no plan above it to draw from;
  - a failure passed to a parent that does not declare *adjust*;
  - whether the default declaration of the day examines any record in its review;
  - how an overrun drawn on a cool-down counts against the reserves placed there;
  - the fields of the log entry of a cycle that declares the operations *focus* or *acknowledge*, which the explicit names state only for the entry of a day planning;
  - the form of the procedure of an operation, and the field by which the settings assign a performer;
  - the expiry of the commitments of two cycles that commit the same record.
