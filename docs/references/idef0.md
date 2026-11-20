---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - IDEF0
  - Function modeling
  - ICOM
  - Input, control, output, mechanism
  - FIPS 183
---
# IDEF0 function modeling

IDEF0, the Integration Definition for Function Modeling, models a system as a hierarchy of functions, each stated by its inputs, its controls, its outputs and its mechanisms. The standard FIPS PUB 183 defines its language [fips183].

## Purpose and status

- **Function model.** A function model is "a structured representation of the functions, activities or processes within the modeled system or subject area" [fips183, p. i]. A model "describes what a system does, what controls it, what things it works on, what means it uses to perform its functions, and what it produces" [fips183, §3.1].
- **Origin.** IDEF0 was developed in the 1970s by the Integrated Computer-Aided Manufacturing (ICAM) program of the U.S. Air Force. IDEF0 is based on SADT, the Structured Analysis and Design Technique of Douglas T. Ross and SofTech [fips183, pp. i–ii].
- **Standard.** The National Institute of Standards and Technology (NIST) issued FIPS PUB 183 on 21 December 1993, and the standard became effective on 30 June 1994 [fips183, pp. 1–2]. Sections 1 to 3 are normative, and Annexes A to D are informative [fips183, p. i].
- **Withdrawal.** The Secretary of Commerce approved the withdrawal of FIPS 183, with nine other standards, in a notice published on 2 September 2008. The notice withdraws them because they "are obsolete, or have not been updated" to adopt current voluntary industry standards [fr2008].

## Boxes and arrows

A model has two components: functions, drawn as boxes, and the data or objects that relate them, drawn as arrows [fips183, p. ii].

- **Box.** A box represents a function, "an activity, process, or transformation" [fips183, §2.24]. Its name "shall be an active verb or verb phrase", such as "Perform Inspection" [fips183, §3.2.1.1, §3.2.2.1].
- **Arrow.** An arrow represents data or objects, and is labelled with a noun or a noun phrase [fips183, §2.3, §3.2.2.2].
- **Constraint, not sequence.** "Arrows do not represent flow or sequence as in the traditional process flow model" [fips183, §3.2.1.2]. "Only at low levels of detail can arrows represent flow or sequence" [fips183, §3.3.2.1]. An output of one box connected to another box means that the second function requires that output, and is constrained by its presence [fips183, §3.3.2.1].

## The four roles of an arrow

The side of the box met by an arrow states its role [fips183, §3.2.2.1]. The four roles give the acronym ICOM [fips183, §2.27].

| Role | Side | Definition in FIPS 183 |
| --- | --- | --- |
| Input | left | "Inputs are transformed or consumed by the function to produce outputs." |
| Control | top | "Controls specify the conditions required for the function to produce correct outputs." |
| Output | right | "Outputs are the data or objects produced by the function." |
| Mechanism | bottom | "Upward pointing arrows identify some of the means that support the execution of the function." |

Three further rules qualify the roles.

- **A control may be transformed.** "Data or objects modeled as controls may be transformed by the function, creating output" [fips183, §2.17].
- **A mechanism may be a person.** The examples of the standard use a "Design Engineer", a "Program Team" and an "Account Clerk" as mechanisms [fips183, Figures 4, 5 and 12].
- **The call arrow.** A mechanism arrow pointing downward is a call arrow. A call arrow "signifies that the caller box does not have its own child diagram to detail it, but rather is detailed entirely by another box", in the same model or in another one [fips183, §3.3.2.10].

The roles constrain the count of arrows on each box. "Each box shall have a minimum of one control arrow and one output arrow." A box may have no input and no mechanism, and has at most one call arrow [fips183, §3.3.3, rules 8–11]. The arrows of a box do not state which output needs which arrow. Without further detail, any output may require any subset of the arrows entering the box [fips183, §B.1.3.2]. The informative annex states the governing rule of interpretation: "Only that which is explicitly stated is necessarily implied" [fips183, §B.1.3].

## Decomposition

A model is a hierarchy of diagrams, each of which details one box of the diagram above it.

- **Context diagram.** Every model has a top-level context diagram, A-0, on which one box, numbered 0, represents the whole subject [fips183, §3.3.1.1; §3.3.3, rule 3]. The A-0 diagram "shall present brief statements specifying the model's viewpoint and purpose". The purpose "actually determines the structure of the model" [fips183, §3.3.1.1].
- **Parent and child.** A box detailed on another diagram is a parent box, and that diagram is its child diagram. "The child diagram that results from the decomposition of a function covers the same scope as the parent box it details" [fips183, §3.3.1.2]. A modeler may detail some boxes of a diagram, all of them, or none [fips183, §3.3.1.2].
- **Count of boxes.** "A non-context diagram shall have at least three boxes and no more than six boxes" [fips183, §3.3.3, rule 4].
- **Node numbers.** The box of A-0 bears the node number A0, and A0 is also the number of its child diagram. The boxes of A0 are A1 to at most A6, and a node number appends the number of a box to the number of its diagram: "the node number of box 2 on diagram A25 is A252" [fips183, §3.3.4.2].
- **Boundary arrows.** An arrow with one end unconnected on a child diagram corresponds to an arrow of the parent box. An ICOM code, such as C3 for the third control from the left, names that correspondence [fips183, §3.3.2.7, §3.3.2.8]. The role may change across levels: "a control arrow on a parent box may be either an input or a control arrow for boxes on its child diagram" [fips183, §3.3.2.8].

## Branches, tunnels and feedback

- **Branching and bundling.** An arrow may fork or join, when the same kind of data or object is needed or produced by several functions. A fork may unbundle meanings combined under a general label, and a join may bundle them [fips183, §3.3.2.5]. "All contents are provided through all branches unless otherwise indicated by a special label on each arrow segment" [fips183, §3.3.2.5].
- **Pipelines.** High-level arrows have general labels, and the arrows of lower-level diagrams have more specific labels [fips183, §3.3.2.4].
- **Tunnelled arrows.** An arrow tunnelled at its connected end on a box is not shown on the child diagram, since its data or objects "are not necessary for understanding subsequent level(s) of decomposition". An arrow tunnelled at its unconnected end on a child diagram is not shown on the parent box [fips183, §3.3.2.9].
- **Feedback.** An output may return to a box drawn earlier on the same diagram. Control feedback is drawn "up and over", and input and mechanism feedback "down and under" [fips183, §3.3.3, rule 12].

## Worked example

**Example, constructed for this note.** The function *write article* is modeled from the viewpoint of its author, with the purpose of stating which outputs each part of the writing of a research article consumes and produces.

The context diagram A-0 holds one box, A0 *write article*:

- inputs: prior results, literature;
- controls: acceptance criteria of the article, journal template;
- output: article;
- mechanisms: competence of the author, simulation library, plotting library.

The child diagram A0 details the box into four boxes:

| Box | Inputs | Controls | Outputs | Mechanisms |
| --- | --- | --- | --- | --- |
| A1 derive results | prior results, literature | acceptance criteria, open points of the draft | results | competence of the author |
| A2 simulate dynamics | results | acceptance criteria | data | competence of the author, simulation library |
| A3 plot figures | results, data | journal template | figures | competence of the author, plotting library |
| A4 write text | results, figures, literature | acceptance criteria, journal template | article, open points of the draft | competence of the author |

The diagram applies the rules stated above.

- **Rule of one control.** Each of the four boxes has a control, so the acceptance criteria and the journal template fork to several boxes.
- **Branching.** The arrow *results* leaves A1 and forks to A2, A3 and A4. The mechanism *competence of the author* forks to every box.
- **Feedback.** The output *open points of the draft* of A4 returns to A1 as a control, drawn up and over. Writing reveals a claim that lacks a proof, and the next derivation is governed by that gap.
- **Correspondence.** On A0, the boundary arrows bear the ICOM codes of the arrows of the parent box: I1 prior results, I2 literature, C1 acceptance criteria, C2 journal template, O1 article, M1 competence of the author, M2 simulation library, M3 plotting library.
- **Change of role.** The arrow *results* is an output of A1 and an input of A2, A3 and A4. On a child diagram that details A4, the journal template enters a box *format manuscript* as an input, since that box fills the template with the text.

## Bearing on `horai`

- The decision on [roles, outputs and activities](../adr/roles-outputs-and-activities.md) takes the uses of an edge from IDEF0. Each edge of the graph of production states how the consuming activity uses the output: as an input, a control or a mechanism. The output of an activity corresponds to the output of a box.
- The **signature** of an activity, the types of output consumed and produced, states one box of IDEF0 at the level of types. The signature of *plotting*, results and data to figures, is the box A3 of the example without its control and its mechanisms.
- The categories of the output class do not follow from the use of an arrow:
  - an **intermediate output** is used only inside another output, on any side of a box. The results and the figures of the example are inputs, and the code written for the simulation of one article would be a mechanism;
  - an **asset** is kept by the agent for its future work, for any use of its edges: a template is typically a control, and a tool or a competence a mechanism. The assets include the competence of the agent, as the mechanisms of IDEF0 include persons;
  - a **deliverable** is an output on the boundary of A-0, such as the article;
  - an **external resource** is a boundary arrow whose source lies outside the model, such as the literature.
- The [workstream](../adr/workstreams-and-direction.md) of a task follows from the output class of the target output that its work package names and from the direction of the task, not from the arrows of its activity. An improving task under a deliverable is production, even when it produces code or a style written for that deliverable. A maintaining task is maintenance, under a deliverable or an asset, and an improving task under an asset is capability building.
- The graph of production states no sequence, as the arrows of IDEF0 state none above the lowest levels of detail. The graph may hold cycles, as the feedback arrows of the example do.

`horai` departs from IDEF0 on four points.

- **Class of a node beside the use of an edge.** IDEF0 classes an arrow by the side of the box met by the arrow, so one object may be a control of one box and an input of another. `horai` states the use on each edge in the same way, and adds a class of the node. That class follows from the parent named by the producing work package: a deliverable of a role, an asset or the overhead. The two properties are independent: in the example, the journal template is an external resource used as a control, and the plotting library is an external resource used as a mechanism.
- **A control embedded in the output.** IDEF0 admits a control transformed by the function into its output. In `horai`, an output of the agent transformed or embedded into a deliverable is an intermediate output on every edge.
- **No required control.** IDEF0 requires at least one control on every box. The edges of an activity of `horai` need not include a control: *deriving* consumes prior results and the literature, both as inputs.
- **No decomposition of activities.** IDEF0 decomposes a function into three to six child functions, level by level. `horai` declares its activities in one flat vocabulary of the domain profile, at the grain needed by a signature. The hierarchy of `horai` is a hierarchy of charging: the decomposition A0 of the example corresponds to the tasks of one work package, whose parent is the article, each task stating its activity.

## Sources

- [fips183] National Institute of Standards and Technology, *Integration Definition for Function Modeling (IDEF0)*, FIPS PUB 183, 21 December 1993, <https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub183.pdf>
- [fr2008] National Institute of Standards and Technology, "Announcing Approval of the Withdrawal of Ten Federal Information Processing Standards (FIPS)", *Federal Register*, 73(170), 2 September 2008, p. 51276, <https://www.govinfo.gov/content/pkg/FR-2008-09-02/html/E8-20138.htm>
