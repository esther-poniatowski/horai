---
tags:
  - theory
  - wip
index: "[horai documentation](docs/_index.md)"
aliases:
  - Design overview
---
# Design overview

> [!QUESTION] Goal: which objects classify work, carry its hours and its time, and hold the work not yet placed, so that a reader can place each note and each record before reading it?

> [!WARNING] Design under adoption
> The decision records linked below state this design, and the kernel notes, the procedures, the profiles and the specifications are restated on it. The specifications describe the target of the implementation. The schemas, the loader, the rules, the tests, the guide to the commands and the pilot still follow the former design, built on streams, yields, the triggers of streams, phases and stages.

## Roles, capital and aims

- A **role** is a mission assigned to the agent and evaluated by a party through the deliverables required of it, such as the roles of researcher, teacher or administrator. An agent holds one role or several, as the decision on [roles, outputs and activities](adr/roles-outputs-and-activities.md) states. Each role lists the parties that evaluate it in `evaluated_by`, a single declared party or several, and `check` rejects an `evaluated_by` that names an undeclared party.
- A target output either completes or stands, as the decision on [standing outputs and endeavors](adr/standing-outputs-and-endeavors.md) states. A type of deliverable states `completes`, `true` by default, and a type with `completes: false` is **standing**: its deliverables never complete, state a standard of indicators and receive maintaining work, such as the platform of a team. A deliverable may override the value of its type. A one-shot deliverable stays one-shot, and a new edition is a new one-shot deliverable. Every asset stands. A standing output is declared, and only its endeavors are committed. The planning of the cycle that commits endeavors, the season planning by default, records the events `paused`, `resumed`, `released` and `retired` of a standing output. An asset released to a party keeps its record, its identifier and its events, which move to `plan/deliverables/` under the schema `horai:deliverable@1`, with `completes: false`. From then, it is a standing deliverable, by the [release of an asset](kernel/objects/output.md#^release).
- The endeavors form a **flow**, counted over a period, and the standing outputs a **stock**, measured at a date. The **capital** of the agent is the stock of its assets, such as a tool, a template, a competence or its network of contacts, as the decision on [outputs and capital](adr/outputs-and-capital.md) states. The **obligations** of the agent are the stock of its standing deliverables, owed by the agent to parties.
- An **aim** states an intention with its criteria, as the decision on [aims, criteria and thresholds](adr/aims-criteria-and-thresholds.md) states. An aim bears on a type, never on one deliverable or one asset. On the side of the deliverables, an aim bears on a deliverable type of a role, such as peer-reviewed articles for the role of researcher. On the side of the assets, an aim bears on a type of asset, such as extending the network of contacts of the agent. The agent settings declare the roles apart, in `roles: {<id>: {description, evaluated_by}}`, and the aims of both sides in one list, `aims: {<id>: {type, roles, thresholds, commitment_criteria, acceptance_criteria, indicators}}`. An aim on a deliverable type lists exactly one role in `roles`, and the hours of its deliverables are charged through that role, its parent. An aim on a type of asset lists the roles that its assets serve, which the review reads, whereas the hours of those assets stay with the capital. A deliverable and an asset both name their `aim`, and their type follows from it.
- A criterion is one of four kinds, by the rule that reads it and the time of the reading:
  - a **commitment** criterion is read on one candidate at its commitment, in the field `commitment_criteria`;
  - an **acceptance** criterion is read on one instance at its completion, in the field `acceptance_criteria`. It is either a condition that the agent checks, or an indicator at a level, `{indicator, bound, level}`, read from the log of indicators;
  - a **[threshold](kernel/objects/role-and-aim.md#^threshold)** is a level required of a count of instances or of an indicator by the close of a period. A threshold on deliverables states `{count, per, milestone}`, such as `{count: 2, per: P1Y, milestone: accepted}`, and counts the deliverables that reach that milestone within the period. One aim may state several thresholds. A threshold on a count of an aim on a type of standing output counts the endeavors on the outputs of that type, in the form `{count, per, milestone, type}`, whose optional `type` names the type of endeavor counted. A threshold of an aim on a type of asset may also bound an indicator of each of those assets in the form `{indicator, bound, level, per}`. A count reads the flow, and an indicator reads the stock;
  - an **indicator** is a quantity with a direction and no level, reported at the review.

  Every standing output, a standing deliverable or an asset, states its **standard**. The output declares its indicators in `indicators`, each with its `description` and optionally a `bound`, a `level` and a period `per`. The field `bound` takes the values of the bound of a bucket, `at_least`, `exact` or `at_most`, with the same meaning. The indicators that state a bound and a level form the standard. An indicator of the standard may state an optional `alert`: when a recorded value crosses it, the next planning that reads the log of indicators is due to create a maintaining task. A standing type may declare default indicators. Each of its outputs merges its own indicators with them key by key: it states only the changed fields, adds new keys, and removes an inherited indicator with `null`. An aim and an endeavor may declare indicators in the same form. The agent records the observed values in the [log of indicators](specification/log-record.md#^indicator-entry), and never in the record of the output or in the settings.

## Hierarchy of charging

Each unit of work names at most one parent, so the hours of a task count once at each level above it. The hours of a task rise along one of two chains, as the decision on [aims, criteria and thresholds](adr/aims-criteria-and-thresholds.md) aligns them:

- on the side of the deliverables: role → aim on a deliverable type → one-shot deliverable → milestone → work package → task, or role → aim on a deliverable type → standing deliverable → endeavor record → milestone → work package → task;
- on the side of the assets: capital → aim on a type of asset → asset → endeavor record → milestone → work package → task.

The milestone is a step of the chain only for a work package that names one. Such a work package adds its hours under that milestone. The milestone then reads the time spent reaching it against its `estimate`, a duration in ISO 8601. When a work package names no milestone, such as maintaining work on a standing output, the work package charges its parent directly.

| Level | Object | Parent | Declared in |
| --- | --- | --- | --- |
| Role | a mission evaluated by a party | — | agent settings, `roles` |
| Capital | the stock of the assets of the agent | — | the records of the assets |
| Aim on a deliverable type | an intention with its criteria, on a deliverable type of a role | the one role listed in its `roles` | agent settings, `aims` |
| Aim on a type of asset | an intention with its criteria, on a type of asset | capital | agent settings, `aims` |
| Deliverable | an output yielded to a party, one-shot or standing; a one-shot deliverable is an [endeavor](adr/standing-outputs-and-endeavors.md), judged by the typical acceptance criteria of its aim, with its roadmap; a standing deliverable states a standard; its own target output | aim, named in `aim` | plan record |
| Asset | a standing output of the class asset, such as a library, a grading template or a competence of the agent, of the type `domain-competence`; never charged to a role | aim, named in `aim` | plan record, `plan/assets/<id>.yml` |
| [Endeavor record](adr/standing-outputs-and-endeavors.md) | an endeavor on one standing output, with its acceptance criteria and its roadmap; its hours are charged to that output | the standing deliverable or the asset, named in `serves` | plan record, `plan/endeavors/<id>.yml` |
| [Milestone](adr/milestones-and-roadmaps.md) | a checkable state of an endeavor, with an optional `estimate` of the work that reaches it | the endeavor, in its list `milestones` | plan record of the endeavor |
| [Work package](adr/milestones-and-roadmaps.md) | a set of tasks with one budget, aimed at the next milestone of its parent, named in `milestone`; finished within one iteration of the cycle that commits it, by default the round; stating an output, or a question with an appetite | the deliverable, the endeavor record, the asset or the overhead that it names in `serves`, or none | store of actions |
| [Task](adr/stores-of-actions-and-task-life.md) | one action, stating its activity once committed, and possibly its output | a work package; for a loose task, the overhead, a deliverable, an endeavor record, an asset or none, by the [parent rule](kernel/objects/work-hierarchy.md#^parent-rule) | store of actions |

- An **endeavor** is a bounded effort, committed, with acceptance criteria and a roadmap of milestones, as the decision on [standing outputs and endeavors](adr/standing-outputs-and-endeavors.md) states. An endeavor is a one-shot deliverable, whose record fuses the output with its single endeavor, or an endeavor record on a standing output. The [endeavor record](kernel/objects/output.md#^endeavor-record) of the kernel states that the term "investment" is retired. The rules shared by both forms are stated once, on the endeavor: commitment, the cap of a bucket, the events, the milestones, the signal of a stalled roadmap and completion. An endeavor is completed when its acceptance criteria hold, and its event `completed` dates that completion. When the planning cannot commit, pause or drop a bounded effort on its own, or when the effort has no acceptance criteria of its own, the effort is a milestone of the endeavor that it advances, by the [test of the endeavor](kernel/objects/milestone.md#^boundary-test). Such a milestone may be a [gate](kernel/objects/milestone.md#^gate). The field `decides` of a gate lists the decisions put to the planning, among `continue`, `pause`, `reduce` and `drop`. A gate reached triggers an unscheduled planning of the cycle that commits endeavors, the season by default, which records its decision: the event `paused`, `reduced` or `dropped` of the endeavor, or the endeavor listed under `continued` in the entry of the planning. That planning runs the operation *adjust* when its decision changes the plan.
- Work whose standard belongs to several assets together, such as the modularity of the interactions between tools, is charged to an asset that represents their ensemble, such as `tool-suite`. A task is charged whole to one target output, and its hours are never divided.
- The **agent settings** describe the situation of one agent: its roles, its aims, its buckets, its scale of worth, its hours of high energy, its overrides of the parameters and its enabled mechanisms. The **domain profile** declares the vocabulary of a domain: the types, the activities and the kinds of party. The decisions on [settings, profiles and records](adr/settings-and-profiles.md) and on [aims, criteria and thresholds](adr/aims-criteria-and-thresholds.md) separate them.
- A **store of actions** is the single file of a folder holding its work packages and its loose tasks. The work packages are planned over each [round](kernel/objects/cycle.md#^round) by default.
- The **overhead** is a root beside the roles, for the tasks whose target output is a management output, such as a plan or a review of a period. Among them are the planning rituals that plan every role at once: the day planning, the week planning, the round planning and the season planning.

## Milestones and roadmaps

These rules are stated in the decision on [milestones and roadmaps](adr/milestones-and-roadmaps.md).

- A **[milestone](kernel/objects/milestone.md#^milestone)** is a checkable state of an endeavor. The milestone states `id`, `acceptance_criteria` and `reached_by`, the agent or the key of a party. In the template of a type, `reached_by` may name a kind of party, such as `co-author` or `journal`, which each deliverable resolves to one of its declared parties. The domain profile declares the kinds in `party_kinds`. The default domain profile ships exactly `supervisor`, `team`, `client`, `editor`, `reviewer` and `user`, and each profile adds the kinds of its domain. Each party names a declared `kind`, and `check` rejects a `kind` that names no declared kind. The command `check` reports a milestone of a deliverable left on a kind, or resolved to a party of another kind. A milestone may also state the dates `deadline`, `scheduled_for` and `intended_by`, as the section on dates below states. The milestone may state a `predictability` that overrides the predictability of the type, and an `estimate`, the prior estimate of the work that reaches it. The field `reached_on` holds the date at which the acceptance criteria hold. A milestone is a point, and the work toward it is held in work packages.
- A deadline across several endeavors sits on an **umbrella milestone**. For example, a thesis is a deliverable of its own, whose milestone `submitted` carries the date and depends on the milestones of its chapters through `depends_on`.
- The **[roadmap](kernel/objects/milestone.md#^roadmap)** of an endeavor is its ordered list of milestones, the field `milestones`. The [type of the endeavor](kernel/objects/milestone.md#^endeavor-type) gives a template of the list in the same field, and the instance holds its own list from its commitment. The type of a one-shot deliverable is the type of its endeavor. The type of a standing output declares the types of the endeavors on its outputs in `endeavors`, and an endeavor record names its type in `type` or states its own milestones. A loop, such as a second round of revision, appends a repeated milestone. The view of the plan that lists the milestones is named "Milestones".
- By **[rolling-wave planning](kernel/objects/milestone.md#^rolling-wave)**, the work packages of a roadmap are created for its next milestone only. The later milestones carry their prior estimates. The test of feasibility of deadlines counts these estimates in the work that must be done before each deadline. The cycles that commit work packages commit them for every endeavor.
- The template of each type places an **[early milestone on the product](kernel/objects/milestone.md#^early-milestone)** near its start. The acceptance criteria of that milestone state a state of the product or a test of its final performance, such as the argument plan of an article. The budget of the preparatory work before it follows its predictability, as any budget does.
- When an endeavor reaches no milestone over `stall_iterations` iterations and waits on no party, the endeavor raises a **[signal for a decision](kernel/objects/milestone.md#^stall-signal)**. The signal is read at the planning of the cycle that commits the work packages. That planning reconsiders the roadmap or takes a checkpoint, focuses on the next milestone, pauses the endeavor, or drops it. An endeavor is dropped only by a decision. When no adjustment can meet the deadlines of an endeavor, the planning of the cycle that commits endeavors, the season by default, decides whether to drop it.
- A paused endeavor keeps its milestones, frees its place under the cap of its bucket, and is offered again at the planning that commits endeavors. Its status is computed from its events, as the section on plannings below states.
- The phase of a deliverable, the stage and the exploration as an object are retired. The uncertainty of the route is read on the predictability of each work package.

## Dates and urgency

These rules are stated in the decision on [dates and urgency](adr/dates-and-urgency.md).

- Three dates may sit on a milestone or on a task, each with one author and one rule that reads it:
  - a **deadline**, `deadline: {due_by, strictness, party}` or `deadline: {due_by, strictness, resource}`, is set by a party or by the exhaustion of a resource, named in the deadline, and is read by the test of feasibility of deadlines and its adjustments. A date that the agent sets for itself is never a deadline;
  - `scheduled_for` is set by a planning, and is read by the urgency of the work and by the report of a missed date;
  - `intended_by` is set by the user, as a margin before a deadline or as a commitment to oneself. The planning reads it when it places the work and sets `scheduled_for`, whereas the adjustments of the test of feasibility never read it.
- A task may carry a deadline when the party receives its completion, such as grades returned to students. A work package states no deadline, and derives the earliest deadline of its tasks. The deadline of an endeavor is the deadline of its last milestone. The tasks of a preparation read the start of their appointment as a derived deadline.
- A task may state `ready_from`, the earliest date of its start, set by a fact of the world. Before that date, the selection skips the task.
- A task becomes **urgent** when its `scheduled_for` is reached, or when its latest start is reached. The latest start is the deadline less the budget of the work before it, as the retroplanning computes it. `check` reports a `scheduled_for` later than the latest start. The budget of a task under a deadline is required.
- The test of feasibility of deadlines belongs to the operation *assess*. Each planning that declares *assess* tests the deadlines within its horizon, with the capacity counted at the grain of the cycle below it.
- The name of a date field joins a participle and a preposition, and each preposition keeps one meaning:
  - `on`, the exact day of a fact, as in `reached_on` and `follow_up_on`;
  - `for`, the period or the day targeted, as in `proposed_for` and `scheduled_for`;
  - `by`, the latest date, as in `intended_by` and `due_by`;
  - `from`, the earliest date, as in `ready_from`.

## Graph of production

- An **activity** is a verb applied to a type of output, the type of a task. The domain profile declares each activity by its complexity and by its signature, the types of output consumed and the type produced: *plotting* turns results and data into figures, and *writing* turns results, figures and references into a manuscript. `horai` ships a default domain profile, which a plan may extend or override, as the decision on the [vocabulary of activities](adr/activity-vocabulary.md) records.
- Each output and each output type has its counterpart among the acts: a task and an activity. The output class has none, since the workstream is derived from the output class and the direction, as the decision on [explicit names](adr/explicit-names.md) tabulates.
- An **output** is an artifact or an attainment that the work produces, and whose standard can be checked. The **output class** of an output is one of five categories, as the decision on [outputs and capital](adr/outputs-and-capital.md) states:
  - a **deliverable** is an output yielded to a party under a role;
  - an **intermediate output** is used only inside another output, and charged to that output, for any use on the edges. Examples are the data of a simulation, a figure, a style written for one article, and the code of the simulation of that article;
  - an **asset** is an output kept by the agent to serve its future work;
  - a **management output** is charged to the overhead, such as a plan of a week;
  - an **external resource** is consumed but not produced by the agent, such as the literature.

  Three tests, applied in order, decide the class:
  1. an output used only inside another output is an intermediate output;
  2. otherwise, its purpose separates the deliverable, the asset and the management output;
  3. an asset also states a standard that work can maintain or raise.

  The use of an output, as an input, a control or a mechanism, belongs to each edge of the graph and does not decide the class. An intermediate output reused across deliverables is charged once, to the work package of the deliverable that first requires it.
- The **nature** of an output, `artifact` or `attainment`, is independent of its purpose and of its completion, and an output type states it in its field `nature`. All four combinations exist: an article is a one-shot artifact, the platform of a team a standing artifact, the mastery of one domain a bounded attainment, which is an endeavor on the competence of the agent, and the network a standing attainment. The nature decides the form of the criteria: the acceptance criteria and the standard of an attainment are indicators at a level, and `check` rejects an attainment whose acceptance criteria are stated conditions only. An artifact may also be checked by a stated condition.
- The **knowledge of a field** is one asset type of the nature attainment, `field-knowledge`, whose standard holds one indicator for the state of the art and one for the needs and open problems. *Watching* maintains it, and *surveying* and *discovering* improve it. The findings of *discovering* feed the ideas file. The published works of others remain external resources.
- The **[target output](kernel/objects/output.md#^target-output)** of a task is the output not embedded in another output, to which its hours are charged: a deliverable, an asset or a management output. The target output is read from the parent of the task, as the decision on [workstreams and direction](adr/workstreams-and-direction.md) states.
- When the target output of a task is a deliverable or an asset, the task has a **direction**. The task **maintains** when it retains an existing output at its standard or restores it there, and **improves** when it creates an output or adds to its standard. The domain profile gives each activity one direction, in its field `direction`, and every task takes the direction of its activity. *Fixing*, *clearing*, *refactoring*, *documenting*, *watching*, *recalling* and *reconnecting* maintain; the other activities improve, among them *discovering*, *training*, *surveying* and *corresponding*.
- Maintaining work is described on three axes, as the decisions on [workstreams and direction](adr/workstreams-and-direction.md) and on [allocation by target output and direction](adr/allocation-by-target-output-and-direction.md) state:
  - the **nature** of an issue separates a **fault** from a **weakness**. A fault makes the output fail its standard now. A weakness leaves the output within its standard, but raises the future cost of the work or the risk of a failure. The standard of an output includes its implied function, that the output performs its uses as delivered. An indicator below its level is a fault, and an `alert` crossed is a weakness. A fault is entered as a *fixing* task, served at once when it blocks work and deferred otherwise. A weakness is an entry of the **register of debt**, a register with entries for every deliverable and every asset. A *fixing* task closed by a workaround writes an entry of the register for the cause that remains;
  - the **arrival** of an issue is stated by the field `trigger` of a maintaining task, with four values:
    - `schedule`, a recurrence;
    - `condition`, an alert crossed;
    - `debt`, an entry of the register of debt;
    - `fault`, a fault found by use or by inspection, or a level breached;
  - the **service** of the work separates two kinds of maintaining work. Planned work is committed by a planning before its iteration. Unplanned work enters laterally, because it cannot wait. The allocation reads only the service, as the section on time below states.

  Preventive and corrective work are labels of the report, derived from the trigger and the nature of the issue.
- The **[workstream](kernel/objects/activity.md#^workstream)** of a task is read from the output class of its target output and from its direction:
  - improving work on a deliverable is **production**;
  - maintaining work on a deliverable or on an asset is **maintenance**;
  - improving work on an asset is **capability building**;
  - work on a management output, in either direction, is **overhead**;
  - a task without a target output has the workstream **none**.

For example, the task "plot the figures of article A" states the activity *plotting*. Its work package names article A, a deliverable, and the task improves it, so its workstream is production, and its hours are charged to the work package of the article.

## Time

These rules are stated in the decision on [buckets and capacity allocation](adr/buckets-and-capacity-allocation.md), whose attachments the decision on [allocation by target output and direction](adr/allocation-by-target-output-and-direction.md) replaces.

- A **bucket** is a named amount of time. On the outer side, it attaches to the deliverables of one role, or to a set of types of asset. On the inner side, it attaches to a direction, `maintains` or `improves`, and may name one bucket of the outer side in `within`. A bucket may also attach to the overhead, or, for the reserve that serves requests and the reserve for repairs, to no category, written `attaches_to: none`. The workstreams are the cells of the grid that crosses the target output with the direction: they are reported and not allocated.
- A bucket states its mode, its bound and its field `per`. The mode is a **share** of the plannable time, the time left once appointments and reserves are removed, or a **reserve**, stated in hours and set aside before the shares are divided. The field `per` names a declared cycle, such as the day, the week or the round, whose iteration bounds the amount.
- Reserves are a general mechanism: any bucket may state its amount as a reserve. Two reserves differ from the others.
  - The reserve of the overhead serves the day plannings and the week planning, which belong to no role, `PT1H25M` per week by default. A cycle longer than the week reserves the duration of its planning in the week that holds the planning, and that reserve also belongs to the overhead.
  - The reserve that serves requests holds time for work whose category is unknown when the time is set aside. Each hour spent from it is charged to the task that answers the request; whether those hours also count against the shares remains open, as the decision on buckets states.
- The bound `at_least` makes a floor, which a deadline may take only at its last adjustment. The bound `exact` fixes an amount, and `at_most` makes a ceiling; a deadline may take their time at its second adjustment, but never the time of the reserve for requests or of the overhead.
- The buckets of the outer side receive the shares, and the buckets of the inner side receive only floors and ceilings. An example is a floor of 20 % on maintaining work `within` the bucket of the deliverables of the researcher. The buckets of the outer side are disjoint, and so are the buckets of the inner side without `within`. A bucket with `within` may overlap another bucket on the same direction. The work without a target output is served only by a reserve. The round planning fits the work of each bucket of the outer side against its amount, as the decision on the [fit of work to capacity](adr/fit-of-work-to-capacity.md) states.
- A bucket of the outer side may state a [cap](kernel/objects/bucket.md#^cap), `active_max`: the number of its endeavors active at once. The cap is optional and has no default, and counts the endeavors only: the standing outputs take no place. A deliverable states in `derived_from` the deliverable presented or revised, and chains are admitted. A derived deliverable shares the place of its source while its source is active, and takes its own place otherwise. When the candidates of a bucket outnumber its free places, the earliest deadline comes first, then the choice of the agent. That choice is recorded under `selections` in the entry of the planning in the log of plannings.
- Planned maintaining work is bounded by a **[band](adr/allocation-by-target-output-and-direction.md)**, a floor and a ceiling on the direction `maintains`, optionally `within` a bucket of the outer side. The band counts the deferred fixes among the planned work. A floor needs a source of planned work: the recurring tasks, the register of debt, the tasks created when an alert is crossed, or the deferred fixes. The check of the settings warns on a floor fed by none of them. A floor on maintaining work has no default amount. The urgent repairs, the unplanned maintaining work, draw on the **reserve for repairs**. That reserve stands beside the reserve that serves requests, and is sized from the logged load of the repairs. The planning of the cycle that allocates on the outer side runs the [check of the floors](kernel/processes/capacity-allocation.md#^floor-check), and the planning of the cycle that allocates on the inner side still enforces the floors.
- The **allocation** policy states how much time each bucket receives, checked on the hours logged over each iteration of its cycle, wherever they were spent. The **distribution** policy states where, and in what grain, that time is placed in [blocks](kernel/objects/cycle.md#^block). A floor of 20 % on maintaining work may thus be served in one long block or in many short ones. A block of the typical week may be fixed, so that it keeps its hour. The reserve for requests is spent in [request windows](kernel/objects/cycle.md#^window), blocks of the typical week labelled with the reserve `requests` and placed between other blocks. A block may also be labelled with the reserve `repairs`. A [block of a reserve](kernel/processes/capacity-allocation.md#^reserve-blocks) serves the bucket of the outer side with the lowest cover when no work of its reserve waits. In a block that serves several buckets, the next task comes from the bucket with the lowest cover: its hours logged plus the hours of its own blocks still ahead, divided by its amount.
- An **appointment** is time fixed by a party, such as a meeting or a lecture, and is removed from the plannable time. An appointment may state the type of deliverable expected for it and the duration of its preparation. That duration defaults to `preparation_default` of the agent settings, which the kernel leaves without a value. A preparation is charged to its parent, and its budget is reserved in the weeks in which its tasks are committed, before the shares are divided.
- A [cool-down](kernel/objects/cycle.md#^cool-down) may end each iteration of a cycle. The cool-down serves the debt, and absorbs overrun: every work package under a budget may draw on it, and a work package that states a question never does.

## Members

The AI agent runs to which the user delegates work are members of the team of the plan, declared in `plan/team.yml`, as the decision on [members and delegation](adr/members-and-delegation.md) states. Each task names its `author` and, optionally, its `assignee`. The tasks of members enter the order of the work and never the allocation of time; the sessions of the user on a delegated task count as *delegating* before its delivery and as *evaluating* after it. The user sees the events of members through a digest read at the day planning, and every planning may read those events. The user acknowledges each task authored by another than the user, such as a member, before a planning decides it, as the decision on [decisions and events](adr/decisions-and-events.md) states. Its field [`acknowledgement`](kernel/objects/member.md#^acknowledgement) stays empty until the user processes the task, then takes one of two values. The value `understood` lets a planning decide the task. The value `needs_clarification` sends the task back to its author, who reformulates it, specifies it or explains it. The day planning also commits the urgent tasks recorded since the weekly commitment.

## Plannings and waits

A plan is redone at the [cycles](kernel/objects/cycle.md#^cycle) declared by the user, as the decision on [cycles, horizons and operations](adr/cycles-horizons-and-operations.md) states. One occurrence of a cycle is an [iteration](kernel/objects/cycle.md#^iteration). The default cycles are the day, the week, the round of four to six weeks and the season of two rounds. A planning examines a span ahead, its [horizon](kernel/objects/cycle.md#^horizon). The horizon may exceed the [period](kernel/objects/cycle.md#^period) of the cycle.

Every planning follows the [common policy](kernel/processes/plannings.md#^common-policy), as the decision on [plannings across cycles](adr/plannings-across-cycles.md) states.

- The planning reviews the ending iteration.
- The planning takes in the proposals first, then the records drawn from the plan of the cycle above. Any author, the user or a member, may state a [proposal](kernel/processes/plannings.md#^proposal) of a task for a date or a cycle in `proposed_for`. A date already past reads as the next day planning, and `check` reports it.
- Each candidate examined by the planning is an endeavor, a work package or a task, whoever its author. The planning takes one of the [four decisions](kernel/processes/plannings.md#^four-decisions) on it, commit, defer, delegate or drop, as the decision on [decisions and events](adr/decisions-and-events.md) states.
- The planning writes one entry in the [log of plannings](kernel/processes/plannings.md#^planning-log). The entry lists its decisions under `committed`, `deferred`, `delegated` and `dropped`, the endeavors continued at a gate under `continued`, and the choices of the agent among tied candidates under `selections`, each record `{bucket, selected, over, reason}`.
- Every endeavor, standing output, work package and task keeps a list `events`. Each event states `event`, the past participle of its verb, and optionally six fields:
  - `on`, its day, or `at`, its moment with its offset;
  - `by`, its actor;
  - `in`, the entry of the log of plannings that took the decision;
  - `reason`, its justification;
  - `link`, a record that the event concerns.

  The events are `created`, `acknowledged`, `committed`, `started`, `deferred`, `delegated`, `paused`, `resumed`, `reduced`, `dropped`, `completed`, `released` and `retired`. The status of a record is computed from its last event, and no record stores a status. The event `dropped` ends an effort, started or not, and the event `retired` ends a standing output whose service ends. A standing output admits only the events `created`, `paused`, `resumed`, `released` and `retired`. While a standing output is paused, its maintenance is suspended until the event `resumed`, as the [events of a standing output](kernel/objects/milestone.md#^standing-output-events) state.

Each cycle declares the [operations](kernel/processes/plannings.md#^operations) of its planning, such as allocating, assessing, distributing or choosing the focus of a day, and the [placement](kernel/objects/cycle.md#^placement) and the duration of its planning. A rule designates a cycle by its declaration, such as the cycle that allocates on the outer side, the round by default. The calendar records each iteration of a declared cycle, and the parameters and rules of recurrence count those iterations. The operation *admit* is retired. Its rules apply at the step of commitment of the planning whose cycle commits endeavors, the season by default: the cap of a bucket, the order of the candidates and the criteria. An [unscheduled planning](kernel/processes/plannings.md#^unscheduled-planning), triggered by an event, adjusts the plan of a cycle that declares the operation *adjust*. Every default cycle declares *adjust*.

A response awaited from a party or a member, or an event that the agent did not request, is a wait: a keyed record of the store of actions, on which the tasks that need the response depend, as the decision on [wait records](adr/wait-records.md) states.

## Capture

Capture holds the work not yet placed in the hierarchy, in three files: the inbox, the ideas file and the archive. Its rules are stated in the decision on the [ratified ontology](adr/ratified-ontology.md).

- The week planning empties the inbox. Each entry becomes a task, becomes an entry of the ideas file, or is discarded.
- The ideas file holds the deliverables and work packages not yet committed, the readings not yet committed, and the findings of *discovering*.
- A one-off loose task left uncommitted for `orphan_iterations` iterations of the cycle that commits the work packages, the round by default, goes to the archive, unless it waits on a party or another open task depends on it.

The questions still open on this design are listed in the consequences of the following decisions:

- [roles, outputs and activities](adr/roles-outputs-and-activities.md);
- [aims and targets](adr/aims-and-targets.md);
- [buckets and capacity allocation](adr/buckets-and-capacity-allocation.md);
- [settings, profiles and records](adr/settings-and-profiles.md);
- [cycles, horizons and operations](adr/cycles-horizons-and-operations.md);
- the [fit of work to capacity](adr/fit-of-work-to-capacity.md);
- [members and delegation](adr/members-and-delegation.md).
