---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Logical framework
  - Logframe
  - Results chain
  - Logic model
  - Theory of change
  - OKR
---
# Logical framework and results chains

These methods state the aims of a piece of work as a chain of levels, from the activities to the outcome that they serve, and measure each level apart.

## Logical framework

The project cycle management guidelines of the European Commission state the logical framework in four levels [ec2004].

- **Overall objective:** "the project's contribution to policy or programme objectives (impact)".
- **Purpose:** "the central objective of the project", stated as "the development outcome at the end of the project – more specifically the expected benefits to the target group(s)". For "larger/complex projects there can be more than one purpose (i.e one per project component)".
- **Results:** "the direct/tangible results (goods and services) that the project delivers, and which are largely under project management's control".
- **Activities:** "the tasks (work programme) that need to be carried out to deliver the planned results".

Each of the three highest levels has its own objectively verifiable indicators, stated in "quantity, quality and time", with their sources of verification. The activities have no indicator. The levels form a chain of if-then steps, each conditional on assumptions "outside project management's control", such as "IF results are produced, THEN the purpose will be achieved". Producing the results is necessary for the purpose but may not be sufficient.

## Results chains

- **Logic model.** The guide of the W.K. Kellogg Foundation separates three levels of result [kellogg2004]. "Outputs are the direct products of program activities." "Outcomes are the specific changes in program participants' behavior, knowledge, skills, status and level of functioning", the short-term ones within one to three years. Impact is the change in organizations, communities or systems within seven to ten years.
- **Theory of change.** A theory of change maps backward from a long-term goal through the outcomes that are its preconditions, and makes each outcome observable by indicators [wikipedia-toc].

## Objectives with measures

- **OKR.** The guide of Google states that key results "are measurable and should be easy to grade with a number", and that "Key results should describe outcomes, not activities". Key results are graded from 0.0 to 1.0, and "Google sets annual and quarterly OKRs" [rework-okr]. The same guide also admits "measurable milestones" with "evidence of completion", so key results that are outputs occur in practice.
- **4DX.** A lag measure tracks the goal, and a lead measure tracks the actions of the agent that move the lag measure [mcchesney2012].

## Bearing on `horai`

- An [aim](../adr/aims-criteria-and-thresholds.md) of `horai`, on a deliverable type of a role or on a type of asset, stands at the level of the results of the logical framework. Its acceptance criteria, thresholds and indicators measure results, not a purpose. A threshold gives an indicator its level, as the logical framework states each indicator in quantity, quality and time.
- The purpose of the logical framework, with its outcome, its indicators and its assumptions, has no counterpart in `horai`. The decision on aims rejected it, since a role is evaluated on its deliverables.
- The activities of the logical framework correspond to the activities of `horai`, which the decision on [roles, outputs and activities](../adr/roles-outputs-and-activities.md) declares by their inputs and their outputs.
- The term "key result" is rejected, since key results are stated as outputs and tasks in practice, as the guide of Google admits with its measurable milestones, and the logical framework names its outputs "results".

## Sources

- [ec2004] European Commission, *Aid Delivery Methods*, volume 1, *Project Cycle Management Guidelines*, 2004
- [kellogg2004] W.K. Kellogg Foundation, *Logic Model Development Guide*, 2004
- [wikipedia-toc] [Wikipedia - Theory of change](https://en.wikipedia.org/wiki/Theory_of_change)
- [rework-okr] Google re:Work, "Set goals with OKRs", <https://rework.withgoogle.com/en/guides/set-goals-with-okrs>
- [mcchesney2012] McChesney, Covey and Huling, *The 4 Disciplines of Execution*, Free Press, 2012
