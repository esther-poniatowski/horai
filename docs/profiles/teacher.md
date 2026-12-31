---
tags:
  - profile
  - wip
index: "[Profiles](docs/profiles/_index.md)"
aliases:
  - Teacher profile
---
# Teacher

> [!QUESTION] Goal: which values configure the kernel for a typical teacher, at a university or at a school, who teaches courses each year and grades the work of students under dates owed to them?

> [!WARNING] Sketch
> This profile tests the generality of the kernel. No use has validated its values.

## Roles and aims

The profile holds one role, `teacher`, in two variants. The two variants differ by the calendar of the teaching and by the parties to whom the teacher answers:

- **University lecturer.** A lecturer teaches courses over a term, gives its lectures as appointments, and prepares the materials and the assessments of each course. The lecturer grades under deadlines owed to the students, and answers the questions of the students in office hours. The department evaluates the role, and the role lists that party in `evaluated_by`, a party of the kind `department`, such as `evaluated_by: [mathematics-department]`.
- **School teacher.** A school teacher teaches classes on a weekly timetable, plans its lessons and marks the work of its pupils, within the calendar of the school. The teacher writes the reports of each term to the parents. The school evaluates the role, and the role lists that party in `evaluated_by`, a party of the kind `school`, such as `evaluated_by: [school]`.

In both variants, the role delivers the type of deliverable `course`, listed in `delivers`. The types of asset `materials`, `domain-competence` and `field-knowledge` serve the role, listed in `served_by`. The profile proposes the mission "teaches its subjects to its students" in `missions`.

A researcher who teaches merges this profile with the [research profile](research.md).

The agent settings declare the role and the aims in the form stated by the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md). The agent declares an aim only to state criteria. Therefore, the profile proposes aims on the types below only, and the types `materials` and `field-knowledge` take no aim:

| Aim | Type | Variant | Proposed criteria |
| --- | --- | --- | --- |
| `courses` | `course` | both | in `commitment_criteria`, a criterion `active_during` that allows the commitment of an endeavor on a course only before its term |
| `domain-competence` | `domain-competence`, of the nature `attainment` | both | a threshold that counts the endeavors on the competence completed in a year |

The [standards](../kernel/objects/role-and-aim.md#^standard) proposed belong to the outputs, and not to the aims:

- the standard of each course is declared as the default `indicators` of the type `course`;
- the standard of each bank of materials holds every exercise stated with its solution;
- the standard of the knowledge of the field holds two indicators, one on the state of the art of the subject and of its teaching, and one on the needs of the students.

A course taught each year is a standing deliverable, `completes: false`, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states. A bounded change of a course, such as a new course or the revision of a course, is an endeavor that names the course in `serves`. Its hours are charged to the course. A bank of materials kept by the teacher for several courses, such as exercises and their solutions, is an asset of the type `materials`.

## Buckets

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md) states:

| Bucket | Attachment | Allocation | Distribution |
| --- | --- | --- | --- |
| `teaching` | outer: `{deliverables_of: teacher}` | a share, `exact`, the largest of the plan; a cap `active_max: 1` | the blocks outside the lessons, in the weeks of the term |
| `materials` | outer: `{asset_types: [materials]}` | a share, `at_most`, low | the weeks outside the term |
| `competence` | outer: `{asset_types: [domain-competence]}` | a share, `at_least` | — |
| `field` | outer: `{asset_types: [field-knowledge]}` | a share, `at_least`; no amount proposed | one session of *watching* a week |
| `watch` | inner: `{effect: maintains}`, `within` the bucket `field` | a share, `at_least`, a floor; no amount proposed | the session of *watching* |
| `maintenance` | inner: `{effect: maintains}`, `within` the bucket `teaching` | a share, `at_least`, a floor; no amount proposed | — |
| `requests` | `none`: the reserve that serves requests | a reserve, the office hours of the lecturer or the time given to the questions of pupils and parents | the office hours, as request windows, blocks labelled with the reserve `requests` |
| `repairs` | `none`: the reserve for repairs | a reserve, sized from the logged load of the repairs | — |
| `overhead` | `overhead` | a reserve per week, of at most `PT1H25M` by default | the blocks of the week planning and of the day plannings |

- **Band on maintaining work.** The floor `maintenance` bounds from below the planned maintaining work on the courses, deferred fixes included. Its sources are the recurring update of the materials of a course before its term, of `trigger: schedule`. They also include the entries of the [register of debt](../kernel/processes/tooling.md#^debt), such as an exercise whose statement misleads the students. The profile proposes no ceiling. When the next lesson relies on materials that hold an error, the fix is an urgent repair, drawn from the reserve `repairs`.
- **Cap.** The cap `active_max: 1` of `teaching` counts the endeavors on the courses, and the standing courses take no place. Therefore, one new or revised course is prepared at a time.
- **Lessons as appointments.** The lectures and the lessons of the timetable are appointments, removed from the plannable time. Each lesson may state the duration of its preparation. Each task of the preparation reads the start of the lesson as a derived deadline, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states. The bucket that receives the hours of an appointment remains open in the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md).
- **Coverage of the outer side.** The profile proposes no amounts for `competence` and `field`, so the division of the plannable time remains open.

## Activities

The profile uses the activities of the default domain profile, and declares no activity of its own. *Grading* is the declared name of *evaluating* applied to copies, as the decision on the [vocabulary of activities](../adr/activity-vocabulary.md) states. The activity *teaching* is retired, since a lecture is an appointment.

## Types of deliverable

A milestone reached by a party names in parentheses the kind of party written in its `reached_by`, which each deliverable resolves to one of its declared parties, as the [milestone](../kernel/objects/milestone.md#^milestone) states. Every other milestone is reached by the agent. The first milestone of each template is its [early milestone on the product](../kernel/objects/milestone.md#^early-milestone). The domain profile proposed by the teacher profile declares in `party_kinds` three kinds of its domain. The templates and `evaluated_by` name the kinds `department` and `school`. The kind `student` is the kind of the party of the deadlines of grading.

| Type | Variant | Description | Kind | Predictability | Proposed roadmap template |
| --- | --- | --- | --- | --- | --- |
| `course` | both | teaches one subject to the students of one level, each year | standing, `completes: false` | `routine`, of the type of endeavor `design` | in `endeavors: {design: {milestones}}`, the template of an endeavor that designs or revises a course: assessment of the course stated · syllabus submitted · syllabus approved (`department` or `school`) · materials of the first unit complete · materials of every unit complete |

The early milestone of an endeavor on a course is its assessment, a test of the final performance of the students. Backward design fixes the assessment evidence in the same way, before the activities of teaching. The note on [product-first methods](../references/product-first-methods.md) documents that order. The work that precedes the assessment is bounded by its budget and by the checkpoint, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. Every course inherits the default `indicators` of the type `course`. Those default indicators state a proposed standard of two indicators with their levels:

- `grading-delay`, the days between an assessment and the return of its grades, `{bound: at_most, level: 14}`;
- `late-materials`, the lessons of a term whose materials were not available before the lesson, `{bound: at_most, level: 0, per: P6M}`.

- **Work within the term.** The preparation of the lessons, the writing of the assessments and the grading of a term are tasks charged to the course, without an endeavor. The assessments and the grade sheets are intermediate outputs of the course, since they are used only inside it.
- **Grading under a deadline.** A task of grading carries `deadline: {due_by, strictness, party}`, whose party is the students, since the students receive the grades returned. The task also states `ready_from`, the date at which the copies are handed in, so the selection skips the task before that date. The budget of a task under a deadline is required.
- **Reports to parents.** For a school teacher, the reports of a term are tasks charged to the course, with a deadline set by the school. Their `ready_from` is the date at which the school closes the marks of the term.
- **End of a course.** A course no longer taught is retired, by the event `retired`. A revision abandoned before its term is dropped.

## Cadences

| [Cycle](../kernel/objects/cycle.md) | University lecturer | School teacher |
| --- | --- | --- |
| Season | the term, or the period between two terms | the term of the school calendar |
| Round | half of a term | the weeks between two holidays of the school calendar |
| Week | the week of the timetable of the lectures | the week of the timetable of the classes |

The calendar of the institution fixes the iterations, so the season and the round depart from the defaults of the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md). The weeks outside the term receive the endeavors on the courses and the work on the materials.

## Settings of a typical agent

The profile proposes the values below for the [agent settings](../specification/agent-settings-record.md) of a typical agent, beside the enabled mechanisms of the next section:

- **Worth.** `scale: ordinal`, in both variants.
- **Energy.** No span of `energy.high` is proposed, since the hours of high energy differ between agents.
- **Parameters.** No override is proposed: the defaults of the [parameters](../kernel/foundations/parameters.md#^parameter-table) apply.

## Enabled mechanisms

| Mechanism | University lecturer | School teacher |
| --- | --- | --- |
| Reactive work | on, medium: the questions of the students, response mode `windowed` in the office hours, and the requests of the department, `scheduled` | on, medium: the questions of the pupils and of the parents, response mode `windowed` |
| External parties | the students (`consumes`, `requests`), as the party of the deadlines of grading; the department (`imposes`, `reviews`) | the pupils (`consumes`); the parents (`requests`); the school (`imposes`, `reviews`) |
| Imposed deadlines | on: the return of the grades and the submission of the syllabus, on tasks and milestones | on: the return of the marks and the reports of the term, on tasks |

## Notes specific to the domain

- **Lessons fix the week of the term.** The lessons of a term occupy fixed appointments, and the work left in the plannable time is mostly preparation and grading under derived or imposed deadlines. Therefore, the [test of feasibility](../kernel/processes/imposed-deadlines.md#^feasibility-test) of each week reads the deadlines of grading against the capacity left by the lessons.
- **Office hours bound the questions.** A question of a student enters the reserve `requests`, and is answered in the next office hours, as the response mode `windowed` states.
