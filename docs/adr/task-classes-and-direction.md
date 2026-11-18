---
tags:
  - decision
status: accepted
created: 2026-11-17
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Task class
  - Direction of a task
---
# Task classes and direction

> [!QUESTION] Goal: how does the relation of a task to the capacity of the agent follow from recorded facts, so that maintenance and capability building can each receive time?

The first statement of the [graph of production](roles-outputs-and-activities.md) named an activity class and read it from the output that a task produces. One activity then fell in two classes: fixing the script of an article is production, and fixing a library is maintenance. The direction that separates maintenance from capability building was first declared on each verb. However, documenting and refactoring each restore or improve, depending on the output, and one release of a library mixes fixes and features.

## Decision

- **Final output of a task.** The final output of a task is read from its parent:
  - for a task of a work package that names a deliverable or an asset, it is that deliverable or that asset;
  - for a task of a work package that names the overhead, it is the output of the work package, a management output;
  - for a loose task that names the overhead, it is the output of the task, a management output.

  A task inside a work package takes the final output of its work package, even when the task produces another output, such as a figure. A loose task that names no parent, and every task of a work package that names no parent, has no final output.
- **Task class.** The task class of a task states the relation of its work to capacity, and is read from the output class of its final output:
  - a deliverable makes the task **production**;
  - an asset makes the task **maintenance** when the task restores, and **capability building** when it improves;
  - a management output makes the task **overhead**;
  - a task without a final output has the task class **none**.

  Each task therefore falls in exactly one task class, and the sums of the task classes cover every hour logged on tasks.
- **Direction.** A task whose final output is an asset restores or improves:
  - the task **restores** when it brings an existing output back to a standard that the output met or was declared to meet;
  - the task **improves** when it creates an output or adds to its standard.

  The domain profile gives each activity a default direction, and a task may state `direction: restores` or `direction: improves` to override it. The defaults of the default profile are stated by the decision on the [vocabulary of activities](activity-vocabulary.md). The check reports a task that restores and names, in its `output`, a placeholder rather than an existing output.
- **Learning.** Training builds the competence of the agent, a capability declared as an asset, and is therefore capability building. `horai` plans and budgets learning without stating how learning is done or judged.

## Constraints that decide the design

- **A task class has a test read on recorded facts.** The parent of a work package and the direction of a task are recorded, whereas the effect of the work is not.
- **The same verb serves different final outputs.** One activity has instances under deliverables and under assets, so the task class belongs to the task and not to its activity.
- **A work package mixes changes.** A release of a library may include fixes and features, as Semantic Versioning admits that a minor release "MAY include patch level changes", so the direction belongs to the task.

## Options weighed

- **The class read from the output that the task produces.** Rejected: the figures of an article and the figures of the documentation of a library have one type and two classes.
- **"Activity class" as the name.** Rejected: an activity has no single class, so the name would state a false property of the activity.
- **"Governance and support" for the fourth category.** Rejected by the author: the category names the same work as the overhead, so one term names both.
- **The overhead defined by its content: planning, evaluating and enabling the work.** Rejected: the planning of one deliverable is production, and the other task classes are read on the final output.
- **The direction on each verb only.** Rejected: documenting and refactoring each restore or improve, depending on the output.
- **The direction on the work package.** Rejected: a work package is a milestone built by many tasks, whose changes may mix fixes and features.
- **The names of IT finance: run the business, keep the lights on, change the business.** Rejected: they fit the work of a business, "keep the lights on" is figurative, and the convention has no term for governance.
- **"Capital expenditure" and "core operations".** Rejected: the first names money spent and capitalized, and the second collides with the minimal core of `horai`.
- **Membership by the delay of payoff.** Rejected: the delay is not recorded on a task.

## Consequences

- The inner side of the [capacity allocation](buckets-and-capacity-allocation.md) bounds maintenance and capability building as sets of tasks filtered by their task class.
- The schema of a task admits the field `direction`, and the domain profile states the default direction of each activity.
- The weekly review reports the hours of each task class as a view.
- The names follow the decision on [explicit names](explicit-names.md): the task class and the class of service are always written in full.
