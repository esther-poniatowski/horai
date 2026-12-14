---
tags:
  - decision
status: accepted
created: 2026-11-11
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Role
  - Output class
  - Final output
  - Management output
  - Signature of an activity
  - Graph of production
---
# Roles, outputs and activities

> [!QUESTION] Goal: how is a piece of work classified, so that every class has a test of membership read on recorded facts?

The stream typed a kind of work by a role and a regime. A review of the framework against the methods of project and portfolio management found three defects in that typing.

- **The stream mixed four attributes.** The streams of the pilot named the aim served (`inquiry`, `conferences`), the kind of act (`tools`, `training`, `bibliography`, `upkeep`), the party that fixes the time (`meetings`, `requests`) and the overhead of the method (`planning`). Therefore, no test could decide the stream of a task.
- **The role named an effect.** The role of a stream, later its yield, described the benefit of the work, not a property recorded on it, and no rule read it.
- **Areas and activities had no separating criterion.** A first replacement classified work by an area and by an activity, but the two tests offered to separate them could not be required together.

The author then modelled the work as production: an agent holds roles evaluated on deliverables, and activities transform inputs into outputs until the deliverables are yielded. A first statement of this model read the class of an output from its use by the consuming activity. That statement therefore classed the code of the simulation of an article as a capability, although that code serves one deliverable and may be shipped with it.

> [!WARNING] Partly replaced
> The decision on [outputs and capital](outputs-and-capital.md) replaces the output classes, the final output and the test of membership by the target output, five output classes and three tests of class; it retires the classes capability and process asset.

## Decision

- **Area retired.** The area is retired; a role is not an area.
- **Role.** A role is a mission assigned to the agent and evaluated by a party through the deliverables required of it, such as the roles of researcher, teacher or administrator. An agent holds one role or several. Each role holds [aims](aims-and-targets.md).
- **Activity.** An activity is a verb applied to a type of output, such as *fixing* code or *plotting* figures: the type of a task, in the sense of [IDEF0](../references/idef0.md) and of [activity-based costing](../references/activity-based-costing.md). The domain profile declares each activity by its **signature**, the types of output consumed and the type of output produced, and by its complexity, `low`, `medium` or `high`; a task may override the complexity.
  - *deriving*: prior results, literature → results;
  - *plotting*: results, data → figures.

  When the signature of an activity does not fix the type that the activity produces, the activity is too coarse. Such an activity is split until its signature fixes that type, as the decision on the [vocabulary of activities](activity-vocabulary.md) splits *coding* into *developing* and *simulating*. A task states its activity at the latest once it is committed, as the decision on [tracking and planning](tracking-and-planning.md#^activity) states, and no work package gives a default.
- **Graph of production.** The activities and their outputs form a bipartite graph, which may hold cycles, such as a draft revised after a review. At its entry, the activities consume external resources; at its end, they yield the deliverables; between the two, they produce outputs that other activities use. The types of output are declared at the grain needed to state the signatures, not at the grain of each file. The domain profile proposes predefined types of asset, grouped by output class: types of capability, such as tools, and types of process asset, such as templates.
- **Use of an output.** Each edge of the graph states how the consuming activity uses the output: as an input, a control or a mechanism, in the sense of [IDEF0](../references/idef0.md). The use belongs to the edge, so that one output may be the input of one activity and the mechanism of another, and the use does not decide the output class.
- **Final output.** A final output is an output not embedded in another output: a deliverable, an asset or a management output. The final output of a task is the final output that its parent names, as the decision on [workstreams and direction](workstreams-and-direction.md) states.
- **Output class.** The output class of an output is one of six categories. The deliverable, the process asset, the capability and the management output are final outputs; the intermediate output serves one deliverable, and the external resource comes from outside the production of the agent. The categories are:
  - **deliverable:** a final output yielded to an external party;
  - **intermediate output:** an output produced for one deliverable and charged to it, whatever its use on the edges. It may be transformed, as the data of a simulation are; embedded, as a figure is; used as a control, as a style written for one article is; or used as a mechanism, as the code of the simulation of that article is. It may also be shipped with the deliverable;
  - **process asset:** an output that the agent declares independent of any deliverable and that typically governs an activity, such as a template, a grading scale or a criterion;
  - **capability:** an output that the agent declares independent of any deliverable and that typically performs an activity, such as a tool, a platform or a competence;
  - **management output:** an output charged to the [overhead](stores-of-actions-and-task-life.md), such as a plan of a period, a review of a period or the settings;
  - **external resource:** an input consumed but not produced by the agent, such as the literature, or data and code of others.
- **Test of membership.** The agent declares an output independent of any deliverable by naming it as the parent of its work package. The parent is therefore the test of the output class, and the number of consumers is not. A script or a template that several deliverables use is therefore an intermediate output, unless the agent declares it as an asset. The charge of such an output follows the decision on [stores of actions and the life of a task](stores-of-actions-and-task-life.md). A tool built for the role of administrator is a deliverable of that role. A tool built for the agent's own use is an asset once the agent names it as the parent of its work package.
- **Types without class.** A type of output carries no output class, since a type such as code has instances under deliverables and under assets. A type may list the output classes that its instances admit, as the types of management output admit only their own.

## Constraints that decide the design

- **A partition classifies by one attribute.** A class of work receives time only when a test on recorded facts assigns each unit to exactly one category.
- **An activity is defined by its inputs and its outputs.** A function model, such as IDEF0, separates the inputs that an activity transforms, the controls that govern it and the mechanisms that perform it.
- **A distinction must change a computation or a behavior.** A type of output or an activity is declared only at the grain that a signature or a rule reads.
- **A property of an instance is recorded on the instance.** The deliverable or the asset that an output serves is a fact about one output, not about its type.

## Options weighed

- **A stream typed by a role and a regime.** Rejected: the role named an effect, and the regime a trigger, neither recorded on the work.
- **An area beside an activity of content.** Rejected: no criterion separated the area from the activity, and the areas mixed roles, products and acts, as the area of tooling did.
- **Areas kept beside roles.** Rejected by the author: the term "role" suffices, and no test separated an area from the categories of the output class and of the task class.
- **Work in progress against assets, told apart by the number of consumers.** Rejected: a result or a figure is reused across an article, a poster and slides, so the number of consumers does not tell an embedded output from a tool.
- **The use on an edge as the test of the output class.** Rejected by the author: the code of the simulation of an article is used as a mechanism, yet it serves one deliverable and may be shipped with it.
- **One output class carried by each type of output.** Rejected: most types, such as code, data or figures, have instances under deliverables and under assets. Each type would then be declared twice, and the agent would state the class twice, once by the type and once by the parent.
- **"Work in progress" for the intermediate output.** Rejected: in accounting and in Kanban, the term means work started and not finished.
- **"Mechanism asset" or "capital asset" for the capability.** Rejected: "mechanism" collides with the causal mechanism of research, and "capital asset" carries a financial meaning.
- **"Root" for the final output.** Rejected: the records already name the asset and the overhead roots beside the roles, and name the folders of the configuration roots, whereas a deliverable is a root in neither sense.
- **Activities by mode, such as synchronous or asynchronous.** Rejected: in a list that mixes content and mode, a meeting with a researcher belongs to two activities.
- **The length of a path in the graph as a measure of contribution.** Rejected: the length follows the grain of the declared types of output, not the contribution of the work.

## Consequences

- This decision, amended in place, replaces the typing of a stream by a role and a regime. The [ratified ontology](ratified-ontology.md) and the decision on [buckets and capacity allocation](buckets-and-capacity-allocation.md) state the objects and the time that follow from it.
- The decision on [workstreams and direction](workstreams-and-direction.md) classes each task by its final output, and the decision on the [vocabulary of activities](activity-vocabulary.md) records the activities of the default profile.
- The domain profile declares the types of output and the activities with their signatures; the agent settings declare the roles.
- The decision on [tracking and planning](tracking-and-planning.md) amends this decision in place: a task may omit its activity until it is committed.
- The output class of an output embedded in an asset remains open. A figure of the documentation of a library, for example, serves no deliverable, and the agent does not declare it as an asset.
- One further question remains open: the rules read on the graph, such as the activities that reach no deliverable, and the reuse of each capability. The charging of assets and of reused outputs is stated by the decision on [stores of actions and the life of a task](stores-of-actions-and-task-life.md).
