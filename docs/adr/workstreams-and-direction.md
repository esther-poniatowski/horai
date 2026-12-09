---
tags:
  - decision
status: accepted
created: 2026-11-17
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Workstreams and direction
  - Workstream
  - Task class
  - Direction of a task
  - Effect of a task
---
# Workstreams and direction

> [!QUESTION] Goal: how does the relation of a task to the capacity of the agent follow from recorded facts, so that maintenance and capability building can each receive time?

The first statement of the [graph of production](roles-outputs-and-activities.md) named an activity class and read it from the output produced by a task. Consequently, one activity fell in two classes: fixing the script of an article is production, and fixing a library is maintenance. The direction that separates maintenance from capability building was first declared on each verb. However, documenting and refactoring each restore or improve, depending on the output. Moreover, one release of a library mixes fixes and features. A later review found two further defects. First, the direction was read only on assets, so fixing a released framework counted as production. Second, the name "task class" suggested a classification of the acts parallel to the output class, whereas the category is derived from the target output and the direction.

## Decision

- **Target output of a task.** The [target output](outputs-and-capital.md) of a task is read from its parent:
  - for a task of a work package that names a deliverable or an asset, it is that deliverable or that asset;
  - for a task of a work package that names an endeavor on a standing output, it is the output named by that endeavor in `serves`, as the decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) states;
  - for a task of a work package that names the overhead, it is the output of the work package, a management output;
  - for a loose task that names the overhead, it is the output of the task, a management output.
  - for a loose task that names a deliverable, an endeavor on a standing output or an asset, such as an entry of the register of debt, it is that deliverable, the standing output named by that endeavor, or that asset.

  A task inside a work package takes the target output of its work package, even when the task produces another output, such as a figure. When a loose task names no parent, or when the work package of a task names no parent, the task has no target output.
- **Effect.** Every task whose target output is a deliverable or an asset has one effect on the standard of that output, stated by the field `effect` of its activity, `maintains` or `improves`:
  - the task **maintains** when it retains an existing output at a standard met by the output or declared for it, or restores the output to that standard. Likewise, maintenance retains or restores an item in the note on [types of maintenance](../references/maintenance-types.md);
  - the task **improves** when it creates an output or adds to its standard.

  The domain profile gives each activity one effect, and a task takes the effect of its activity: no task states an effect of its own. When the effect of an activity would vary, the activity is split into two activities, as the decision on the [vocabulary of activities](activity-vocabulary.md) states. The check reports a task that maintains and names, in its `output`, a placeholder rather than an existing output. The standard of an asset is stated by the decision on [aims, criteria and thresholds](aims-criteria-and-thresholds.md). The field was named `direction` until 2026-11-21; "direction" now names only the sense of an indicator, to raise or to lower.
- **Nature of an issue.** One test separates a fault from a weakness: whether the output fails its standard now. The standard of an output includes its implied function, that the output performs its uses as delivered, besides its declared indicators, as EN 13306 admits a required function that is expressed or implied, in the note on [types of maintenance](../references/maintenance-types.md).
  - A **fault** makes the output fail its standard now, such as a defect that breaks a use, an error in a published article or an indicator below its level. A fault is entered as a *fixing* task, served at once when it blocks work and deferred otherwise.
  - A **weakness** leaves the output within its standard, but raises the future cost of the work or the risk of a failure, such as a fragile module, a cluttered directory tree or an alert crossed. A weakness is an entry of the **register of debt**, which holds entries for every deliverable and every asset. Each entry is a loose maintaining task that names its output as its parent; an alert crossed creates such an entry with the trigger `condition`, and a weakness noticed by the agent with the trigger `debt`.

  An entry leaves the register when its weakness causes a failure, and becomes a *fixing* task. A *fixing* task closed by a workaround, which restores the use while its cause remains, writes an entry of the register for that cause.
- **Arrival of an issue.** A maintaining task states its `trigger`, the event by which its issue became known:
  - `schedule`, a recurrence;
  - `condition`, an alert crossed;
  - `debt`, an entry of the register of debt;
  - `fault`, a fault found by use or by inspection, or a level breached.

  The trigger decides who creates the task: the rule of recurrence, the planning that reads the log of indicators, or the agent who finds the issue. Preventive maintenance, done before a failure, and corrective maintenance, done after it, are labels of the report, derived from the trigger and the nature of the issue.
- **Workstream.** The **workstream** of a task states the relation of its work to the capacity of the agent. The workstream is read from the output class of its target output and from its direction:
  - improving work on a deliverable is **production**;
  - maintaining work on a deliverable or on an asset is **maintenance**;
  - improving work on an asset is **capability building**;
  - work on a management output, in either direction, is **overhead**;
  - a task without a target output has the workstream **none**.

  Under these rules, each task falls in exactly one workstream, and the sums of the workstreams cover every hour logged on tasks.
- **Departure from the references.** In project management, a workstream is a line of related work within one project. `horai` uses the term to name the kind of work, regardless of the target output.
- **Learning.** Training builds the competence of the agent, an asset, so training is capability building. Recalling retains that competence, so recalling is maintenance. `horai` plans and budgets learning without stating how learning is done or judged.

## Constraints that decide the design

- **A workstream has a test read on recorded facts.** The parent of a work package and the activity of a task are recorded, and the activity fixes the effect, whereas the observed result of the work is not recorded.
- **The same verb serves different target outputs.** One activity has instances under deliverables and under assets, so the workstream belongs to the task and not to its activity.
- **A work package mixes changes.** A release of a library may include fixes and features, as Semantic Versioning admits that a minor release "MAY include patch level changes", so the direction belongs to the task.
- **A deliverable receives maintaining work after its completion.** An erratum to a published article and a fix to a released framework restore an output already handed over. Likewise, a defect of the Flow Framework restores a product, as the note on the [Flow Framework](../references/flow-framework.md) describes.

## Options weighed

- **The class read from the output produced by the task.** Rejected: the figures of an article and the figures of the documentation of a library have one type and two classes.
- **"Activity class" as the name.** Rejected: an activity has no single class, so the name would state a false property of the activity.
- **"Task class" as the name.** Replaced: the category is derived from the target output and the direction, and is no class of the acts beside the output class.
- **"Stream", redefined.** Rejected by the author in favour of "workstream". The stream had been retired because it mixed four attributes, and no test could decide those attributes. A derived category answers that reason, but a value stream names the line of one product.
- **"Area".** Rejected: the areas of Getting Things Done and of PARA correspond to the roles.
- **"Governance and support" for the fourth category.** Rejected by the author: the category names the same work as the overhead, so one term names both.
- **The overhead defined by its content: planning, evaluating and enabling the work.** Rejected: the planning of one deliverable is production, and the other workstreams are read on the target output.
- **A default direction per activity, overridden on a task.** Replaced by the author: *documenting* and *refactoring*, whose direction varied, each take one direction. The activities whose direction varied with the asset are split, so that one direction per verb suffices. The first statement of this decision rejected the direction on each verb only, because of the activities now split or assigned.
- **`direction` as the name of the field.** Replaced by the author: the word is vague for a naive reader, and names the sense of an indicator in the decision on [aims, criteria and thresholds](aims-criteria-and-thresholds.md).
- **`restores` as the value of the direction.** Replaced: preventive work retains a standard without restoring it, and would match neither value.
- **Refactoring as perfective maintenance, in the sense of ISO/IEC 14764.** Departed from: that standard classes the improvement of maintainability among the enhancements, whereas `horai` reads refactoring against the declared standard of the component. Refactoring maintains that standard.
- **The direction on the work package.** Rejected: a work package reaches a milestone through many tasks, whose changes may mix fixes and features.
- **The direction on assets only.** Rejected: maintaining work on a released deliverable would count as production.
- **The names of IT finance: run the business, keep the lights on, change the business.** Rejected: they fit the work of a business, "keep the lights on" is figurative, and the convention has no term for governance.
- **"Capital expenditure" and "core operations".** Rejected: the first names money spent and capitalized, and the second collides with the minimal core of `horai`.
- **Membership by the delay of payoff.** Rejected: the delay is not recorded on a task.

## Consequences

- This decision is amended in place, with three changes:
  - the task class is renamed workstream;
  - the direction is read on every deliverable and asset;
  - the target output is named in place of the final output.
- The decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) amends this decision in place: the target output of a task of an endeavor that names a standing output.
- The workstreams are the cells of the grid of the [allocation by target output and direction](allocation-by-target-output-and-direction.md). In that grid, the outer side divides the time along the target output, and the inner side bounds it along the direction.
- The schema of a task no longer admits the field `direction`, and the domain profile states the direction of each activity.
- The week planning reports the hours of each workstream as a view.
- The names follow the decision on [explicit names](explicit-names.md): the workstream and the class of service are always written in full.
- This decision is amended in place on 2026-11-21: the field `direction` is renamed `effect`, in the domain profile and in the buckets of the inner side.
