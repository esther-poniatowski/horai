---
tags:
  - profile
index: "[Profiles](docs/profiles/_index.md)"
aliases:
  - Research profile
  - Doctoral research
---
# Research

> [!QUESTION] Goal: which values configure the kernel for a doctoral researcher who conducts several projects toward publications, builds the tools that they need, and delegates part of the work to the members of its team?

## Roles and aims

The roles and their aims belong to the agent settings, and the types of deliverable to the method profile, as the decision on [settings, profiles and records](../adr/settings-and-profiles.md) separates them. A [role](../kernel/objects/role-and-aim.md) is evaluated by a party through its deliverables, and each aim binds one type of deliverable to its role.

- **Researcher.** The supervisor evaluates this role. The role holds one aim for each type of deliverable below: abstracts, articles, posters, talks, chapters of the thesis and software. The profile proposes no target. A target such as two articles per year is an example value.
- **Teacher.** This role exists when teaching is assigned. Its aims are example values: courses, teaching materials and assessments of students. Its lectures are appointments, and the tasks that prepare them state their own activities.

## Buckets

The shares assume a plannable capacity of about 30 hours a week, the time left once the appointments and the reserves are removed. The shares and the reserves are defaults without a source. ^shares

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) states. A bucket of the outer side holds the tasks whose final output has one of its types. A bucket of the inner side holds the tasks that its filter admits, for any final output.

| Bucket | Attachment | Allocation | Distribution |
| --- | --- | --- | --- |
| `research` | outer: the types of deliverable of the role of researcher | a share, `exact`, 45% | the longest blocks, at the hours of high energy |
| `tools` | outer: the types of capability other than the competence of the agent, such as tools, frameworks and, as an example value, the vault | a share, `at_most`, 15% | dedicated blocks |
| `competence` | outer: the competence of the agent, a capability | a share, `at_least`, 20% | a daily block at a fixed hour, plus one longer fixed block |
| `teaching` | outer: the types of deliverable of the role of teacher, when teaching is assigned | no amount proposed | — |
| `reading` | inner: the tasks of the activities *surveying* and *watching* | a share, `at_least`, 10% | two fixed blocks a week |
| `maintenance` | inner: the tasks of the task class maintenance | no amount proposed; the band from 10% to 20% of the decision on buckets is an example value | the blocks outside the hours of high energy |
| `requests` | the reserve that serves requests, without category | a reserve, `exact`, `PT1H30M` per week, a prior that the logged load replaces | one request window a day |
| `overhead` | the overhead | a reserve, `at_most`, `PT1H45M` per week | the blocks of the weekly review and of the daily plannings |

The reserves of `requests` and of `overhead` are removed before the shares divide the plannable time. The tasks without a final output are served by a further reserve, calibrated from the logged load, and the profile proposes no prior for it. The values are [policies](../kernel/foundations/parameters.md#^parameter-kinds): the logs report deviations from them, and only the strategic review changes them.

- **Base of the floor on reading.** The floor of `reading` counts every task of surveying and of watching, the reading of a deliverable included. The former stream `bibliography` held only the reading tied to no work package. The value of 10% is kept as a proposal on the new base.
- **Coverage of the outer side.** The shares of the outer side must cover all of its categories. The profile proposes no amount for `teaching` and no bucket for the process assets, such as templates, and it does not state how the plannable time left above the three proposed shares is divided. These amounts await the author.
- **Open question on floors.** The decision on buckets leaves open the categories that receive a floor, and the check that replaces the former minimums on knowledge and competence.
- **Appointments.** The supervision meetings and the lab meetings are appointments, removed from the plannable time. An appointment may state the type of deliverable expected for it and the duration of its preparation. The weekly review fills that duration by default, and the agent may adjust it. The profile proposes `PT3H` as the default duration of preparation of a meeting. The bucket that receives the hours of an appointment remains open in the decision on buckets.
- **Software and tools.** A framework intended for publication is a deliverable of the type `software`, under `research`. A tool built for the use of the agent is a capability, under `tools`, once the agent names it as the parent of its work package, as the [test of membership](../adr/roles-outputs-and-activities.md) states.

## Activities

The research profile uses the activities of the default method profile. The decision on the [vocabulary of activities](../adr/activity-vocabulary.md) records them. An [activity](../kernel/objects/activity.md) is declared by its signature, the types of output consumed and the type produced. The default direction applies to a task whose final output is an asset, and a task may override it, as the decision on [task classes and direction](../adr/task-classes-and-direction.md) states.

> [!WARNING] Proposed signatures
> The decision on the vocabulary leaves seven signatures to be stated: those of *fixing*, *refactoring*, *clearing*, *documenting*, *surveying*, *watching* and *training*. The signatures given below for these seven activities are proposals awaiting the author.

| Activity | Signature: consumed → produced | Default direction | Status of the signature |
| --- | --- | --- | --- |
| *deriving* | prior results, literature → results | improves | ratified |
| *plotting* | results, data → figures | improves | ratified |
| *developing* | specification → code | improves | ratified |
| *simulating* | code, parameters → data | improves | ratified |
| *writing* | results, figures, references → manuscript | improves | ratified |
| *corresponding* | the thread so far, possibly empty, and the matter of the exchange → message sent | improves | ratified |
| *decomposing* | final output, its acceptance criteria, the stages of its type → work packages | improves | ratified |
| *evaluating* | output, its acceptance criteria → verdict | improves | ratified |
| *grading*, the name of *evaluating* applied to copies | copies, template, grading scale → grade sheets | improves | ratified |
| *deciding* | the options and the criteria of a choice → decision record | improves | ratified |
| *delegating* | task, its context → brief for a member | improves | ratified |
| *fixing* | component, recorded defect, such as a failing test or a defect report → repaired component | restores | proposal |
| *refactoring* | component, the control that fixes its behavior, such as its test suite → restructured component, with its behavior kept | restores up to the declared standard of the component, and improves beyond it | proposal |
| *clearing* | storage, retention rules → cleared storage | restores | proposal |
| *documenting* | component, its specification → documentation | restores when it brings an existing component to its standard; the documentation of a new component belongs to the task that develops it | proposal |
| *surveying* | literature, question → notes, references | improves | proposal |
| *watching* | new items of a source, such as alerts and new publications → reading list | improves | proposal |
| *training* | material, exercises → competence | improves | proposal |

The overhead holds four further activities, whose signatures are ratified:

- *planning*: settings, records, logs and calendar → plan of a period, a day, a week or a cycle;
- *reviewing*: plan of a period and logs → review of that period;
- *triaging*: entries of the inbox → tasks, entries of the ideas file, or discarded entries;
- *configuring*: situation of the agent → settings.

The records state no complexity for the activities of this section. *Teaching*, *networking* and *administering* are not activities: a lecture is an appointment, and the network of contacts and the deliverables of the role of administrator may each receive a bucket.

## Types of deliverable

| Type | Description | Predictability | Starting phase | Stages, by the phase from which they exist |
| --- | --- | --- | --- | --- |
| `abstract` | summarizes results for the selection committee of a conference | `routine` | delivery | delivery: argument plan · draft · submission |
| `article` | reports established results to the field | `exploratory` | exploration | validation: argument plan; delivery: draft · internal review · submission · revision |
| `poster` | presents established results at a conference | `routine`, with a prior margin of 1.5 | delivery | delivery: argument plan · layout · print |
| `talk` | presents results to an audience | `routine` | delivery | delivery: argument plan · slides · rehearsal |
| `chapter` | states published results as a chapter of the thesis | `routine` | delivery | delivery: draft · review by the supervisor · revision |
| `software` | publishes a framework that the projects built | `exploratory` | exploration | validation: prototype; delivery: documentation · release |

Each stage becomes a [work package](../kernel/objects/work-package.md) when its deliverable enters the phase of the stage. The argument plan establishes the messages and the arguments, and has them agreed, before any writing, which then projects them.

## Cadences

| Planning horizon | Research |
| --- | --- |
| Strategic horizon | quarter |
| Cycle | `cycle_length`, synchronized with the meetings with the supervisor |

## Enabled mechanisms

| Mechanism | Setting |
| --- | --- |
| Tooling control | on |
| Graph of work packages | on, for the deliverables in the phase delivery |
| Calibration | on once `calibration_min_samples` entries exist in a class of calibration, a type of deliverable with a class of predictability |
| Reactive work | on, light: kinds correspondence and requests of the lab, response modes `windowed` and `scheduled`, no `immediate` mode |
| External parties | on: the supervisor is the party to whom the agent is accountable (`reviews`, `imposes`); co-authors (`supplies`, `reviews`); reviewers and editors (`reviews`); the selection committees of conferences (`reviews`) |
| Delegation | on: AI agent runs as [members](../kernel/objects/member.md), and delegated persons as parties (`delegates`), whose output is reviewed and the review logged |
| Imposed deadlines | on: submissions to conferences and journals (`hard`), revisions, the thesis |
| Worth | ordinal |

The profile proposes three latencies: a few weeks for the supervisor on a chapter, about three months for the reviewers on an article, and about two months for a selection committee on an abstract. The latency of a party is logged per party, and below `latency_min_samples` the wait states its expected date, as the decision on [parties and derived deliverables](../adr/parties-and-derived-deliverables.md) states. The proposed latencies serve as values for those dates. The deadline of the thesis lay on a purpose, whose record is retired, and the records do not yet state the object that carries it.

## Modules

- [Bibliography](../modules/bibliography/_index.md), for the bucket `reading`.
- [Mathematical mastery](../modules/mathematical-mastery/_index.md), for the bucket `competence`.
- Four further modules are proposed for this profile, as the [index of modules](../modules/_index.md) lists.

## Notes specific to the domain

- **Delegation to agents.** AI agent runs are [members](../adr/members-and-delegation.md) of the team of the plan: each delegated task has a brief with a test of acceptance, and the time spent verifying the output is [logged apart](../kernel/processes/feedback.md#^verification-time).
- **Margins before calibration.** The prior margin of exploratory work is raised to 4, after the range of 4 to 10 that the [time-management course](../references/time-management-course.md) gives for research.
- **Review loops.** A submission and its revision are two work packages separated by the latency of the reviewers, as [external coordination](../kernel/processes/external-coordination.md) states. The latency is used for another article.
- **Choice of problems.** The kernel does not address the choice of a problem. The quarterly review of the ideas file is its place, with the sources that the [phases of research](../references/research-phases.md) cite.
