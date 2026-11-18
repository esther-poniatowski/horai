---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Output
  - Output class
  - Final output
  - Graph of production
  - Use of an output
  - Intermediate output
  - Process asset
  - Capability
  - Management output
---
# Output

> [!QUESTION] Goal: into which class does each output fall, so that the hours of every task are charged to one final output?

The rules of this note are stated in the decision on [roles, outputs and activities](../../adr/roles-outputs-and-activities.md).

## Graph of production

The [activities](activity.md) and their outputs form a bipartite **graph of production**. At its entry, the activities consume external resources. At its end, they yield the deliverables. Between the two, they produce outputs used by other activities. The graph may hold cycles, such as a draft revised after a review. ^graph-of-production

- **Instance, type and class.** An output is an instance. Its output type is the type stated in the signatures of the activities, and its output class is its category below. The acts follow the same scheme: a task, an activity and a task class, as the decision on [explicit names](../../adr/explicit-names.md) tabulates.
- **Grain of the types.** The domain profile declares the output types under `output_types`, at the grain needed to state the signatures, not at the grain of each file. The domain profile also proposes predefined types of asset, grouped by output class: types of capability, such as tools, and types of process asset, such as templates.
- **A type carries no class.** A type such as code has instances under deliverables and under assets. A type may list the output classes admitted by its instances, in `output_classes`, as the types of management output admit only their own.

## Output class

The **output class** of an output is one of six categories. ^output-class

| Output class | Final output | Definition | Examples |
| --- | --- | --- | --- |
| deliverable | yes | an output yielded to an external party, one instance of an [aim](role-and-aim.md#^aim) | an article, a course |
| intermediate output | no | an output produced for one deliverable and charged to it, for any use on the edges; it may be shipped with the deliverable | the data of a simulation, a figure, a style written for one article, the code of the simulation of that article |
| process asset | yes | an output declared by the agent as independent of any deliverable, typically governing an activity | a template, a grading scale, a criterion |
| capability | yes | an output declared by the agent as independent of any deliverable, typically performing an activity | a tool, a platform, a competence, the network of contacts |
| management output | yes | an output charged to the [overhead](work-hierarchy.md#^levels) | a plan of a period, a review of a period, the settings |
| external resource | no | an input consumed but not produced by the agent | the literature, data and code of others |

The process asset and the capability are the two classes of **asset**.

## Final output

A **final output** is an output not embedded in another output: a deliverable, an asset or a management output. The final output of a task is read from its parent, as the decision on [task classes and direction](../../adr/task-classes-and-direction.md) states. ^final-output

- A task of a work package that names a deliverable or an asset takes that final output. The rule holds even when the task produces another output, such as a figure.
- A task of a work package that names the overhead takes the output of its work package, and a loose task that names the overhead takes its own output. Both outputs are management outputs.
- A loose task without a parent has no final output, and neither has a task of a work package without a parent.

The output class of the final output decides the [task class](activity.md#^task-class) of the task.

## Test of membership

The agent declares an output independent of any deliverable by naming it as the parent of its work package. Therefore, the parent is the test of the output class, and the number of consumers is not. ^test-of-membership

- A script or a template used by several deliverables is an intermediate output, unless the agent declares it as an asset.
- A tool built for the role of administrator is a deliverable of that role.
- Once the agent names a tool built for its own use as the parent of its work package, the tool is an asset.

The charge of an output reused across deliverables or shared between roles is stated in the [hierarchy of charging](work-hierarchy.md#^charging).

## Use of an output

Each edge of the graph states how the consuming activity uses the output: as an input, a control or a mechanism, in the sense of [IDEF0](../../references/idef0.md). The use belongs to the edge, so one output may be the input of one activity and the mechanism of another. The use does not decide the output class. ^use

## Open questions

- The output class of an output embedded in an asset remains open. A figure of the documentation of a library, for example, serves no deliverable, and the agent does not declare it as an asset.
- The rules read on the graph remain open, such as the activities that reach no deliverable and the reuse of each capability.
