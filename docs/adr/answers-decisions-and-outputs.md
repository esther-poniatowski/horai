---
tags:
  - decision
status: accepted
created: 2026-11-15
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Field groups
  - Output of a task
  - Question tasks
  - Output of a work package
  - Exploration
  - Main task of a day
---
# Answers, decisions and outputs

> [!QUESTION] Goal: how does a task state its output, and a work package its result, so that each task offers only the fields that its activity and its form call for?

Within a work package, some tasks deliver no part of its result but an answer or a decision about it, such as a question met while fitting a model or the choice of a venue. A task could only state an action, and only an item of an exploration could hold a question, which required a deliverable. The field `title` of a milestone named a heading rather than the result aimed at, and the main task of a day was called its main objective. A later review found that the kind of a task, selected by its field `produces`, repeated the activity of a decision, and stated an output for some tasks only.

> [!WARNING] Partly replaced
> The decision on [milestones and roadmaps](milestones-and-roadmaps.md) retires the exploration as an object of its own: a work package states an output or a question.

## Decision

- **Generic task.** Every task follows one schema: it states its `action` and, at the latest once it is committed, its [activity](roles-outputs-and-activities.md). The field `produces` is retired.
- **Output of a task.** A task may state its `output`, a logical target that names an existing output, or `creates: {type, name}` for an output to create, which may take an `id`, by the rule on the [intermediate output](tracking-and-planning.md#^intermediate-output). Without `output` and `creates`, the task names no output instance, and the type of its output follows from its activity. A task or a work package that depends on an output names it by a logical target in `depends_on`. The note that holds an answer or a decision, such as a file of the folder `_decisions/` of the domain, is the output of its task.
- **Groups of fields.** The kernel defines groups of fields, and the domain profile binds a group to an activity, whose tasks then admit the fields of the group beside the generic fields. The group of a decision, `options`, the option `chosen` and its `rationale`, is bound to *deciding*. The default domain profile holds the bindings, and a plan may add or override them, as the decision on [settings, profiles and records](settings-and-profiles.md) states.
- **Question.** A task may state its `question` in place of its `action`, one interrogative sentence ending with a question mark, and then admits its `answer`. A question task does not recur. The question does not follow from an activity, since a question may be answered by deriving, simulating or surveying.
- **Time box of a question.** The budget of a task that answers a question is its time box: once the time spent on the task reaches the budget, the selection holds the task, until the agent renews the budget or closes the task.
- **Output of a work package.** A work package states its `output`, the result that it delivers, named as a noun phrase or a state.
- **Exploration.** A work package that states a `question` in place of its `output` is an exploration, and its budget is an appetite. The question takes the interrogative form of a question task. A question answered by one action is a question task, and a question that needs several tasks is an exploration.
- **Main task of a day.** The task that the daily planning marks first is the main task of the day.
- **Messages.** A value that matches no alternative is reported by the violations of the alternative that it comes closest to, each unexpected key counting as one.

## Constraints that decide the formats

- **A field is read by a rule, and a form offers only what its record admits.** The activity and the form of a task decide its fields and, for a question, the time box that the selection reads.
- **Every activity produces an output.** The [graph of production](roles-outputs-and-activities.md) admits no activity without an output.
- **A decision is recorded once.** A decision recorded in a file of `_decisions/` is not restated on the task, so the fields of the decision remain optional.
- **An output is a node of the graph of production.** The result of a work package is the output that it produces, in the sense of the decision on [roles, outputs and activities](roles-outputs-and-activities.md), whereas an [aim](aims-and-targets.md) is a deliverable type bound to a role.

## Options weighed

- **Sections per form of task or of item in a store.** Rejected by the author: a section for the questions would call for sections for the decisions, the audits and other kinds.
- **The field `produces`, selecting three kinds of task.** Rejected by the author: the kind of a decision repeats the activity *deciding*, and every task produces an output, whereas the field stated one for the answers and the decisions only.
- **A kind `verdict` for audits.** Rejected by the author: a verdict is the output of an *evaluating* task, and the review of a delegated output is held by the request of its task.
- **The labels `title`, `goal` or `objective` for the result of a work package.** Rejected: a title names a heading, and a goal or an objective names an aim, which the output serves.
- **A question item beside the work package.** Rejected: an exploration differs from a work package only by the form of its result and of its budget.
- **"Spike" for the exploration.** Rejected: a spike reduces the risk of a result already named, whereas an exploration comes before its result is named.

## Consequences

- The schema of a task is the generic schema, with the question as an alternative to the action. The schema lists every group of fields that `horai` defines for an activity, each optional. The check of `planning` tests that a group matches the activity of its task. A work package states its output or, as an exploration, its question.
- In the first release, the form of a task in Ekphrasis offers every group of fields. A form restricted by the activity waits for `planning`, as the rule on [groups of fields of an activity](tracking-and-planning.md#^activity-groups) states.
- The decision on [tracking and planning](tracking-and-planning.md) amends this decision in place: a task may omit its activity until it is committed. Since 2026-12-29, the schema of a task also lists every [group of fields of an activity](tracking-and-planning.md#^activity-groups).
- The selection reads the time box of a question; the error messages of the loader follow the closest alternative.
- The command `stages` writes the output of the work package of a stage.
- This decision renames the main objective of a day, of the decision on [keyed records, groups of fields and requests](keyed-records-groups-and-requests.md), the main task.
