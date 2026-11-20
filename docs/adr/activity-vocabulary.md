---
tags:
  - decision
status: accepted
created: 2026-11-17
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Vocabulary of activities
  - Direction of an activity
---
# Vocabulary of activities

> [!QUESTION] Goal: which activities does the default domain profile declare, so that each activity has a precise signature and one direction?

An [activity](roles-outputs-and-activities.md) is a verb applied to a type of output, declared by its signature. The vocabulary of the research profile held activities without a precise signature. *Coding* produced simulations and libraries, *maintaining* named no change, and *teaching* named an appointment. *Networking* named the aim served, and *administering* named a role. *Planning* named both the plan of a week and the work packages of one deliverable.

## Decision

- **Developing and simulating.** *Coding* is split into *developing*, specification → code, and *simulating*, code and parameters → data.
- **Fixing, refactoring and clearing.** *Maintaining* is replaced by activities whose signature can be stated: *fixing*, *refactoring* and *clearing*.
- **Writing.** *Writing* turns results, figures and references into a manuscript.
- **Corresponding.** *Corresponding* turns the thread so far, possibly empty, and the matter of the exchange into a message sent. The messages received are external resources, so the activity covers both the opening of an exchange and the reply.
- **Activities retired.** *Teaching* is retired: a lecture is an appointment, and the tasks that prepare it state their own activities. *Networking* and *administering* are retired as activities, and may name buckets instead:
  - a bucket of administration attaches to the deliverable types of the role of administrator, such as reports, forms and minutes;
  - a bucket of networking attaches to the network of contacts, an asset of the agent, like its competence.
- **Decomposing.** *Decomposing* turns the next milestone of a target output, with its acceptance criteria, into work packages. The term follows the decomposition of a work breakdown structure.
- **Evaluating and deciding.**
  - *Evaluating* turns an output and its acceptance criteria into a verdict. A peer review and a design review are evaluations.
  - *Deciding* turns the options and the criteria of a choice into a decision record. The activity weighs a design or a strategy of implementation before the production that it governs.
- **Grading.** *Grading* is the declared name of the activity *evaluating* applied to copies, whose verdicts are grade sheets: copies, template and grading scale → grade sheets. A filter on *evaluating* therefore includes grading.
- **Delegating.** *Delegating* turns a task and its context into a brief for a member. The decision on [members and delegation](members-and-delegation.md) states when the sessions of the user on a delegated task count as *delegating*.
- **Activities of the overhead.**
  - *planning*: settings, records, logs and calendar → plan of a period, a day, a week or a round;
  - *reviewing*: plan of a period and logs → review of that period;
  - *triaging*: entries of the inbox → tasks, entries of the ideas file, or discarded entries;
  - *configuring*: situation of the agent → settings.
- **Signatures of upkeep, reading and learning.**
  - *fixing*: component, recorded defect, such as a failing test or a defect report → repaired component;
  - *refactoring*: component, the control that fixes its behavior, such as its test suite → restructured component, with its behavior kept;
  - *clearing*: storage, retention rules → cleared storage;
  - *documenting*: component, its specification → documentation;
  - *surveying*: literature, question → notes, references;
  - *watching*: new items of a source, such as alerts and new publications → reading list;
  - *recalling*: notes of a concept studied earlier, as input, and the criterion of closure stated by the agent, if any, as control → competence;
  - *reconnecting*, declared as `variant_of: corresponding`: the thread with a contact, as input, and the standard of the network, as control → message;
  - *discovering*: sources on the parties served or on the field, such as interviews, feedback, reviews and conversations, as input, and the deliverable types of the role, as control → open problems, each a statement of a need or an open problem with its source;
  - *training*: material, exercises → domain competence, the type of asset `domain-competence`.
- **Complexities.** The default complexity of an activity is:
  - `high` for *deriving*, *writing*, *developing*, *decomposing*, *deciding* and *training*;
  - `medium` for *plotting*, *simulating*, *evaluating*, *delegating*, *fixing*, *refactoring*, *documenting*, *surveying*, *recalling*, *discovering*, *planning* and *reviewing*;
  - `low` for *corresponding*, *clearing*, *watching*, *triaging* and *configuring*.

  *Grading* takes the complexity of *evaluating*, and *reconnecting* the complexity of *corresponding*, `low`.
- **Directions.** Each activity has one direction, and every task of the activity takes that direction, as the decision on [workstreams and direction](workstreams-and-direction.md) states:
  - *fixing*, *clearing*, *refactoring*, *documenting* and *watching* maintain. *Refactoring* brings a component to its declared standard. *Documenting* makes a working component usable by a reader new to it, without adding to what it can do. The documentation of a new component belongs to the task that develops it;
  - three activities are added. *Recalling* retains a competence and maintains. *Reconnecting* keeps a contact of the network active and maintains. *Discovering* identifies the needs of the parties served or the open problems of a field, and improves.
  - the other activities improve, among them *training*, *surveying* and *corresponding*.

## Constraints that decide the vocabulary

- **An activity is defined by a precise signature.** A verb whose signature does not fix the type that it produces names several activities.
- **A conventional term keeps its definition,** as the rule of terms of the [alignment with the time-management course](time-management-alignment.md) requires.
- **Each term of the vocabulary names one object of `horai`.** When a verb already names a procedure of `horai`, such as *selecting*, the verb names no other activity.

## Options weighed

- ***Networking* restored as an activity, for the upkeep of contacts.** Rejected: *reconnecting*, a variant of *corresponding* with a stated signature, holds that upkeep, and *networking* still has no signature.
- ***Discovering* consuming the existing types and a new type of interview notes.** Rejected by the author in favour of one type of sources on the parties served or on the field.
- **Coding as one activity.** Rejected by the author: its signature fixes no type produced, since it names both the writing of code and the run of a simulation.
- **Corresponding as message received → reply.** Rejected by the author: the signature would fix one direction of the exchange.
- ***Scoping*, *outlining* or *structuring* for decomposing.** Rejected: *outlining* names the writing of the outline of an article, a step of four deliverable types, and the other two collide in the same way.
- ***Choosing* for deciding.** Rejected by the author in favor of *deciding*.
- ***Selecting* or *assessing* for deciding, and *reviewing* for evaluating.** Rejected: *selecting* names the selection of tasks, and *reviewing* names the review of a period.
- **"Assessment sheets" as the output of grading.** Rejected: the term would bring "assess" into the vocabulary beside *evaluating*.
- **Grading as a verb apart from evaluating.** Rejected: a filter on evaluation would then miss the evaluation of copies.

## Consequences

- The default domain profile, shipped with `horai` as the decision on [settings, profiles and records](settings-and-profiles.md) states, declares this vocabulary with the signatures, the complexities and the directions.
- The research profile restates its vocabulary of activities with signatures.
- The fields of a task that an activity calls for, such as the fields of a decision, follow the decision on [answers, decisions and outputs](answers-decisions-and-outputs.md).
- The research profile links to the seven signatures above, in place of its proposals.
- The decision on [milestones and roadmaps](milestones-and-roadmaps.md) replaces the criterion of a milestone by `acceptance_criteria`, and so amends this decision in place.
