---
tags:
  - profile
index: "[Profiles](docs/profiles/_index.md)"
aliases:
  - Research profile
  - Researcher profile
---
# Research

> [!QUESTION] Goal: which values configure the kernel for a typical researcher, early in a career or leading a group, who carries several projects toward publications?

## Roles and aims

The profile holds one role, `researcher`, in two variants. The two variants differ by the parties that evaluate the role and by the types of deliverable that the role delivers, listed in `delivers`:

- **Early-career researcher.** A doctoral or postdoctoral researcher is accountable to a supervisor or to a principal investigator, a party of the kind `supervisor`, which the role lists in `evaluated_by`, such as `evaluated_by: [thesis-supervisor]`. The role delivers `abstract`, `article`, `poster`, `talk` and `software`, and, for a doctoral researcher, `chapter` and `thesis`.
- **Principal investigator.** A principal investigator leads a group, and is accountable to its institution and to its funders. The role lists in `evaluated_by` one party of the kind `institution` and one party of the kind `funder` for each funder, such as `evaluated_by: [university, research-council]`. The role adds `grant-proposal`, `supervision` and `review` to the types of the early-career variant, except `chapter` and `thesis`.

In both variants, the types of asset `domain-competence`, `network` and `field-knowledge` serve the role, listed in `served_by`. The profile proposes the mission "advances the knowledge of the field" in `missions`.

When the researcher also teaches, this profile merges with the [teacher profile](teacher.md). The merge adds the role `teacher`, the aims of the teacher profile and its buckets, and both roles may list one type of asset in `served_by`.

The agent settings declare the roles and the aims in the form stated by the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md). The agent declares an aim only to state criteria. Therefore, the profile proposes aims on the types below only, and the other types of deliverable and of asset take no aim:

| Aim | Type | Variant | Proposed criteria |
| --- | --- | --- | --- |
| `articles` | `article` | both | in `commitment_criteria`, a criterion `ready_when` that names an existing result; an indicator without a level, the impact factor of the venues, reported at the review; no [threshold](../kernel/objects/role-and-aim.md#^threshold) proposed; `{count: 2, per: P1Y, milestone: accepted}` is an example value |
| `talks` | `talk` | both | in `commitment_criteria`, a criterion `ready_when` that names an accepted abstract |
| `domain-competence` | `domain-competence`, of the nature `attainment` | both | an example value: `{count: 1, per: P1Y, milestone: mastered, type: domain}`, a [threshold](../kernel/objects/role-and-aim.md#^threshold) that counts the endeavors of the type `domain` that reach their milestone `mastered` within a year |
| `network` | `network`, of the nature `attainment` | both | an indicator `active-collaborations`, reported at the review |

The [standards](../kernel/objects/role-and-aim.md#^standard) proposed belong to the outputs, and not to the aims:

- the standard of the network holds at least one exchange a year with each active contact, with an [`alert`](../kernel/objects/role-and-aim.md#^alert);
- the standard of the knowledge of the field holds two indicators, one on the state of the art and one on the needs and open problems of the field;
- the standard of each supervision is stated in the section [types of deliverable](#types-of-deliverable).

The three types of asset are standing outputs, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states. Each bounded effort on one of these assets is an endeavor. The endeavor names the asset in `serves`, and its hours are charged to that asset. The mastery of one domain is an endeavor on the competence. The competence is an attainment, so the acceptance criteria of that endeavor, and those of each milestone of its roadmap, are indicators at a level, as the [nature of an output](../kernel/objects/output.md#^nature) requires. The type `domain-competence` declares one type of endeavor, `domain`, whose template states two milestones:

- `first-exercises`, the early milestone on the product: `{indicator: exercises-solved, bound: at_least, level: 10}`, the exercises of the domain solved;
- `mastered`: `{indicator: solved-without-notes, bound: at_least, level: 0.8}`, the fraction of a closing set of exercises of the domain solved without notes.

The levels 10 and 0.8 are example values. The aim `domain-competence` and the type of endeavor `domain` with its template are example values, not defaults for a typical researcher. So are the share and the daily block of the bucket `competence`.

When a recorded value of the exchanges with the network crosses its alert, a task of *reconnecting*, of [`trigger: condition`](../kernel/objects/activity.md#^trigger), keeps a contact active before the standard fails.

## Buckets

The shares assume a plannable capacity of about 30 hours a week, the time left once the appointments and the reserves are removed. ^shares

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md) states:

| Bucket | Attachment | Allocation | Distribution |
| --- | --- | --- | --- |
| `research` | outer: `{deliverables_of: researcher}` | a share, `exact`, 45%; a cap `active_max: 3` | the longest blocks, at the hours of high energy |
| `competence` | outer: `{asset_types: [domain-competence]}` | an example value: a share, `at_least`, 20% | an example value: a daily block at a fixed hour, plus one longer fixed block |
| `field` | outer: `{asset_types: [field-knowledge, network]}` | a share, `at_least`; no amount proposed | one session of *watching* a week, as the [bibliography module](../modules/bibliography/reading-pipeline.md) proposes |
| `watch` | inner: `{effect: maintains}`, `within` the bucket `field` | a share, `at_least`, a floor; no amount proposed | the session of *watching* |
| `maintenance` | inner: `{effect: maintains}`, over the whole plan | a share, `at_least`, a floor; no amount proposed | the blocks outside the hours of high energy |
| `requests` | `none`: the reserve that serves requests | a reserve, `exact`, `PT1H30M` per week for the early-career variant, larger for a principal investigator; a prior that the logged load replaces | one request window a day, a block labelled with the reserve `requests` |
| `repairs` | `none`: the reserve for repairs | a reserve; no prior proposed, since the logged load of the repairs sizes it | — |
| `overhead` | `overhead` | a reserve, `at_most`, `PT1H25M` per week | the blocks of the week planning and of the day plannings |

The values are [policies](../kernel/foundations/parameters.md#^parameter-kinds): the logs report deviations from them, and only the season planning changes them. The reserves are removed before the shares divide the plannable time, and so is the reserve of a preparation, in the weeks in which its tasks are committed.

- **Band on maintaining work.** The floor `maintenance` bounds from below the planned maintaining work, deferred fixes included. The profile proposes no ceiling. The sources of the floor are three:
  - the recurring tasks of `trigger: schedule`, such as the sessions of *recalling* a domain learned;
  - the tasks of *reconnecting*, of `trigger: condition`;
  - the entries of the [register of debt](../kernel/processes/tooling.md#^debt), of `trigger: debt`, such as a fragile script of the analyses of an article.

  When a fault blocks work, its fix is an urgent repair, drawn from the reserve `repairs`. Another fault is deferred, and its fix counts under the floor. The profile proposes no amount for the floor, since the floor has no default, and the round planning runs the [check of the floors](../kernel/processes/capacity-allocation.md#^floor-check).
- **Knowledge of the field.** The reading that a work package needs is charged to the target output of that work package. The reading with a deferred payoff serves the asset of the type `field-knowledge`. *Watching* maintains that asset, under the floor `watch`, whereas *surveying* and *discovering* improve it, under the share of `field`.
- **Coverage of the outer side.** The shares of the outer side must cover all of its categories. The profile proposes no amount for `field`, which holds both the knowledge of the field and the network, and no bucket for other types of asset, such as templates. The share of 15% formerly proposed for the tools remains unallocated, and no other share is raised. The division of the plannable time left after the shares of `research` and `competence` remains open.
- **One bucket for every deliverable of the role.** A bucket of the outer side attaches to the deliverables of one role. Therefore, the bucket `research` holds the grant proposals, the supervisions and the reviews of a principal investigator beside the articles. No bucket bounds the time of supervision against the time of writing.
- **Caps.** The cap `active_max: 3` of `research` counts its endeavors, and the standing supervisions take no place. A talk or a poster derived from an active article shares the place of that article.
- **Appointments.** The supervision meetings, the meetings of the group and the seminars are appointments, removed from the plannable time. An appointment may state the type of deliverable expected for it, such as a talk at a seminar, and the work of that deliverable prepares the appointment. Any other appointment, such as a supervision meeting, states the duration of its preparation when it needs one, as the [preparation of an appointment](../kernel/processes/capacity-allocation.md#^preparation) states. Each task of a preparation reads the start of its appointment as a derived deadline. The bucket that receives the hours of an appointment remains open in the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md).

## Activities

The profile uses the activities of the default domain profile, and declares no activity of its own. The decision on the [vocabulary of activities](../adr/activity-vocabulary.md) states the signature, the complexity and the effect of each activity. Each task takes the effect of its activity, as the decision on [workstreams and effect](../adr/workstreams-and-effect.md) states.

## Types of deliverable

Each one-shot type states a [roadmap](../kernel/objects/milestone.md#^roadmap) template. The first milestone of each template is its [early milestone on the product](../kernel/objects/milestone.md#^early-milestone), reached by the agent. A milestone reached by a party names in parentheses the kind of party written in its `reached_by`, such as `co-author`, `journal` or `selection-committee`. Each deliverable resolves that kind to one of its declared parties, as the [milestone](../kernel/objects/milestone.md#^milestone) states. The default domain profile ships the kind `supervisor`. The domain profile proposed by the research profile declares in `party_kinds` the other kinds named in this note: `co-author`, `journal`, `selection-committee`, `jury`, `institution` and `funder`. Every other milestone is reached by the agent.

| Type | Variant | Description | Kind | Predictability | Proposed roadmap template |
| --- | --- | --- | --- | --- | --- |
| `abstract` | both | summarizes results for the selection committee of a conference | one-shot | `routine` | argument plan written · argument plan agreed (`co-author`) · draft complete · submitted · decision received (`selection-committee`) |
| `article` | both | reports established results to the field | one-shot | `exploratory` | argument plan written · argument plan agreed (`co-author`) · draft complete · internal review passed (`co-author`) · submitted · decision received (`journal`) · revision submitted · accepted (`journal`) |
| `poster` | both | presents established results at a conference, derived from an article or an abstract | one-shot | `routine`, with a prior margin of 1.5 | argument plan written · layout complete · printed |
| `talk` | both | presents results to an audience, derived from an article or an abstract | one-shot | `routine` | argument plan written · slides complete · rehearsed within the allotted time |
| `software` | both | publishes a framework built by the projects | one-shot; standing when the deliverable states `completes: false` | `exploratory` | minimal version running end to end · documentation complete · released |
| `chapter` | early career, doctoral | states published results as a chapter of the thesis | one-shot | `routine` | argument plan written · draft complete · reviewed (`supervisor`) · revised |
| `thesis` | early career, doctoral | gathers the chapters for the jury | one-shot | `routine` | plan of the thesis written, with the argument of each chapter · submitted · defended · degree awarded (`jury`) |
| `grant-proposal` | principal investigator | requests the funds of a project from a funder | one-shot | `exploratory` | aims stated on one page · draft complete · budget approved (`institution`) · submitted · decision received (`funder`) |
| `review` | principal investigator | evaluates a manuscript for a journal | one-shot | `routine` | main objections listed · report submitted |
| `supervision` | principal investigator | supervises the work of one student | standing, `completes: false` | — | none: the standard proposed holds `meetings`, `{bound: at_least, level: 4, per: P1M}`, and `feedback-delay` on a draft, in days, `{bound: at_most, level: 14}` |

The [work packages](../kernel/objects/work-package.md) of a deliverable are created for its next milestone only, by [rolling-wave planning](../kernel/objects/milestone.md#^rolling-wave). A second round of revision appends a repeated milestone to the roadmap of the article. The argument plan establishes the messages and the arguments before any writing. Then, the writing projects them.

- **Code.** The typical researcher keeps no tool suite: the code of the analyses is an [intermediate output](../kernel/objects/output.md#^output-class) of the articles that use it, and is charged to them. When a researcher maintains a library, the researcher declares that library as a new standing deliverable of the type `software`, by `completes: false` on the deliverable, or as an asset of a type of its own.
- **Software.** A framework is one-shot by default, and a released framework remains one-shot. A library maintained after a release is a new standing deliverable, declared by the researcher, since no deliverable passes from one-shot to standing, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states. Each new version of a maintained library is an endeavor of the type of endeavor `release`, and names the library in `serves`. The type `software` declares that type of endeavor in `endeavors`, for its deliverables marked `completes: false`, with the template: prototype running end to end, a [gate](../kernel/objects/milestone.md#^gate) with `decides: [continue, drop]` · documentation complete · released.
- **Thesis.** The deadline of the thesis spans several endeavors, the chapters, so it is placed on an [umbrella milestone](../kernel/objects/milestone.md#^umbrella-milestone). The milestone `submitted` of the thesis depends on the milestones `revised` of its chapters through `depends_on`.

## Cadences

| [Cycle](../kernel/objects/cycle.md) | Research |
| --- | --- |
| Season | two rounds |
| Round | four to six weeks, synchronized with the meetings with the supervisor in the early-career variant, and with the meetings of the group for a principal investigator; its last week is the cool-down |

The season takes the default of two rounds, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states. The task of the season planning recurs every two iterations of the round, as the decision on [strategic review and recurrence rules](../adr/strategic-review-and-recurrence-rules.md) states. The notation of such a rule remains open in the decision on cycles. Whether the cadence of a planning is the period of its cycle or the rule of recurrence of its task also remains open there.

## Settings of a typical agent

The profile proposes the values below for the [agent settings](../specification/agent-settings-record.md) of a typical agent, beside the enabled mechanisms of the next section:

- **Worth.** `scale: ordinal`, in both variants.
- **Energy.** No span of `energy.high` is proposed, since the hours of high energy differ between agents.
- **Parameters.** The `prior_margin` of exploratory work is raised to 4, after the range of 4 to 10 that the [time-management course](../references/time-management-course.md) gives for research. The defaults of the other [parameters](../kernel/foundations/parameters.md#^parameter-table) apply.

## Enabled mechanisms

| Mechanism | Early-career researcher | Principal investigator |
| --- | --- | --- |
| Tooling control | on | on |
| Graph of work packages | on, over the work packages that exist | on, over the work packages that exist |
| Calibration | on once `calibration_min_samples` entries exist in a class of calibration | on once `calibration_min_samples` entries exist in a class of calibration |
| Reactive work | on, light: kinds correspondence and requests of the group, response modes `windowed` and `scheduled` | on, medium: the questions of the students and of the staff, and the invitations to review, response modes `windowed` and `scheduled` |
| External parties | the supervisor (`reviews`, `imposes`); co-authors (`supplies`, `reviews`); reviewers and editors (`reviews`); selection committees (`reviews`) | the institution (`imposes`); funders (`reviews`, `imposes`); students and staff of the group (`delegates`, `supplies`); co-authors, editors and selection committees, as in the early-career variant |
| Delegation | on where the user delegates: AI agent runs as [members](../kernel/objects/member.md) | on: the students and the staff as parties (`delegates`), and AI agent runs as members where the user delegates |
| Imposed deadlines | submissions to conferences and journals (`hard`), revisions and the thesis, on milestones; the checks run for the supervisor, on tasks | the calls for grant proposals (`hard`) and the reports of reviews, on milestones; the letters of recommendation for a student, on tasks |

The profile proposes four latencies:

- a few weeks for the supervisor on a chapter;
- about three months for the reviewers of an article;
- about two months for a selection committee;
- about six months for a funder.

The latency of a party is logged per party. Below `latency_min_samples`, the wait states its expected date, as the decision on [parties and derived deliverables](../adr/parties-and-derived-deliverables.md) states.

## Modules

- [Bibliography](../modules/bibliography/_index.md), for the activities *surveying* and *watching*, whose tasks on the knowledge of the field fall in the bucket `field`.
- [Mathematical mastery](../modules/mathematical-mastery/_index.md), for the activity *training*, where the competence of the agent is mathematical.
- Four further modules are proposed for this profile, as the [index of modules](../modules/_index.md) lists.

## Notes specific to the domain

- **Dates on tasks.** A quick check run for the supervisor carries `deadline: {due_by, strictness, party}`, whose party is the supervisor, since the supervisor receives the completed task. A letter of recommendation carries a deadline whose party is the student. The budget of a task under a deadline is required, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states.
- **Margins before deadlines.** The profile proposes an `intended_by` on the milestone `draft complete` of an article, as a margin before the deadline of its submission. The planning reads that date when it sets `scheduled_for`, and the adjustments of the test of feasibility never read it.
- **Review loops.** The submission of an article is a milestone reached by the agent, and the decision of the journal a milestone reached by the journal. A [wait](../adr/wait-records.md) remains open between the two, and the latency serves another article. The work packages of the revision are created once the decision fixes their scope.
- **Decisions on invitations.** An invitation to review, or a request of a student, is a candidate of a planning. The planning commits, defers, delegates or drops the candidate, as the decision on [decisions and events](../adr/decisions-and-events.md) states.
- **Ends.** An article abandoned is dropped, and its event `started` records whether work began. A supervision is retired, by the event `retired`, when the student leaves the group, and so is a library whose maintenance stops.
- **Delegation to agents.** Each task delegated to an AI agent run has a brief with a test of acceptance, and the time spent verifying the output is [logged apart](../kernel/processes/feedback.md#^verification-time).
- **Choice of problems.** The kernel does not address the choice of a problem. The season planning reads the ideas file and is the place of that choice, with the sources that the [phases of research](../references/research-phases.md) cite. The findings of *discovering* feed the ideas file.
