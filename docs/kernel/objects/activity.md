---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Activity
  - Signature of an activity
  - Direction of a task
  - Task class
---
# Activity

> [!QUESTION] Goal: which verb types a task, and how does the relation of the task to the capacity of the agent follow from recorded facts?

## Verb and signature

An **activity** is a verb applied to an output type, such as *fixing* code or *plotting* figures: the type of a task, in the sense of [IDEF0](../../references/idef0.md) and of [activity-based costing](../../references/activity-based-costing.md). Each task states its activity, and no work package gives a default. The rules are stated in the decision on [roles, outputs and activities](../../adr/roles-outputs-and-activities.md). ^activity

- **Signature.** The domain profile declares each activity by its signature: the output types consumed, each with its use, and the output type produced. The signature is written `signature: {consumed: [{type, use}], produced: <type>}`, such as *plotting*: results, data → figures. When the signature of an activity does not fix the type produced, the activity is too coarse, and is split until its signature fixes that type. ^signature
- **Complexity.** The domain profile declares the `complexity` of each activity, `low`, `medium` or `high`, and a task may override it.
- **Groups of fields.** The domain profile may bind groups of fields to an activity in `field_groups`, such as `[decision]`. The tasks of that activity admit the fields of the group, as the decision on [answers, decisions and outputs](../../adr/answers-decisions-and-outputs.md) states.
- **Vocabulary.** A domain profile declares its activities under `activities`. `horai` ships a default domain profile, and a plan may declare further activities or override declared ones. An activity named for one use of another states `variant_of`, such as `variant_of: evaluating` for *grading*. The activities of the default profile, with their signatures and their complexities, are ratified in the decision on the [vocabulary of activities](../../adr/activity-vocabulary.md).

## Direction

A task whose final output is an asset either restores or improves. The task **restores** when it brings an existing output back to a standard that the output met or was declared to meet. The task **improves** when it creates an output or adds to its standard. ^direction

- **Default and recorded direction.** The domain profile gives each activity a default direction, `default_direction`, and a task may state `direction: restores` or `direction: improves` to override it. In the default domain profile, *fixing* and *clearing* restore, and *refactoring* restores up to the declared standard of the component and improves beyond it. *Documenting* restores when it brings an existing component to its standard, and the other activities improve.
- **Check.** `check` reports a task that restores and names, in its `output`, a placeholder rather than an existing output.

The direction belongs to the task, and not to its activity or its work package. One release of a library may mix fixes and features, as the decision on [task classes and direction](../../adr/task-classes-and-direction.md) states.

## Task class

The **task class** of a task states the relation of its work to the capacity of the agent. The task class is read from the output class of the [final output](output.md#^final-output) of the task, and not from its activity. Fixing the script of an article and fixing a library share one activity, and differ in task class. ^task-class

| Final output | Task class |
| --- | --- |
| a deliverable | production |
| an asset, when the task restores | maintenance |
| an asset, when the task improves | capability building |
| a management output | overhead |
| none | none |

Each task falls in exactly one task class. Therefore, the hours of the task classes sum to every hour logged on tasks. Training builds the competence of the agent, a capability, so the task class of training is capability building. The week planning reports the hours of each task class. The buckets of the inner side bound maintenance and capability building by filtering the tasks on their task class, as the note on [buckets](bucket.md#^sides) states.
