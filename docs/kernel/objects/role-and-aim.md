---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Role
  - Aim
  - Target of an aim
  - Deliverable
---
# Role and aim

> [!QUESTION] Goal: for which mission, and toward which deliverable types, is the work of the agent done, so that each role is reviewed as its party evaluates it?

## Role

A **role** is a mission assigned to the agent and evaluated by a party through the deliverables required of it, such as the roles of researcher, teacher or administrator. An agent holds one role or several, declared in its agent settings. The rules are stated in the decision on [roles, outputs and activities](../../adr/roles-outputs-and-activities.md). ^role

## Aim

An **aim** is a deliverable type bound to a role, with its characteristic properties and its typical acceptance criteria. Peer-reviewed articles are an aim of the role of researcher, and assessments of students an aim of the role of teacher. The agent settings declare the aims with their roles, and an aim has no record of its own. The rules are stated in the decision on [aims and targets](../../adr/aims-and-targets.md). ^aim

- **Target.** An aim may state quantitative targets, each over a period, such as two articles per year, written `{count: 2, per: P1Y}`. A target counts the deliverables of its aim done within its period. A target is read at the planning of a cycle that declares the operation *assess*, held when the period of the target closes. By default, that planning is the week planning, the round planning or the season planning. An aim may omit its targets. ^target
- **Missed target.** A target missed at the close of its period records a deviation. The planning of the cycle that admits the deliverables, the season planning by default, answers the deviation by protecting the aim or by revising the target in a recorded decision.
- **Admission criteria.** An aim may state, in `admission`, criteria that its deliverables must meet to be admitted, beside the cap `active_deliverables_max` and the test of feasibility. A criterion of readiness, `ready_when`, names a recorded fact that must hold, such as an existing result for an article or an accepted abstract for a talk. A criterion of fit, `active_during`, names a period within which a deliverable of the aim may be active, such as the term of a course. The [admission](../processes/plannings.md#^admission) reads these criteria. The form of a criterion of readiness remains open. ^admission-criteria
- **No state.** An aim carries no state: it exists by its declaration in the agent settings, and is removed when the agent drops it.
- **Check of an aim.** The check of the settings rejects an aim whose deliverable type falls in no [bucket](bucket.md#^sides) of the outer side with a positive amount.
- **Targets, not deadlines.** An aim states targets, not deadlines. A deadline is recorded on the deliverable or the work package that it concerns.
- **Deliverable type.** The domain profile declares the deliverable types, as a vocabulary shared by every agent of a domain, and the agent settings bind them to roles.

## Deliverable

A **deliverable** is one instance of an aim, such as one article. The deliverable names its role and its deliverable type, and the two together identify its aim. The deliverable takes the typical acceptance criteria of that aim. When the deliverable is handed to a party, one criterion is the acceptance by that party. A deliverable records the date at which it becomes `done` in `completed`. A deliverable is a plan record. In the [hierarchy of charging](work-hierarchy.md#^levels), a deliverable stands under its aim, whereas the assets and the overhead are roots beside the roles. ^deliverable
