---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Output
  - Output class
  - Target output
  - Graph of production
  - Use of an output
  - Intermediate output
  - Asset
  - Management output
  - Nature of an output
  - Capital
  - Investment
  - Knowledge of a field
  - Ensemble of assets
  - Tool suite
---
# Output

> [!QUESTION] Goal: into which class does each output fall, so that the hours of every task are charged to one target output?

An **output** is an artifact or an attainment produced by the work, with a standard that can be checked. An article and a tool are artifacts. An attainment is a level reached by a holder, such as the agent, a system or a relationship, and measured by indicators. A competence, a network of contacts and the visibility of the agent are attainments. The rules of this note are stated in the decisions on [roles, outputs and activities](../../adr/roles-outputs-and-activities.md) and on [outputs, capital and investments](../../adr/outputs-capital-and-investments.md). ^output

## Graph of production

The [activities](activity.md) and their outputs form a bipartite **graph of production**. At its entry, the activities consume external resources. At its end, they yield the deliverables. Between the two, they produce outputs used by other activities. The graph may hold cycles, such as a draft revised after a review. ^graph-of-production

- **Instance, type and class.** An output is an instance. Its output type is the type stated in the signatures of the activities, and its output class is its category below. The acts have an instance and a type, the task and the activity, and no class. The [workstream](activity.md#^workstream) of a task is derived from its target output and its direction, as the decision on [explicit names](../../adr/explicit-names.md) tabulates.
- **Grain of the types.** The domain profile declares the output types under `output_types`, at the grain needed to state the signatures, not at the grain of each file. The domain profile also proposes predefined types of asset, grouped by nature, artifact or attainment, as stated below.
- **A type carries no class.** A type such as code has instances under deliverables and under assets. A type may list the output classes admitted by its instances, in `output_classes`, as the types of management output admit only their own.

## Use of an output

Each edge of the graph states how the consuming activity uses the output: as an input, a control or a mechanism, in the sense of [IDEF0](../../references/idef0.md). The use belongs to the edge, so one output may be the input of one activity and the mechanism of another. The use does not decide the output class. ^use

## Output class

The **output class** of an output is one of five categories. ^output-class

| Output class | [Target output](#^target-output) | Definition | Examples |
| --- | --- | --- | --- |
| deliverable | yes | an output yielded to a party under a role, one instance of an [aim](role-and-aim.md#^aim) | an article, a course, a released framework |
| intermediate output | no | an output used only inside another output, and charged to that output; it may be shipped with that output | the data of a simulation, a figure of an article, a figure of the documentation of a library |
| asset | yes | an output kept by the agent to serve its future work | a tool, a template, a grading scale, a competence, the network of contacts |
| management output | yes | an output charged to the [overhead](work-hierarchy.md#^levels) | a plan of a period, a review of a period, the settings |
| external resource | no | an input consumed but not produced by the agent | the literature, data and code of others |

The classes process asset and capability are retired, since no rule reads a difference between them. Therefore, a tool, a template, a competence and the network of contacts are all assets.

## Tests of class

The class of an output is decided by three tests, applied in order. ^tests-of-class

1. **Embedded.** An output used only inside another output, and charged to it, is an intermediate output, whatever the class of that other output. Therefore, the figure of the documentation of a library is an intermediate output of the library.
2. **Purpose.** An output yielded to a party that evaluates a role is a deliverable. An output kept for the future work of the agent is an asset. An output charged to the overhead is a management output.
3. **Standard.** Every asset states a [standard](role-and-aim.md#^standard), and work on the asset maintains or raises that standard.

Each test reads a recorded fact: the parent of a work package, the party that receives an output, or the standard of an asset. The agent declares an asset by naming it as the parent of its work package. The number of consumers of an output does not decide its class. ^test-of-membership

- A script or a template used inside several deliverables is an intermediate output, charged as the hierarchy of charging states, unless the agent declares it as an asset.
- A tool built for the role of administrator is a deliverable of that role.
- A tool built for the use of the agent is an asset once the agent names it as the parent of its work package.

The charge of an output reused across deliverables or shared between roles is stated in the [hierarchy of charging](work-hierarchy.md#^charging).

## Target output

A **target output** is an output not embedded in another output: a deliverable, an asset or a management output. The target output of a task is the output to which its hours are charged. That output is read from the parent of the task, as the decision on [workstreams and direction](../../adr/workstreams-and-direction.md) states. ^target-output

- A task of a work package that names a deliverable or an asset takes that target output. The rule holds even when the task produces another output, such as a figure.
- A task of a work package that names the overhead takes the output of its work package, and a loose task that names the overhead takes its own output. Both outputs are management outputs.
- A loose task may name a deliverable, an investment or an asset, such as an entry of the register of debt. In that case, its target output is that deliverable, the asset of that investment, or that asset.
- A loose task without a parent, and a task of a work package without a parent, have no target output.

## Nature

The purpose and the nature of an output are two independent axes. The purpose is the output class. The nature is `artifact` or `attainment`, stated by the output type in its field `nature`. ^nature

| Purpose \ nature | artifact | attainment |
| --- | --- | --- |
| deliverable, imposed by a role | an article, a course, a released framework | a migrated platform, a level of security required of an administrator |
| asset, kept for the future work of the agent | a tool for the use of the agent, a template, notes on the literature | a competence, a network of contacts, the visibility of the agent |

- **The purpose decides the charge,** the [side of the allocation](bucket.md#^sides) and the workstream.
- **The nature decides how a criterion is checked.** An artifact is checked by inspection, possibly by the acceptance of a party. An attainment is checked by [indicators](role-and-aim.md#^indicator).
- **An artifact completes, and an attainment does not.** Once completed, an artifact receives only maintaining work. An attainment has no completion.

## Capital

The **capital** of the agent is the stock of its assets, and an asset is one item of that stock. An asset stays with the agent, so its level can be read at any date. A deliverable leaves the agent when it is handed over, so deliverables are counted over a period. The record of an asset is `plan/assets/<id>.yml`, and every asset states its [standard](role-and-aim.md#^standard) there. The term covers tools and competence alike, as the [intellectual capital](../../references/intellectual-capital.md) of an organization covers its structural capital and its human capital. ^capital

## Investment

An **investment** is a bounded effort on one asset. An investment creates its asset when the asset is an artifact, such as a first version of a tool. An investment raises its asset when the asset is an attainment, such as a new domain of competence. ^investment

- **Record.** An investment is a plan record, `plan/investments/<id>.yml`, of type `horai:investment@1`. The record states its `title`, its `asset`, its `acceptance_criteria`, its `milestones` and its `events`.
- **Endeavor.** An investment is an [endeavor](milestone.md#^endeavor), committed like a deliverable. The commitment, the cap, the roadmap and the events of an endeavor apply to it.
- **Charge.** A work package of an investment names the investment in `serves`, as a work package of a deliverable names the deliverable. Its hours are charged to the asset of the investment, by the [chains of charging](work-hierarchy.md#^chains).

## Ensemble of assets

Some work serves a standard that belongs to several assets together, such as the modularity of the interactions between tools. That work is charged to an asset that represents their **ensemble**, such as the `tool-suite` of the agent. The tools remain assets of their own, since each serves work on its own. A task is charged whole to one target output, and its hours are never divided. The rule is stated in the decision on [outputs, capital and investments](../../adr/outputs-capital-and-investments.md). ^ensemble

## Knowledge of a field

Two assets of the nature attainment hold the knowledge of the agent about its field. ^knowledge-of-a-field

- **Knowledge of the state of the art.** This asset holds the latest results, methods and tools of the field. *Watching* maintains it, and *surveying* a new area improves it.
- **Knowledge of needs and open problems.** This asset holds the needs of the parties served, or the open problems of a field that the deliverables of a role could address. *Discovering* improves it. The findings of *discovering* feed the [ideas file](work-hierarchy.md#^ideas-file). The candidate deliverables wait for their commitment in the ideas file.

The published works of others remain external resources. One bucket of the outer side may hold both assets.

## Release of an asset

When the agent hands an asset to a party, such as a tool released as a framework, the asset becomes the deliverable of a role from that release. The change is recorded by the parent that the work packages of the output name, as the tests of class require. ^release

## Open questions

The rules read on the graph of production remain open in the decision on [roles, outputs and activities](../../adr/roles-outputs-and-activities.md). Among them are the activities that reach no deliverable and the reuse of each asset.
