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

The roles and their aims belong to the agent settings, and the types of deliverable to the domain profile, as the decision on [settings, profiles and records](../adr/settings-and-profiles.md) separates them. A [role](../kernel/objects/role-and-aim.md) is evaluated by a party through its deliverables. An aim states an intention with its criteria, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states. An aim bears on a type, never on one deliverable or one asset. The agent settings declare the roles apart, in `roles: {<id>: {description}}`, and every aim in one list, `aims: {<id>: {type, roles, thresholds, commitment_criteria, acceptance_criteria, indicators}}`. An aim on a type of deliverable lists exactly one role in `roles`. The hours of its deliverables are charged through that role. An aim on a type of asset lists the roles that its assets serve. The review reads those roles, whereas the hours of the assets stay with the capital. Each deliverable and each asset names its aim in `aim`, and its type follows from that aim.

- **Researcher.** The supervisor evaluates this role. The profile proposes one aim for each type of deliverable below, each listing the role `researcher`: abstracts, articles, posters, talks, chapters of the thesis and software. The profile proposes no [threshold](../kernel/objects/role-and-aim.md#^threshold). A threshold `{count: 2, per: P1Y, milestone: accepted}` on the articles, two articles accepted a year, is an example value. One aim may state several thresholds, each counting the deliverables that reach its milestone within the period. An existing result is an example of a criterion in the `commitment_criteria` of the aim on articles, read on a candidate article when a planning commits it.
- **Teacher.** This role exists when teaching is assigned. Its aims are example values, each listing the role `teacher`: courses, teaching materials and assessments of students. Its lectures are appointments, and the tasks that prepare them state their own activities.
- **Tools.** The profile proposes an aim on the type of asset that holds the tools of the agent. That aim lists the two roles `researcher` and `teacher`, the second when teaching is assigned, since one analysis tool may serve an article and a course.
- **Capital.** An aim on the type of asset that holds the competence of the agent is an example value. Its threshold, learning one domain of mathematics a year, counts the investments on that competence. Alternatively, a threshold of an aim of the capital may bound an indicator of each asset of its type, in the form `{indicator, bound, level, per}`. Every asset states its [standard](../kernel/objects/role-and-aim.md#^standard): the indicators declared in `indicators` that state a bound and a level. An indicator of the standard may state an optional `alert`: when a recorded value crosses it, preventive work becomes due before the standard is breached. As an example value, the profile proposes an `alert` on the exchanges with the active contacts of the network. A task of *reconnecting*, of `trigger: condition`, then keeps a contact active before the standard of the network fails. The agent records the observed values of an indicator in the log of indicators, `log/indicators/<year>.yml`.

## Buckets

The shares assume a plannable capacity of about 30 hours a week, the time left once the appointments and the reserves are removed. The shares and the reserves are defaults without a source. ^shares

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [allocation by target output and direction](../adr/allocation-by-target-output-and-direction.md) states. A bucket of the outer side holds the tasks whose [target output](../kernel/objects/output.md#^target-output) is a deliverable of its role or an asset of one of its types. A bucket of the inner side holds the tasks of one [direction](../kernel/objects/activity.md#^direction). When it names a bucket of the outer side in `within`, it bounds the share of that direction among the hours of that bucket. Such a bucket may overlap another bucket on the same direction, as the note on [buckets](../kernel/objects/bucket.md#^sides) states.

| Bucket | Attachment | Allocation | Distribution |
| --- | --- | --- | --- |
| `research` | outer: the deliverables of the role of researcher | a share, `exact`, 45%; proposed cap `active_max: 3` | the longest blocks, at the hours of high energy |
| `tools` | outer: the types of asset of the nature artifact that hold the tools of the agent, such as its frameworks and, as an example value, the vault, and the proposed asset `tool-suite` | a share, `at_most`, 15%; proposed cap `active_max: 1` | dedicated blocks |
| `competence` | outer: the competence of the agent, an asset of the nature attainment | a share, `at_least`, 20% | a daily block at a fixed hour, plus one longer fixed block |
| `field` | outer, proposed: the knowledge of the field, two assets of the nature attainment, the knowledge of the state of the art and the knowledge of needs and open problems | a share, `at_least`; no amount proposed | one session of *watching* a week, as the [bibliography module](../modules/bibliography/reading-pipeline.md) proposes |
| `teaching` | outer: the deliverables of the role of teacher, when teaching is assigned | no amount proposed | — |
| `watch` | inner, proposed: the direction `maintains`, `within` the bucket `field` | a share, `at_least`, a floor; no amount proposed | the session of *watching* |
| `maintenance` | inner, proposed: the direction `maintains`, over the whole plan | a share, `at_least`, a floor; no amount proposed | the blocks outside the hours of high energy |
| `tools-maintenance` | inner, proposed: the direction `maintains`, `within` the bucket `tools` | a share, `at_most`, a ceiling; no amount proposed | — |
| `requests` | the reserve that serves requests, without category | a reserve, `exact`, `PT1H30M` per week, a prior that the logged load replaces | one request window a day |
| `repairs` | the reserve for repairs, drawn on by the urgent repairs | a reserve; no prior proposed, since the logged load of the repairs sizes it | — |
| `overhead` | the overhead | a reserve, `at_most`, `PT1H25M` per week | the blocks of the week planning and of the day plannings |

The reserves of `requests`, of `repairs` and of `overhead` are removed before the shares divide the plannable time. The reserve of a preparation is removed in the same way, in the weeks in which its tasks are committed. The tasks without a target output are served by a further reserve, calibrated from the logged load, and the profile proposes no prior for it. The values are [policies](../kernel/foundations/parameters.md#^parameter-kinds): the logs report deviations from them, and only the season planning changes them.

- **Band on maintaining work.** Maintaining work is planned when a planning commits it before its iteration, and unplanned when it enters laterally because it cannot wait, as the decision on [allocation by target output and direction](../adr/allocation-by-target-output-and-direction.md) states. A band, made of a floor and a ceiling on the direction `maintains`, bounds the planned maintaining work, deferred fixes included. The profile proposes the two sides of the band on two scopes:
  - the floor `maintenance` names no bucket in `within`, so it bounds the planned maintaining tasks of every bucket, the [workstream](../kernel/objects/activity.md#^workstream) maintenance. Its sources in this profile include the recurring tasks of `trigger: schedule`, such as the periodic clearing of the storage of the vault, and the tasks of *reconnecting* of `trigger: condition`. They also include the entries of the [register of debt](../kernel/processes/tooling.md#^debt), such as a fragile module of a tool, whose tasks state `trigger: debt`;
  - the ceiling `tools-maintenance` bounds the planned maintaining work on the tools, since work on the tools displaces the deliverables in the characteristic failure of this profile.

  A fault of a tool is fixed at once when it blocks work, as an urgent repair drawn from the reserve `repairs`. Another fault of a tool is deferred, and its fix counts under the ceiling `tools-maintenance`. The profile proposes no ceiling on the maintaining work of `research`, so an erratum to a published article is bounded by no ceiling. The floor on maintaining work has no default amount, as the decision on allocation states, and the profile proposes no amount yet. The round planning runs the [check of the floors](../kernel/processes/capacity-allocation.md#^floor-check) on these floors.
- **Knowledge of the field.** The reading that a work package needs is charged to the target output of that work package. The reading with a deferred payoff serves the two assets of the knowledge of the field, as the decision on [outputs, capital and investments](../adr/outputs-capital-and-investments.md) states. *Watching* maintains the knowledge of the state of the art, and the floor `watch` protects it. The tasks of *watching* recur, with `trigger: schedule`. *Surveying* a new area improves that knowledge, and *discovering* improves the knowledge of needs and open problems; the share of `field` protects both. The published works of others remain external resources.
- **Coverage of the outer side.** The shares of the outer side must cover all of its categories. The profile proposes no amount for `teaching` or `field`, and leaves the other types of asset, such as templates, without a bucket. The profile does not state how the plannable time left above the three proposed shares is divided. These amounts await the author.
- **Open question on floors.** The decision on buckets leaves open the categories that receive a lower bound, and the check of the settings that replaces the former minimums on knowledge and competence.
- **Appointments.** The supervision meetings and the lab meetings are appointments, removed from the plannable time. An appointment may state the type of deliverable expected for it and the duration of its preparation. The week planning fills that duration by default from the allocation, and the agent may adjust it. The profile proposes `PT3H` as the default duration of preparation of a meeting, whereas the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) leaves that default open. A preparation is charged to its parent: the work package that names the expected deliverable, such as the slides of a talk, or no parent, such as the reading before a meeting. Its budget is reserved in the weeks in which its tasks are committed, as that decision states. Its hours count against that reserve, not against the shares. Each task of a preparation reads the start of its appointment as a derived deadline, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states. The bucket that receives the hours of an appointment remains open in the decision on buckets.
- **Dates on tasks.** Two kinds of imposed date in this profile fall on a task, since the completion of the task is what the party receives, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states:
  - a quick check run for the supervisor carries `deadline: {due_by, strictness, party}`, whose party is the supervisor;
  - when teaching is assigned, a task of grading carries a deadline whose party is the students. The task also states `ready_from`: the copies are handed in on that date, so the selection skips the task before it.

  The budget of a task under a deadline is required.
- **Margins before deadlines.** The profile proposes, as an example value, an `intended_by` on the milestone `draft complete` of an article, as a margin before the deadline of its submission. The planning reads that date when it places the work and sets `scheduled_for`. The adjustments of the test of feasibility never read it.
- **Software and tools.** A framework intended for publication is a deliverable of the type `software`, under `research`. A tool built for the use of the agent is an asset, under `tools`. The purpose test of the decision on outputs, capital and investments places it there, since the agent keeps it for its future work. The first version of such a tool is an [investment](../kernel/objects/output.md#^investment), a plan record `plan/investments/<id>.yml` that names the tool in `asset`. Its work packages name it in `serves`. A tool released as a framework becomes a deliverable of the type `software` from its release.
- **Suite of tools.** The profile proposes an asset `tool-suite` to represent the ensemble of the tools of the agent. Work whose standard belongs to several tools together, such as the modularity of their interactions, is charged to that asset, as the decision on [outputs, capital and investments](../adr/outputs-capital-and-investments.md) states. Each tool remains an asset of its own, and a task is charged whole to one of them or to the suite.
- **Caps.** The profile proposes two [caps](../kernel/objects/bucket.md#^cap), each counting the endeavors of its bucket, deliverables or investments. The cap `active_max: 3` on `research` keeps the value of the retired global cap. The cap `active_max: 1` on `tools` keeps one investment in a tool active at a time.

## Activities

The research profile uses the activities of the default domain profile, and declares no activity of its own. The decision on the [vocabulary of activities](../adr/activity-vocabulary.md) states the complexity and the direction of each of these activities. That decision also states their signatures, except the signatures of *deriving* and *plotting*. The decision on [roles, outputs and activities](../adr/roles-outputs-and-activities.md) states those two signatures. An [activity](../kernel/objects/activity.md) is declared by its signature, the types of output consumed and the type produced. Each task takes the direction of its activity, `maintains` or `improves`, and no task states a direction of its own, as the decision on [workstreams and direction](../adr/workstreams-and-direction.md) states.

## Types of deliverable

Each type states a [roadmap](../kernel/objects/milestone.md#^roadmap) template, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. The template is the ordered list of the [milestones](../kernel/objects/milestone.md#^milestone), each a checkable state, with which a deliverable of the type starts. The templates below are proposals of the profile. The first milestone of each template is its [early milestone on the product](../kernel/objects/milestone.md#^early-milestone), and a milestone reached by a party names that party in parentheses.

| Type | Description | Predictability | Proposed roadmap template |
| --- | --- | --- | --- |
| `abstract` | summarizes results for the selection committee of a conference | `routine` | argument plan agreed · draft complete · submitted · decision received (selection committee) |
| `article` | reports established results to the field | `exploratory` | argument plan agreed · draft complete · internal review passed · submitted · decision received (journal) · revision submitted · accepted (journal) |
| `poster` | presents established results at a conference | `routine`, with a prior margin of 1.5 | argument plan agreed · layout complete · printed |
| `talk` | presents results to an audience | `routine` | argument plan agreed · slides complete · rehearsed within the allotted time |
| `chapter` | states published results as a chapter of the thesis | `routine` | argument plan agreed · draft complete · reviewed (supervisor) · revised |
| `software` | publishes a framework that the projects built | `exploratory` | minimal version running end to end · documentation complete · released |

The argument plan establishes the messages and the arguments, and has them agreed before any writing. Then, the writing projects them. The [work packages](../kernel/objects/work-package.md) of a deliverable are created for its next milestone only, by [rolling-wave planning](../kernel/objects/milestone.md#^rolling-wave). A second round of revision appends a repeated milestone to the roadmap of the article. The template is the list `milestones` of the type. Each milestone states its `acceptance_criteria` and `reached_by`, the agent or the key of a party. A milestone may state a `predictability` that overrides the predictability of the type, and the dates `deadline`, `scheduled_for` and `intended_by`.

## Cadences

| [Cycle](../kernel/objects/cycle.md) | Research |
| --- | --- |
| Season | two rounds |
| Round | four to six weeks, synchronized with the meetings with the supervisor; its last week is the cool-down |

The period of the season takes the default of two rounds, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states. The task of the season planning recurs every two iterations of the round by default, as the decision on [strategic review and recurrence rules](../adr/strategic-review-and-recurrence-rules.md) states. The decision on cycles leaves the notation of such a rule open. The same decision leaves open whether the cadence of a planning is the period of its cycle or the rule of recurrence of its task. That decision retires the parameter `cycle_length`, since the declaration of the round states its period.

## Enabled mechanisms

| Mechanism | Setting |
| --- | --- |
| Tooling control | on |
| Graph of work packages | on, over the work packages that exist |
| Calibration | on once `calibration_min_samples` entries exist in a class of calibration, a type of output with a class of predictability |
| Reactive work | on, light: kinds correspondence and requests of the lab, response modes `windowed` and `scheduled`, no `immediate` mode |
| External parties | on: the supervisor is the party to whom the agent is accountable (`reviews`, `imposes`); co-authors (`supplies`, `reviews`); reviewers and editors (`reviews`); the selection committees of conferences (`reviews`); the students, when teaching is assigned, as the party of the deadlines of grading |
| Delegation | on: AI agent runs as [members](../kernel/objects/member.md), and delegated persons as parties (`delegates`), whose output is reviewed and the review logged |
| Imposed deadlines | on: submissions to conferences and journals (`hard`), revisions and the thesis, on milestones; the checks run for the supervisor and, when teaching is assigned, grading, on tasks |
| Worth | ordinal |

The profile proposes three latencies: a few weeks for the supervisor on a chapter, about three months for the reviewers on an article, and about two months for a selection committee on an abstract. The latency of a party is logged per party, and below `latency_min_samples` the wait states its expected date, as the decision on [parties and derived deliverables](../adr/parties-and-derived-deliverables.md) states. The proposed latencies serve as values for those dates.

The deadline of the thesis spans several endeavors, the chapters, so it sits on an umbrella milestone, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. The thesis is a deliverable of its own, whose milestone `submitted` carries the date and depends on the milestones of its chapters through `depends_on`. The test of feasibility then sums the remaining estimates of the chapters. The profile does not yet propose the type of the thesis or its roadmap template.

## Modules

- [Bibliography](../modules/bibliography/_index.md), for the activities *surveying* and *watching*, whose tasks on the knowledge of the state of the art fall in the bucket `field`.
- [Mathematical mastery](../modules/mathematical-mastery/_index.md), for the activity *training*, whose tasks on the competence of the agent fall in the bucket `competence`.
- Four further modules are proposed for this profile, as the [index of modules](../modules/_index.md) lists.

## Notes specific to the domain

- **Delegation to agents.** AI agent runs are [members](../adr/members-and-delegation.md) of the team of the plan: each delegated task has a brief with a test of acceptance, and the time spent verifying the output is [logged apart](../kernel/processes/feedback.md#^verification-time).
- **Margins before calibration.** The prior margin of exploratory work is raised to 4, after the range of 4 to 10 that the [time-management course](../references/time-management-course.md) gives for research.
- **Review loops.** The submission of an article is a milestone reached by the agent, and the decision of the journal a milestone reached by the journal. A [wait](../adr/wait-records.md) stays open between the two, as [external coordination](../kernel/processes/external-coordination.md) states, and the latency is used for another article. The work packages of the revision are created once the decision fixes their scope.
- **Choice of problems.** The kernel does not address the choice of a problem. The season planning reads the ideas file and is the place of that choice, with the sources that the [phases of research](../references/research-phases.md) cite. The findings of *discovering* feed the ideas file.
