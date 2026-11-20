---
tags:
  - decision
status: accepted
created: 2026-11-19
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Outputs and capital
  - Outputs, capital and investments
  - Target output
  - Capital
  - Asset
  - Endeavor
  - Nature of an output
---
# Outputs and capital

> [!QUESTION] Goal: into which classes do the outputs of the work fall, by which tests, and which bounded effort serves an output that has no final state?

The decision on [roles, outputs and activities](roles-outputs-and-activities.md) classed every output by its place in the production of the agent. An adversarial assessment compared the proposals of the author with the reference frameworks, and found four defects in that classing:

- **Attainments had no place.** An output was read as an artifact. A competence, a network of contacts or the visibility of the agent in a community was called a capability, although no artifact holds it.
- **The test of class was a declaration only.** An output was an asset once the agent named it as the parent of a work package. No criterion said what the agent declares, and the class of an output embedded in an asset was left open.
- **An asset had no bounded effort.** A deliverable is committed, capped and completed. Work on a tool or on a competence had no unit with an end, so no commitment criteria and no acceptance criteria applied to it.
- **"Final" named an end state.** The final output of a task is the output not embedded in another output. A network never reaches a final state, so for a network the name was misleading.

## Decision

- **Output.** An output is an artifact or an attainment produced by the work, with a standard that can be checked. An article and a tool are artifacts. A competence, a network of contacts and the visibility of the agent are attainments. An attainment is a level reached by a holder (the agent, a system or a relationship) and measured by indicators.
- **Target output.** The **target output** of a task replaces its final output: the output not embedded in another output, and charged with the hours of the task. The target output is read from the parent of the task, as the decision on [workstreams and direction](workstreams-and-direction.md) states.
- **Output classes.** Five output classes remain:

  | Output class | Target output | Definition |
  | --- | --- | --- |
  | deliverable | yes | an output yielded to a party under a role |
  | intermediate output | no | an output used only inside another output, and charged to that output |
  | asset | yes | an output kept by the agent to serve its future work |
  | management output | yes | an output charged to the overhead |
  | external resource | no | an input consumed but not produced by the agent |

  The classes process asset and capability are retired: no rule reads the difference between them.
- **Tests of class.** The class of an output is decided by three tests, applied in order:
  1. **Embedded.** An output used only inside another output, and charged to it, is an intermediate output, regardless of the class of that other output. The figure of the documentation of a library is an intermediate output of the library.
  2. **Purpose.** An output yielded to a party that evaluates a role is a deliverable. An output kept for the future work of the agent is an asset. An output charged to the overhead is a management output.
  3. **Standard.** Every asset states a standard. Work can maintain or raise that standard. The standard is stated by indicators with their levels, as the decision on [aims, criteria and thresholds](aims-criteria-and-thresholds.md) states.
- **Capital.** The **capital** of the agent is the stock of its assets. An asset stays with the agent, so its level can be read at any date. The endeavors form a flow, counted over a period, as the decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) states.
- **Two axes.** The purpose and the nature of an output are two independent axes:

  | Purpose \ nature | artifact | attainment |
  | --- | --- | --- |
  | deliverable, imposed by a role | an article, a course, a released framework, the platform of a team | — |
  | asset, instrumental | a tool for the use of the agent, a template, notes on the literature | a competence, a network of contacts, the visibility of the agent |

  The decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) places the platform of a team among the artifacts, as a standing deliverable whose standard holds its level of security. That decision names no deliverable of the nature attainment. The purpose decides the charge, the side of the allocation and the workstream. The nature decides how a criterion is checked: an artifact by inspection, possibly by the acceptance of a party; an attainment by indicators. An output type states its nature in its field `nature`, `artifact` or `attainment`. Whether an output completes is independent of its nature, as the decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) states.
- **Endeavor.** An **endeavor** is a bounded effort, committed, with acceptance criteria, a roadmap of [milestones](milestones-and-roadmaps.md) and a completion. The rules shared by every endeavor are stated on the endeavor: commitment, the cap of a bucket, the events, the milestones, the signal of a stalled roadmap and completion. An endeavor is completed when its acceptance criteria hold, and its record dates that completion by the event `completed`. Every endeavor on a standing output is a record `plan/endeavors/<id>.yml`, as the decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) states. A one-shot deliverable stays a deliverable record, which fuses the output with its single endeavor and is its own target output. An endeavor on a standing output, a standing deliverable or an asset, names that output in `serves`, and the hours of its work packages are charged to that output. A work package of an endeavor names the endeavor in `serves`. An endeavor on an asset creates the asset when the asset is an artifact, such as a first version of a tool. When the asset is an attainment, such as a new domain of competence, the endeavor raises it. A type of asset may declare the types of the endeavors on its assets in its field `endeavors`, each type with the template of its roadmap in `milestones`, in the form `endeavors: {<type>: {milestones}}`.
- **Work on an ensemble of assets.** Work whose standard belongs to several assets together, such as the modularity of the interactions between tools, is charged to an asset that represents their ensemble, such as the `tool-suite` of the agent. The tools remain assets of their own, since each serves work on its own. A task is charged whole to one target output, and its hours are never divided.
- **Knowledge of a field.** One type of asset of the nature attainment, `field-knowledge`, holds the knowledge of the agent about its field. Its standard holds one indicator for each of its two parts:
  - the **knowledge of the state of the art**: the latest results, methods and tools;
  - the **knowledge of needs and open problems**: the needs of the parties served or the open problems of a field addressable by the deliverables of a role.

  *Watching* maintains this asset, and *surveying* and *discovering* improve it. The findings of *discovering* feed the ideas file, where candidate deliverables wait for commitment. The published works of others remain external resources.
- **Release of an asset.** When the agent hands an asset to a party, such as a tool released as a framework, the asset becomes a standing deliverable of a role from that release. The asset changes class through the parent declared for its work packages, by the second test of class.

## Constraints that decide the design

- **A rule reads a class only through a recorded fact.** The parent of a work package, the party that receives an output and the standard of an asset are recorded; the effect of the work is not.
- **Wherever a reference supplies a term, that term is kept.** A deliverable is an output required to be produced, in the sense of PMBOK. Capital covers tools and competence alike, as the [intellectual capital](../references/intellectual-capital.md) of an organization covers its structural capital and its human capital, and as capital goods and human capital stand together in economics. Therefore, both terms name the purpose and not the form.
- **Accounting refuses some attainments, and `horai` needs none of its grounds.** Accounting recognizes no internally generated goodwill and no internally generated list of customers, as the note on [cost and financial accounting](../references/cost-and-financial-accounting.md#^goodwill) states. Accounting refuses both because neither can be identified, controlled or measured at cost. `horai` needs no monetary value, but an asset must still state a standard that can be checked.

## Options weighed

- **"Cost object" for the target output.** Rejected by the author in favour of "target output". The count-over-a-period criterion of an aim, formerly the target, is renamed threshold by the decision on [aims, criteria and thresholds](aims-criteria-and-thresholds.md).
- **"Served output", after the field `serves`.** Rejected by the author in favour of "target output".
- **"Final outcome".** Rejected: an outcome is, in the logical framework, the effect of outputs on their users, beyond the control of the producer.
- **"Deliverable" for every artifact, since an artifact may be delivered, and "capital" for every attainment.** Rejected: both terms name the purpose in their references, a tool for the use of the agent would fall in production, and the purpose axis would lose its names.
- **A deliverable for every final product.** Rejected: an asset would fall under the cap of deliverables and under the aims of a role, whereas its hours are charged to itself.
- **"Capital asset" for the class.** Rejected by the author in favour of a term that evokes finance without that compound: capital is the stock, and an asset is one of its items.
- **"State" for the second nature.** Rejected by the author: the term collides with the status of a record and with the commitment state of a task.
- **"Condition" for the second nature.** Rejected by the author: the term suggests a criterion or an experimental condition.
- **"Form" for the axis.** Rejected by the author: the term suggests a form to fill.
- **"Undertaking", "initiative", "pursuit", "project" or "engagement" for the common kind of the bounded efforts.** Rejected by the author in favour of "endeavor". "Project" names the projects of the user and their folders, and "engagement" names a deliverable type of the consultant profile.
- **"Tool architecture", "tool ecosystem" or "tool catalogue" for the ensemble of the tools.** Rejected by the author in favour of "tool suite": an architecture evokes the design of one tool, the ecosystem of the developer profile names the libraries and platforms that the agent watches, and a catalogue lists the tools without their interactions.
- **The kinds of intellectual capital as classes: human, structural and relational capital.** Rejected: structural capital coincides with the nature artifact, and no rule distinguishes a human from a relational attainment. The kinds remain documented in the reference note.

## Consequences

- Improving work on a completed artifact belongs to a new edition, a one-shot deliverable that names the former one in `derived_from`, or to an endeavor on a standing output. A work package before the completion may still mix maintaining and improving tasks.
- The record of an asset, `plan/assets/<id>.yml`, keeps its name. An asset always states its standard.
- The domain profile groups its predefined types of asset by nature, artifact or attainment, in place of the classes capability and process asset.
- The decision on [roles, outputs and activities](roles-outputs-and-activities.md) keeps its graph of production, its activities and the use of an output on each edge. The output classes and the final output of that decision are replaced.
- The decision on [explicit names](explicit-names.md) records the new names.
- The decision on [decisions and events](decisions-and-events.md) amends this decision in place: an endeavor is committed, and its events replace the field `status` and the date `completed`.
- The decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) amends this decision in place: the endeavor record replaces the investment, a deliverable may stand, and completion is independent of the nature.
- The questions left open by this decision are settled:
  - the cap of the endeavors on assets, by the decision on [allocation by target output and direction](allocation-by-target-output-and-direction.md);
  - the field of the nature;
  - the fields of the standard, by the decision on [aims, criteria and thresholds](aims-criteria-and-thresholds.md);
  - the literature read by the agent: the knowledge of that literature is an asset, while the published works remain external resources.
