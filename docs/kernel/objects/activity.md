---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Activity
  - Signature of an activity
  - Effect of a task
  - Register of debt
  - Fault
  - Weakness
  - Debt
  - Trigger of a maintaining task
  - Workaround
  - Workstream
---
# Activity

> [!QUESTION] Goal: which verb types a task, and how does the relation of the task to the capacity of the agent follow from recorded facts?

## Verb and signature

An **activity** is a verb applied to an output type, such as *fixing* code or *plotting* figures: the type of a task, in the sense of [IDEF0](../../references/idef0.md) and of [activity-based costing](../../references/activity-based-costing.md). A task states its activity at the latest once it is committed, as the decision on [tracking and planning](../../adr/tracking-and-planning.md#^activity) states, and no work package gives a default. The rules are stated in the decision on [roles, outputs and activities](../../adr/roles-outputs-and-activities.md). ^activity

- **Signature.** The domain profile declares each activity by its signature: the output types consumed, each with its use, and the output type produced. The signature is written `signature: {consumed: [{type, use}], produced: <type>}`, such as *plotting*: results, data → figures. When the signature of an activity does not fix the type produced, the activity is too coarse, and is split until its signature fixes that type. ^signature
- **Complexity.** The domain profile declares the `complexity` of each activity, `low`, `medium` or `high`, and a task may override it.
- **Groups of fields.** The kernel defines groups of fields, as the decision on [answers, decisions and outputs](../../adr/answers-decisions-and-outputs.md) states, and the domain profile may bind groups to an activity in `field_groups`, such as `[decision]`. The schema of a task admits every group defined by `horai` on a task of any activity, as the rule on the [groups of fields of an activity](../../adr/tracking-and-planning.md#^activity-groups) states. The check of `planning` tests that each group of a task matches the activity of that task.
- **Vocabulary.** A domain profile declares its activities under `activities`. `horai` ships a default domain profile, and a plan may declare further activities or override declared ones. An activity named for one use of another states `variant_of`, such as `variant_of: evaluating` for *grading*. The activities of the default profile, with their signatures and their complexities, are ratified in the decision on the [vocabulary of activities](../../adr/activity-vocabulary.md).

## Effect

When a task states its activity, and when its [target output](output.md#^target-output) is a deliverable or an asset, the task has one **effect** on the standard of that output: the task either maintains or improves. The task **maintains** when it retains an existing output at a standard that the output meets or was declared to meet, or restores the output to that standard. The task **improves** when it creates an output or adds to its standard. The rules are stated in the decision on [workstreams and effect](../../adr/workstreams-and-effect.md). The word "direction" names only the sense of an [indicator](role-and-aim.md#^indicator), to raise or to lower. ^effect

- **One effect per activity.** The domain profile states the effect of each activity in its field `effect`, formerly `direction`, and every task of the activity takes that effect. No task states an effect of its own. When the effect of an activity would vary, the activity is split into two activities.
- **Default effects.** The default domain profile gives the effects below:
  - *fixing*, *clearing*, *refactoring*, *documenting*, *watching*, *recalling* and *reconnecting* maintain;
  - the other activities improve, among them *training*, *surveying*, *corresponding* and *discovering*.

  The decision on the [vocabulary of activities](../../adr/activity-vocabulary.md) states these effects, with the signature and the complexity of each activity, *recalling*, *reconnecting* and *discovering* included.
- **Refactoring and documenting.** *Refactoring* brings a component to its declared standard. *Documenting* makes a working component usable by a reader new to it, and does not add to its capabilities. The documentation of a new component belongs to the task that develops the component.
- **Standard of an asset.** On an asset, the effect is read against the levels declared by the [standard](role-and-aim.md#^standard) of the asset.
- **Completed deliverable.** A deliverable receives maintaining work once completed. An erratum to a published article and a fix to a released framework restore an output already handed over.
- **Check.** `check` reports a task that maintains and states an output to create in its field `creates`, rather than an existing output in its field `output`.

No work package states an effect. One release of a library may mix fixes and features, so the effect is read on each task, through its activity.

## Fault and weakness

The **nature** of an issue of an output is decided by one test: whether the output fails its standard now. The standard of an output includes its implied function, that the output performs its uses as delivered, besides its declared indicators. The European standard EN 13306 admits a required function that is expressed or implied, as the note on [types of maintenance](../../references/maintenance-types.md) states. The rules are stated in the decision on [workstreams and effect](../../adr/workstreams-and-effect.md). ^fault-and-weakness

- **Fault.** A fault makes the output fail its standard now, such as a defect that breaks a use, an error in a published article or an indicator below its level. A fault is entered as a *fixing* task. The task is served at once when the fault blocks work, and deferred otherwise.
- **Weakness.** A weakness leaves the output within its standard, but raises the future cost of the work or the risk of a failure. Examples are a fragile module, a cluttered directory tree and an alert crossed. A weakness is an entry of the **register of debt**. Each entry is a [loose task](work-hierarchy.md#^loose-tasks), which may name the deliverable, the endeavor record or the asset whose weakness it records. The register holds such entries for every deliverable and every asset.
- **From weakness to fault.** An entry leaves the register when its weakness causes a failure, and becomes a *fixing* task.
- **Workaround.** A *fixing* task closed by a workaround restores the use while the cause of the fault remains. Such a task writes an entry of the register of debt for that cause.

The work on the entries of the register is planned maintaining work, done in the time reserved for it, such as a [floor on maintaining work](bucket.md#^maintenance-band) or a [cool-down](cycle.md#^cool-down).

## Arrival of an issue

A maintaining task states its `trigger`, the event by which its issue became known: ^trigger

- `schedule`, a recurrence;
- `condition`, an [alert](role-and-aim.md#^alert) crossed;
- `debt`, an entry of the register of debt;
- `fault`, a fault found by use or by inspection, or a level breached.

The trigger decides who creates the task: the rule of recurrence, the planning that reads the log of indicators, or the agent who finds the issue.

Preventive maintenance, done before a failure, and corrective maintenance, done after it, are labels of the report only. The report derives them from the trigger of the task and from whether its issue is a fault or a weakness. No rule of allocation reads them.

## Workstream

The **workstream** of a task states the relation of its work to the capacity of the agent. The workstream is read from the output class of the target output of the task and from the effect of the task. Therefore, one activity falls in several workstreams: *developing* code for a deliverable of a role is production, and *developing* a tool kept by the agent is capability building. ^workstream

| Target output | improves | maintains |
| --- | --- | --- |
| a deliverable | production | maintenance |
| an asset | capability building | maintenance |
| a management output | overhead | overhead |

A task without a target output has the workstream **none**. The effect of a task comes from its activity. Therefore, the workstream of a task without an activity is also *none*, unless the task belongs to the overhead, as the decision on [tracking and planning](../../adr/tracking-and-planning.md) states.

- **Partition.** Each task falls in exactly one workstream. Therefore, the hours of the workstreams sum to every hour logged on tasks.
- **Learning.** *Training* builds a [competence of the agent](output.md#^competence), an asset of the type `domain-competence`, so training is capability building. *Recalling* retains that competence, so recalling is maintenance. `horai` plans and budgets learning without stating how learning is done or judged.
- **Report, not allocation.** The week planning reports the hours of each workstream as a view, and no bucket attaches to a workstream. The buckets divide the time along the target output and bound it along the effect, as the note on [buckets](bucket.md#^sides) states.
- **Departure from the references.** In project management, a workstream is a line of work within one project. In `horai`, a workstream is a category read from the output class and the effect, across every deliverable and asset.
