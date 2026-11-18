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

## Decision

- **Aim.** An aim is a deliverable type bound to a role, with its characteristic properties and its typical acceptance criteria. Examples:
  - peer-reviewed articles, presentations at conferences and reports to the supervisor, for the role of researcher;
  - courses, teaching materials and assessments of students, for the role of teacher;
  - features, security and migrations of the platform of a team, for the role of administrator.
- **Target.** An aim may state quantitative targets, each over a period, such as two articles per year. A target is read at the review that closes its period: the weekly review, the cycle planning or the strategic review.
- **Deliverable.** A deliverable is one instance of an aim, such as one article. A deliverable names its role and its deliverable type, which together identify its aim, and takes the typical acceptance criteria of that aim. When the deliverable is handed to a party, one criterion is the acceptance by that party.
- **Placement.** The deliverable types are declared in the method profile, as vocabulary shared by every agent of a domain. The aims, with their targets, are declared in the agent settings, with the roles. The deliverables are plan records.
- **Targets are optional.** An aim may omit its targets.

## Constraints that decide the formats

- **A role is evaluated on its deliverables.** The party that assigns a role judges the deliverables that it requires, against the criteria that it imposes, as the description of a product states its quality criteria in [PRINCE2](../references/prince2.md).

## Options weighed

- **An objective with an outcome, indicators and assumptions.** Rejected by the author: a role is evaluated on its deliverables.
- **An aim as an object distinct from the deliverable type.** Rejected: the binding of a deliverable type to a role states the aim without a further object.
- **"Key result" for a target.** Rejected: in practice, key results are stated as outputs and tasks, and the term adds nothing to a target stated on a class of deliverables.
- **A purpose above every aim.** Rejected: no rule reads it.

## Consequences

- This decision, amended in place, replaces the objective with its outcome, its indicators and its assumptions.
- The record of a purpose is retired. The strategic review replaces its step on purposes by the assessment of the admission criteria on the aims.
