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

- **Target.** An aim may state quantitative targets, each over a period, such as two articles per year. A target is read at the review that closes its period: the weekly review, the cycle planning or the strategic review. An aim may omit its targets. ^target
- **Deliverable type.** The domain profile declares the deliverable types, as a vocabulary shared by every agent of a domain, and the agent settings bind them to roles.

## Deliverable

A **deliverable** is one instance of an aim, such as one article. The deliverable names its role and its deliverable type, and the two together identify its aim. The deliverable takes the typical acceptance criteria of that aim. When the deliverable is handed to a party, one criterion is the acceptance by that party. A deliverable is a plan record. In the [hierarchy of charging](work-hierarchy.md#^levels), a deliverable stands under its aim, whereas the assets and the overhead are roots beside the roles. ^deliverable
