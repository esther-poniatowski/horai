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
> The decision records linked below state this design, and the kernel notes, the procedures, the profiles and the specifications are restated on it. The specifications describe the target of the implementation: the schemas, the rules, the guide to the commands and the pilot still follow the former design, built on streams, yields and triggers.

## Roles and aims

- A **role** is a mission assigned to the agent and evaluated by a party through the deliverables required of it, such as the roles of researcher, teacher or administrator. An agent holds one role or several, as the decision on [roles, outputs and activities](adr/roles-outputs-and-activities.md) states.
- An **aim** is a deliverable type bound to a role, with its characteristic properties, its typical acceptance criteria and, optionally, quantitative targets, as the decision on [aims and targets](adr/aims-and-targets.md) states. Peer-reviewed articles are an aim of the role of researcher.

## Hierarchy of charging

Each unit of work names at most one parent, so the hours of a task count once at each level above it.

| Level | Object | Parent | Declared in |
| --- | --- | --- | --- |
| Role | a mission evaluated by a party | — | agent settings |
| Aim | a deliverable type bound to a role | role | agent settings |
| Deliverable | one instance of an aim, yielded to a party, judged by the typical acceptance criteria of its aim | aim, named by its role and its deliverable type | plan record |
| [Work package](adr/answers-decisions-and-outputs.md) | a milestone toward its parent, when it names one: a group of tasks with one budget and one stated output, finished within one round; an exploration states a question in place of the output | the deliverable, the asset or the overhead that it names, or none | store of actions |
| Asset | a capability or a process asset, such as a library or a grading template, charged to itself and never to a role | — | plan record |
| [Task](adr/stores-of-actions-and-task-life.md) | one action, stating its activity and possibly its output | a work package, the overhead for a loose task of an activity of the overhead, or none for any other loose task | store of actions |

- The **agent settings** describe the situation of one agent, and the **domain profile** declares the vocabulary of a domain, as the decision on [settings, profiles and records](adr/settings-and-profiles.md) separates them.
- A **store of actions** is the single file of a folder holding its work packages and its loose tasks. The work packages are planned over each [round](kernel/objects/cycle.md#^round) by default.
- The **overhead** is a root beside the roles, for the tasks whose final output is a management output, such as a plan or a review of a period. Among them are the planning rituals that plan every role at once: the day planning, the week planning, the round planning and the season planning.

## Graph of production

- An **activity** is a verb applied to a type of output, the type of a task. The domain profile declares each activity by its complexity and by its signature, the types of output consumed and the type produced: *plotting* turns results and data into figures, and *writing* turns results, figures and references into a manuscript. `horai` ships a default domain profile, which a plan may extend or override, as the decision on the [vocabulary of activities](adr/activity-vocabulary.md) records.
- Each output, each output type and each output class has its counterpart among the acts: a task, an activity and a task class, as the decision on [explicit names](adr/explicit-names.md) tabulates.
- The **output class** of an output is one of six categories. Four of them are **final outputs**, outputs not embedded in another one: the deliverable, the process asset, the capability and the management output. The categories are:
  - a **deliverable** is a final output yielded to an external party;
  - an **intermediate output** is produced for one deliverable and charged to it, for any use on the edges. Examples are the data of a simulation, a figure, a style written for one article, and the code of the simulation of that article;
  - a **process asset** and a **capability** are final outputs that the agent declares independent of any deliverable, by naming them as the parent of their work package. A process asset typically governs an activity, as a template does, and a capability performs one, as a tool or a competence does;
  - a **management output** is charged to the overhead, such as a plan of a week;
  - an **external resource** is consumed but not produced by the agent, such as the literature.

  The use of an output, as an input, a control or a mechanism, belongs to each edge of the graph and does not decide the class. An intermediate output reused across deliverables is charged once, to the work package of the deliverable that first requires it.
- The **task class** of a task is read from the output class of its final output, as the decision on [task classes and direction](adr/task-classes-and-direction.md) states:
  - a deliverable makes the task **production**;
  - an asset makes it **maintenance** when the task restores, and **capability building** when it improves;
  - a management output makes it **overhead**;
  - a task without a final output has the task class **none**.

For example, the task "plot the figures of article A" states the activity *plotting*. Its work package names article A, a deliverable, so its task class is production, and its hours are charged to the work package of the article.

## Time

These rules are stated in the decision on [buckets and capacity allocation](adr/buckets-and-capacity-allocation.md).

- A **bucket** is a named amount of time. On the outer side, it attaches to a set of types of final output, such as articles or tools. On the inner side, it attaches to a set of tasks filtered by their task class, their activity and the type of output that they produce, such as maintenance. A bucket may also attach to the overhead, or, for the reserve that serves requests, to no category.
- A bucket states its mode, its bound and its field `per`. The mode is a **share** of the plannable time, the time left once appointments and reserves are removed, or a **reserve**, stated in hours and set aside before the shares are divided. The field `per` names a declared cycle, such as the day, the week or the round, whose iteration bounds the amount.
- Reserves are a general mechanism: any bucket may state its amount as a reserve. Two reserves differ from the others.
  - The reserve of the overhead serves the day plannings and the week planning, which belong to no role, `PT1H25M` per week by default. A cycle longer than the week reserves the duration of its planning in the week that holds the planning, and that reserve also belongs to the overhead.
  - The reserve that serves requests holds time for work whose category is unknown when the time is set aside. Each hour spent from it is charged to the task that answers the request; whether those hours also count against the shares remains open, as the decision on buckets states.
- The bound `at_least` makes a floor, which a deadline may take only at its last adjustment. The bound `exact` fixes an amount, and `at_most` makes a ceiling; a deadline may take their time at its second adjustment, but never the time of the reserve for requests or of the overhead.
- The buckets of the outer side receive the shares, and the buckets of the inner side receive only floors and ceilings, such as maintenance between 10 % and 20 %. The buckets of one side are disjoint, and the work without a final output is served only by a reserve. The round planning fits the work of each bucket of the outer side against its amount, as the decision on the [fit of work to capacity](adr/fit-of-work-to-capacity.md) states.
- The **allocation** policy states how much time each bucket receives, checked on the hours logged over each iteration of its cycle, wherever they were spent. The **distribution** policy states where, and in what grain, that time is placed in [blocks](kernel/objects/cycle.md#^block), so that maintenance of 20 % may be done in one long block or in many short ones. A block of the typical week may be fixed, so that it keeps its hour. The reserve for requests is spent in [request windows](kernel/objects/cycle.md#^window) between blocks. In a block that serves several buckets, the next task comes from the bucket with the lowest cover: its hours logged plus the hours of its own blocks still ahead, divided by its amount.
- An **appointment** is time fixed by a party, such as a meeting or a lecture, and is removed from the plannable time. It may state the type of deliverable expected for it and the duration of its preparation. A preparation is charged to its parent, and its budget is reserved in the weeks in which its tasks are committed, before the shares are divided.
- A [cool-down](kernel/objects/cycle.md#^cool-down) may end each iteration of a cycle. It serves the debt, and absorbs overrun: every work package under a budget may draw on it, and an exploration never does.

## Members

The AI agent runs to which the user delegates work are members of the team of the plan, declared in `plan/team.yml`, as the decision on [members and delegation](adr/members-and-delegation.md) states. Each task names its `author` and, optionally, its `assignee`. The tasks of members enter the order of the work and never the allocation of time; the sessions of the user on a delegated task count as *delegating* before its delivery and as *evaluating* after it. The user sees the events of members through a digest read at the day planning, and every planning may read those events. A planning decides each task of a member: it [acknowledges](kernel/objects/member.md#^acknowledgement) the task, accepting that the task must be carried out whoever its assignee, or it refuses the task. The time of an acknowledgement is recorded in the field `acknowledged` of the task. The day planning also admits the urgent tasks recorded since the weekly commitment.

## Plannings and waits

A plan is redone at the [cycles](kernel/objects/cycle.md#^cycle) declared by the user, as the decision on [cycles, horizons and operations](adr/cycles-horizons-and-operations.md) states. One occurrence of a cycle is an [iteration](kernel/objects/cycle.md#^iteration). The default cycles are the day, the week, the round of four to six weeks and the season of two rounds. A planning examines a span ahead, its [horizon](kernel/objects/cycle.md#^horizon). The horizon may exceed the [period](kernel/objects/cycle.md#^period) of the cycle.

Every planning follows the [common policy](kernel/processes/plannings.md#^common-policy), as the decision on [plannings across cycles](adr/plannings-across-cycles.md) states.

- The planning reviews the ending iteration.
- The planning takes in the proposals first, then the records drawn from the plan of the cycle above. Any author, the user or a member, may state a [proposal](kernel/processes/plannings.md#^proposal) of a task for a date or a cycle in `proposed_for`.
- The planning commits or refuses each candidate, and writes one entry in the [log of plannings](kernel/processes/plannings.md#^planning-log). Each committed record lists its entries in [`committed_in`](kernel/processes/plannings.md#^committed-in).

Each cycle declares the [operations](kernel/processes/plannings.md#^operations) of its planning, such as admitting deliverables, allocating, distributing or choosing the focus of a day, and the [placement](kernel/objects/cycle.md#^placement) and the duration of its planning. A rule designates a cycle by its declaration, such as the cycle that allocates on the outer side, the round by default. The calendar records each iteration of a declared cycle, and the parameters and rules of recurrence count those iterations. An [unscheduled planning](kernel/processes/plannings.md#^unscheduled-planning), triggered by an event, adjusts the plan of a cycle that declares the operation *adjust*. Every default cycle declares *adjust*.

A response awaited from a party or a member, or an event that the agent did not request, is a wait: a keyed record of the store of actions, on which the tasks that need the response depend, as the decision on [wait records](adr/wait-records.md) states.

## Capture

Capture holds the work not yet placed in the hierarchy, in three files: the inbox, the ideas file and the archive. Its rules are stated in the decision on the [ratified ontology](adr/ratified-ontology.md).

- The week planning empties the inbox. Each entry becomes a task, becomes an entry of the ideas file, or is discarded.
- The ideas file holds the deliverables and work packages not yet admitted, and the readings not yet committed.
- A one-off loose task left uncommitted for `orphan_iterations` iterations of the cycle that commits the work packages, the round by default, goes to the archive, unless it waits on a party or another open task depends on it.

The questions still open on this design are listed in the consequences of the decisions on [roles, outputs and activities](adr/roles-outputs-and-activities.md), on [aims and targets](adr/aims-and-targets.md), on [buckets and capacity allocation](adr/buckets-and-capacity-allocation.md) and on [settings, profiles and records](adr/settings-and-profiles.md).
