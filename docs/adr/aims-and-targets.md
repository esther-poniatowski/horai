---
tags:
  - decision
status: accepted
created: 2026-11-16
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Aim
  - Target of an aim
  - Deliverable type of a role
---
# Aims and targets

> [!QUESTION] Goal: what does an aim state, and how is a deliverable judged, so that the work of each role is reviewed as its party evaluates it?

A purpose stated a title, a description read by no rule, and a deadline. A first replacement stated an objective with an outcome, indicators and assumptions, on the model of the purpose of a logical framework. The author then modelled the work by [roles](roles-outputs-and-activities.md): a party evaluates a role through the deliverables that it requires, against criteria that the party imposes.

> [!WARNING] Partly replaced
> The decision on [aims, criteria and thresholds](aims-criteria-and-thresholds.md) replaces the target by the threshold, extends the aims to the assets, and states four kinds of criterion.
> The decision on [allocation by target output and direction](allocation-by-target-output-and-direction.md) replaces the cap `active_deliverables_max` by an optional cap per bucket, and retires the order of admission that put first the candidates of a bucket without active work. That decision records the choice of the agent among tied candidates under `selections` in the log entry of the planning, which settles the open question on that field.
> The decision on [milestones and roadmaps](milestones-and-roadmaps.md) places every deadline on a milestone: the deadline of a deliverable is the deadline of its last milestone, and a work package states none.
> The decision on [decisions and events](decisions-and-events.md) names the admission of a deliverable its commitment, renames the admission criteria `commitment_criteria`, and retires the operation *admit*. That decision also replaces the date `completed` of a deliverable by its event `completed`. The decision on [dates and urgency](dates-and-urgency.md) also places a deadline on a task, and derives the deadline of a work package from its tasks.

## Decision

- **Aim.** An aim is a deliverable type bound to a role, with its characteristic properties and its typical acceptance criteria. Examples:
  - peer-reviewed articles, presentations at conferences and reports to the supervisor, for the role of researcher;
  - courses, teaching materials and assessments of students, for the role of teacher;
  - features, security and migrations of the platform of a team, for the role of administrator.
- **Target.** An aim may state quantitative targets, each over a period, such as two articles per year. A target is read at the planning of a cycle that declares the operation *assess*, held when the period of the target closes: the week planning, the round planning or the season planning by default. A target counts the deliverables of its aim done within its period.
- **Missed target.** A target missed at the close of its period records a deviation. The planning of the cycle that admits the deliverables, the season planning by default, answers the deviation by protecting the aim or by revising the target in a recorded decision.
- **No state.** An aim carries no state: it exists by its declaration in the agent settings, and is removed when the agent drops it.
- **Check of an aim.** The check of the settings rejects an aim whose deliverable type falls in no bucket of the outer side with a positive amount.
- **Admission criteria.** An aim may state criteria that its deliverables must meet to be admitted, beside the cap `active_deliverables_max` and the test of feasibility:
  - a criterion of readiness names a recorded fact that must hold, such as an existing result for an article, or an accepted abstract for a talk;
  - a criterion of fit names a period within which a deliverable of the aim may be active, such as the term of a course.
- **Order of admission.** When the candidates outnumber the free places at the season planning, the candidates of a bucket of the outer side that holds no active work come first, then the candidates with the earliest deadline, then the choice of the agent, recorded in the log entry of the planning.
- **Deadlines.** An aim states targets, not deadlines. A deadline is recorded on the deliverable or the work package that it concerns.
- **Deliverable.** A deliverable is one instance of an aim, such as one article. A deliverable names its role and its deliverable type, which together identify its aim, and takes the typical acceptance criteria of that aim. When the deliverable is handed to a party, one criterion is the acceptance by that party. A deliverable records the date at which it becomes `done`.
- **Placement.** The deliverable types are declared in the domain profile, as vocabulary shared by every agent of a domain. The aims, with their targets, are declared in the agent settings, with the roles. The deliverables are plan records.
- **Targets are optional.** An aim may omit its targets.

## Constraints that decide the formats

- **A role is evaluated on its deliverables.** The party that assigns a role judges the deliverables that it requires, against the criteria that it imposes, as the description of a product states its quality criteria in [PRINCE2](../references/prince2.md).
- **A criterion reads a recorded fact.** No record names the party that evaluates a role, so a criterion such as the requirement of a deliverable type by a party cannot be decided.
- **Instances are admitted one by one, and classes stand.** The references admit and stop projects one by one. A strategic bucket divides the resources before any project is ranked, as the note on [capacity allocation by class](../references/capacity-allocation-by-class.md) states. An area of focus is one of "the four to seven major areas of responsibility", as the note on [Getting Things Done and PARA](../references/getting-things-done-and-para.md) states.

## Options weighed

- **An objective with an outcome, indicators and assumptions.** Rejected by the author: a role is evaluated on its deliverables.
- **An aim as an object distinct from the deliverable type.** Rejected: the binding of a deliverable type to a role states the aim without a further object.
- **"Key result" for a target.** Rejected: in practice, key results are stated as outputs and tasks, and the term adds nothing to a target stated on a class of deliverables.
- **A purpose above every aim.** Rejected: no rule reads it.
- **Criteria that admit, keep or drop an aim itself.** Rejected by the author: the admission criteria of an aim govern its deliverables.
- **A state of an aim, such as held.** Rejected by the author: no rule would read it beyond the check of the settings.
- **One cap of active deliverables per bucket.** Rejected: it divides a cap that counts lines of work, so three places among three buckets leave one place to each.
- **A rank of the deliverables, or the order of their arrival, for admission.** Rejected by the author in favour of the earliest deadline, then the recorded choice of the agent.

## Consequences

- This decision, amended in place, replaces the objective with its outcome, its indicators and its assumptions.
- The record of a purpose is retired. The season planning replaces its step on purposes by the targets of the aims and by the admission criteria of each aim, read when its deliverables are admitted.
- The [explicit names](explicit-names.md) name the admission criteria `admission`, with `ready_when` and `active_during`, and the date of completion of a deliverable `completed`.
- Two questions remain open: the form of a criterion of readiness, and the field of the log entry that records the choice of the agent among the candidates.
