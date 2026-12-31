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
  - Standing output
  - Standing deliverable
  - One-shot deliverable
  - Retired output
  - Flow and stock
  - Capital
  - Obligations
  - Endeavor record
  - Knowledge of a field
  - Field knowledge
  - Competence of the agent
  - Ensemble of assets
  - Tool suite
---
# Output

> [!QUESTION] Goal: into which class does each output fall, so that the hours of every task are charged to one target output?

An **output** is an artifact or an attainment produced by the work, with a standard that can be checked. An article and a tool are artifacts. An attainment is a level reached by a holder, such as the agent, a system or a relationship, and measured by indicators. A competence, a network of contacts and the visibility of the agent are attainments. The rules of this note are stated in the decisions on [roles, outputs and activities](../../adr/roles-outputs-and-activities.md), on [outputs and capital](../../adr/outputs-and-capital.md) and on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md). ^output

## Graph of production

The [activities](activity.md) and their outputs form a bipartite **graph of production**. At its entry, the activities consume external resources. At its end, they yield the deliverables. Between the two, they produce outputs used by other activities. The graph may hold cycles, such as a draft revised after a review. ^graph-of-production

- **Instance, type and class.** An output is an instance. Its output type is the type stated in the signatures of the activities, and its output class is its category below. The acts have an instance and a type, the task and the activity, and no class. The [workstream](activity.md#^workstream) of a task is derived from its target output and its effect, as the decision on [explicit names](../../adr/explicit-names.md) tabulates.
- **Grain of the types.** The domain profile declares the output types under `output_types`, at the grain needed to state the signatures, not at the grain of each file. The domain profile also proposes predefined types of asset, grouped by nature, artifact or attainment, as stated below.
- **A type carries no class.** A type such as code has instances under deliverables and under assets. A type may list the output classes admitted by its instances, in `output_classes`, as the types of management output admit only their own.

## Use of an output

Each edge of the graph states how the consuming activity uses the output: as an input, a control or a mechanism, in the sense of [IDEF0](../../references/idef0.md). The use belongs to the edge, so one output may be the input of one activity and the mechanism of another. The use does not decide the output class. ^use

## Output class

The **output class** of an output is one of five categories. ^output-class

| Output class | [Target output](#^target-output) | Definition | Examples |
| --- | --- | --- | --- |
| deliverable | yes | an output yielded to a party under a role, of a type that the role delivers | an article, a course, a released framework |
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

A **target output** is an output not embedded in another output: a deliverable, an asset or a management output. The target output of a task is the output to which its hours are charged. That output is read from the parent of the task, as the decision on [workstreams and effect](../../adr/workstreams-and-effect.md) states. ^target-output

- A task of a work package that names a deliverable or an asset takes that target output. The rule holds even when the task produces another output, such as a figure.
- A task of a work package that names an [endeavor record](#^endeavor-record) takes the standing output named in the `serves` of that endeavor.
- A task of a work package that names the overhead takes the output of its work package, and a loose task that names the overhead takes its own output. Both outputs are management outputs.
- A loose task may name a deliverable, an endeavor record or an asset, such as an entry of the register of debt. In that case, its target output is that deliverable, the standing output served by that endeavor, or that asset.
- A loose task without a parent, and a task of a work package without a parent, have no target output.

## Standing and one-shot outputs

A target output either completes or stands, as the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) states. ^standing

- **One-shot deliverable.** A one-shot deliverable completes once its acceptance criteria hold, such as an article. Its record fuses the output with its single [endeavor](milestone.md#^endeavor).
- **Standing deliverable.** A type of deliverable states `completes`, `true` by default, and a type with `completes: false` is standing. A standing deliverable never completes, states a [standard](role-and-aim.md#^standard) of indicators, and receives maintaining work, such as the platform of a team or a course taught each year. The value may differ between the deliverables of a type, since the type `software` holds both a script and a maintained library. `tracking` reads the value from the deliverable alone, and an absent value means `true`, as the rule on the [completion of a deliverable](../../adr/tracking-and-planning.md#^completes) states. Therefore, a deliverable of a standing type states `completes: false`.
- **Asset.** Every asset is a standing output, and states a standard.
- **Declaration.** A standing deliverable is declared, as an asset is, and only its [endeavors](milestone.md#^endeavor) are committed.
- **No change of kind.** A one-shot deliverable remains one-shot, and no deliverable passes from one kind to the other. A new edition is a new one-shot deliverable, which names the former edition in `derived_from`.
- **End of a standing output.** When the service of a standing output ends, the output is **retired**, by the [events of a standing output](milestone.md#^standing-output-events). When an effort will not be carried out, the effort is dropped instead, by the [events of an endeavor](milestone.md#^computed-status).

## Nature

Three axes describe an output: the purpose, the completion and the nature. The purpose is the output class. The completion of a deliverable is stated by `completes`. The nature is `artifact` or `attainment`, stated by the output type in its field `nature`. Exactly two pairs of these axes are independent: the purpose and the nature, and the completion and the nature. The purpose and the completion are not independent, since every asset stands. All four combinations of completion and nature exist. The nature applies to an output and to the endeavors on it, so the mastery of one domain, an endeavor on the competence, is checked by indicators. ^nature

| Completion \ nature | artifact | attainment |
| --- | --- | --- |
| bounded | an article, a one-shot deliverable | the mastery of one domain of mathematics, an endeavor on a [competence of the agent](#^competence) |
| standing | the platform of a team | the network of contacts |

- **The purpose decides the charge,** the [side of the allocation](bucket.md#^sides) and the workstream.
- **The completion decides whether an output is counted or measured.** The endeavors complete, and are counted over a period as a [flow](#^flow-and-stock). The standing outputs are measured at a date as a stock.
- **The nature decides the form of the criteria.** An attainment cannot be inspected, so its acceptance criteria and its standard are [indicators](role-and-aim.md#^indicator) at a level. `check` rejects an attainment whose acceptance criteria are stated conditions only. By the same rule, the milestones of an endeavor on an attainment state their acceptance criteria as indicators at a level. The acceptance criteria of an artifact may be stated conditions, checked by inspection or by the acceptance of a party, as well as indicators at a level.

## Flow and stock

The endeavors form a **flow**, counted over a period. The standing outputs form a **stock**, measured at a date. A [threshold](role-and-aim.md#^threshold) on a count reads the flow, whereas a threshold on an indicator, like every standard, reads the stock. ^flow-and-stock

- **Capital.** The **capital** of the agent is the stock of the assets held by the agent, and an asset is one item of that stock. The record of an asset is `plan/assets/<id>.yml`. The term covers tools and competence alike, as the [intellectual capital](../../references/intellectual-capital.md) of an organization covers its structural capital and its human capital. ^capital
- **Obligations.** The **obligations** of the agent are the stock of its standing deliverables, owed by the agent to parties. ^obligations

## Endeavor record

Every bounded effort is an [endeavor](milestone.md#^endeavor). An endeavor on a standing output is a plan record of its own, `plan/endeavors/<id>.yml`, which names that output in `serves`: a standing deliverable or an asset. A one-shot deliverable has no such record, since its own record fuses the output with its endeavor. ^endeavor-record

- **Examples.** An endeavor on an asset creates the asset, such as a first version of a tool, or raises it, such as a new domain of competence. An endeavor on a standing deliverable changes that deliverable, such as the migration of the platform of a team.
- **Charge.** The hours of an endeavor record are charged to the standing output named in its `serves`. A work package of the endeavor names the endeavor in its own `serves`, and its hours rise by the [chains of charging](work-hierarchy.md#^chains).
- **Side.** The side of an endeavor follows from the output named in `serves`. The term "investment" is retired, since no rule reads a name for an endeavor on an asset apart from `serves`.

## Ensemble of assets

Some work serves a standard that belongs to several assets together, such as the modularity of the interactions between tools. That work is charged to an asset that represents their **ensemble**, such as the `tool-suite` of the agent. The tools remain assets of their own, since each serves work on its own. A task is charged whole to one target output, and its hours are never divided. The rule is stated in the decision on [outputs and capital](../../adr/outputs-and-capital.md). ^ensemble

## Knowledge of a field

The knowledge of the agent about its field is one asset type of the nature attainment, `field-knowledge`. Its standard holds two indicators: one for the knowledge of the state of the art, the latest results, methods and tools of the field, and one for the knowledge of the needs of the parties served and of the open problems of the field. The rule is stated in the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md). ^knowledge-of-a-field

- *Watching* maintains the knowledge of a field.
- *Surveying* a new area improves it, and so does *discovering*. The findings of *discovering* feed the [ideas file](work-hierarchy.md#^ideas-file), in which the candidate deliverables wait for their commitment.

## Competence of the agent

Every competence of the agent is an asset of the type `domain-competence`, of the nature attainment, as the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) states. The type covers a domain of knowledge, such as one domain of mathematics. The type also covers a craft, such as writing, since no rule distinguishes a domain from a skill. *Training* produces that type, and *recalling* maintains it. ^competence

The published works of others remain external resources.

## Release of an asset

When the agent hands an asset to a party, such as a tool released as a framework, the record of the asset remains and changes class. From that release, the output is a standing deliverable of a role, as the decision on [standing outputs and endeavors](../../adr/standing-outputs-and-endeavors.md) states. The record keeps its identifier and its events, and moves from `plan/assets/` to `plan/deliverables/`. After the move, the record takes the schema of a deliverable, `horai:deliverable@1`, and states `completes: false`. Its field `type` names a type of standing deliverable delivered by a role. The record adds the event `released`, among the [events of a standing output](milestone.md#^standing-output-events). A change of class is no change of [kind](#^standing), since the kind separates one-shot outputs from standing outputs. The released output stands before and after its release. ^release

## Open questions

The rules read on the graph of production remain open in the decision on [roles, outputs and activities](../../adr/roles-outputs-and-activities.md). Among them are the activities that reach no deliverable and the reuse of each asset.
