---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Problem typologies
  - Cynefin
  - Stacey matrix
  - VUCA
  - Wicked problems
  - Well-structured problems
  - Double diamond
  - Lean Startup
  - OODA loop
  - PDCA
---
# Problem typologies

Several related taxonomies and methodologies exist, complementary or overlapping, depending on whether the goal is to classify the problem space or execute a solution.

## Typologies of situations

### Cynefin framework

*Origin*: created in 1999 by Dave Snowden while working for IBM Global Services.

*Goal*: this conceptual sense-making and decision-making model helps leaders and teams recognize the nature of the challenges they face and match their actions to reality, rather than misapplying standard formulas.

*Applications*: Used globally across strategy, healthcare, project management, IT design, and public policy through organizations like The Cynefin Co. [cynefin-co] [lemonlearning] [csps-efpc] [acsoe] [si-labs]

*Categorization*: Snowden and Boone type a situation as simple, complicated, complex or chaotic, and prescribe a different mode of decision in each: in a complex situation, one probes before one analyses [snowden2007]. Later versions of the framework rename the simple domain clear. Cynefin divides situations into five distinct operational domains:

| Domain                      | Cause-and-effect                             | Example                                                                  | Action model                              | Approach                                                                              |
| --------------------------- | -------------------------------------------- | ------------------------------------------------------------------------ | ----------------------------------------- | ------------------------------------------------------------------------------------- |
| Clear (or Obvious / Simple) | direct, known, and predictable               | processing an invoice or fixing a flat tire                              | Sense — Categorize — Respond              | apply established best practices                                                      |
| Complicated                 | known and knowable, requiring analysis       | building a rocket or diagnosing a mechanical failure                     | Sense — Analyze — Respond                 | rely on expert diagnosis and good practices                                           |
| Complex                     | emergent; can only be perceived in hindsight | organizational culture shift or launching a product in a volatile market | Probe — Sense — Respond                   | foster emergent practices and continuous adaptation; run safe-to-fail experiments     |
| Chaotic                     | no perceivable patterns or stability         | active corporate crisis or a cyber breach                                | Act — Sense — Respond                     | stabilize first, then look for patterns; establish novel constraints to restore order |
| Disorder (or Confusion)     | unclear which of the other domains applies   |                                                                          | break the situation down and gather facts | move parts of the situation into known domains                                        |

**Cliff Edge**: boundary between the Clear domain and the Chaotic domain. Complacency in a system that seems simple can cause a sudden, catastrophic drop into chaos.

### Stacey Matrix

*Origin*: developed by organizational theorist Ralph Douglas Stacey [iapm] [praxis-stacey] [csf-stacey] [preplounge-stacey] [opl-stacey] [learnovative].

*Goal*: a visual decision-making and project management tool to help leaders and teams choose between Waterfall and Agile delivery.

*Categorization*: Each situation is positioned against two primary dimensions:

- **Stakeholder agreement ("What to do"):** Do the stakeholders agree on what needs to be done and what the goals are?
- **Technical certainty ("How to do it"):** How clear and predictable are the cause-and-effect relationships and the methods required to get it done?

The resulting matrix categorizes problems into four main zones, each requiring a different management style:

| Type of problem | Axes                                        | Characteristics                                                                                          | Management approach                                                                                                          |
| --------------- | ------------------------------------------- | -------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Simple          | high agreement; high certainty              | requirements are clear; solutions are obvious and follow best practices or standard operating procedures | predictive planning or traditional methods (like Waterfall)                                                                  |
| Complicated     | high agreement; moderate-to-lower certainty | the path forward is not immediately obvious or the execution is tricky                                   | expert analysis, engineering, multi-step planning, detailed design                                                           |
| Complex         | low agreement; low certainty                | the path forward only emerges during work, no plan can be fixed in advance                               | Agile methodologies, iterative learning, experimentation, and close collaboration                                            |
| Chaotic         | no agreement; no certainty                  | extreme volatility where cause and effect are completely lost                                            | take immediate crisis-management action to stabilize the environment before trying to move it into a complex or simple state |

### VUCA Framework

*Origin*: coined by the U.S. Army War College in 1987, and later adapted by business leaders and futurists like Robert Johansen [hbr-vuca] [lucid-vuca] [ebsco-vuca] [vuca-world].

*Goal*: serves as a diagnostic lens for leaders to build strategic resilience, by matching strategic counter-moves (vision, understanding, clarity, and agility) to external disruptions. In software and systems engineering, VUCA is a foundational justification for moving away from rigid "Waterfall" project management toward **Agile, DevOps, and Resilience Engineering**.

*Categorization*: challenging environments are categorized into Volatility, Uncertainty, Complexity, and Ambiguity. To flip these challenges into opportunities, futurist Bob Johansen proposed **VUCA Prime**, a leadership response framework [mutomorro] [d-labs] [umbrex-vuca].

| Environment     | Characteristics                                                                                                             | Counter-move                                                                                                                                                            | Example in Software Engineering                                                                                                                                                                     |
| --------------- | --------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Volatility (V)  | change is rapid, unpredictable, and unstable → past trends are less reliable                                                | **Vision** _(knowing where to go)_: build project slack/flexible processes to maintain clear direction amidst turbulence                                                | Traffic & Requirements: sudden spikes in server load or rapid shifts in user needs require automated scaling, CI/CD pipelines, and short sprint cycles to absorb shocks without breaking production |
| Uncertainty (U) | basic predictability and calculability drop → the outcome or impact of events cannot be forecast                            | **Understanding** _(stopping to listen and learn)_: carry out active research, data collection, and learning                                                            | Tech Debt & Scale: engineers use proof-of-concept spikes, A/B testing, and observability tools to gather missing data before committing to a long-term architecture                                 |
| Complexity (C)  | a situation has many interconnected parts, variables, and layers → disentangling cause and effect becomes nearly impossible | **Clarity** and **Courage** _(making bold moves in hard times)_: break down silos, structure teams, bring in specialized experts                                        | Distributed Systems: modern microservices, third-party APIs, and cloud infrastructure create deep interdependencies, solved by dependency mapping, modular design, and clear domain boundaries      |
| Ambiguity (A)   | reality is hazy → "best practices" do not apply, and "unknown unknowns" leave room for misinterpretation of signals         | **Adaptability (or Agility)**  _(staying flexible as plans change)_: cultivate scientific experimentation, hypothesis testing, and a high tolerance for trial and error | Product-Market Fit: when building a novel feature with no clear blueprint, teams use Minimum Viable Products (MVPs) and rapid iteration to discover what actually works                             |

### Tame vs. Wicked Problems

*Origin*: introduced in the late 1960s and 1970s by design theorists Horst Rittel and Melvin Webber [rg-wicked] [rightquestions-wicked].

*Categorization*:

| Type of problem | Characteristics                                                                                                                                                                                                                                                                                                                                                               | Management approach                                                                           | Examples                                                                                        |
| --------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Tame problems   | - well-defined: unambiguous goals;<br>- definite stopping rule<br>- predictable: trial-and-error causes no permanent damage;<br>- verifiable: solutions can be repeated or tested;<br>- usually linear, self-contained                                                                                                                                                        | standard operating procedures, technical expertise, engineering                               | - solving a mathematical equation;<br>- balancing a ledger, <br>- building a standard structure |
| Wicked problems | - open: no definitive formulation of the problem itself;<br>- no stopping rule: solutions are judged as "good-or-bad" rather than "true-or-false", no single "right" answer;<br>- interconnected & evolving: every attempt to fix it changes the system and creates new problems;<br>- value-laden: involves multiple stakeholders with conflicting priorities and worldviews | continuous management, adaptive experimentation, political judgment, collaborative leadership | - climate change, poverty;<br>- public health crises (pandemics);<br>- systemic crime           |

### Simon's Problem-Structure

*Origin*: introduced by Herbert Simon, used in cognitive science and AI research [rg-ill-structured] [quizlet-structure] [serc-structure] [yorku-structure].

*Categorization*: this taxonomy distinguishes problems by the completeness of their "problem space".

| Type of problem          | Characteristic                                                                                                                                                         | Examples                                                             |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| Well-Structured Problems | clear initial state, a known goal state, and fixed rules or algorithms to reach a single verifiable answer                                                             | proving a mathematical theorem; optimizing a known chemical reaction |
| Ill-Structured Problems  | ambiguous goals, incomplete data, shifting constraints, and no single "correct" answer — requiring researchers to construct competing arguments and justify trade-offs |                                                                      |

### Design and product processes

- **Double diamond.** The Design Council describes a design process in four stages, discover, define, develop and deliver, which alternate divergence and convergence [designcouncil2005].
- **Lean Startup.** Ries separates the search for a product that customers want, conducted by experiments, from its scaling [ries2011].

## Iterative & Action Methodologies

Once a type of problem is identified, several operational loops guide how teams execute tasks [leaderfactor] [aglx-ooda] [mdpi] [mds] [offlight] [cynefin-ooda] [brieflands].

| Methodology                                 | Characteristics                                                                                   | Best used for                                                                                                 | Cynefin's counterpart                                                                                    |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| OODA Loop: Observe, Orient, Decide, and Act | rapid cycle                                                                                       | where speed, continuous feedback, and real-time adaptation matter more than rigid upfront planning            | Chaotic and Complex domains                                                                              |
| PDCA (Deming Cycle): Plan, Do, Check, Act   | continuous improvement loop rooted in Lean manufacturing                                          | where cause-and-effect is stable enough to standardize processes and measure incremental gains                | Clear and Complicated domains                                                                            |
| Design Thinking                             | human-centered, iterative methodology built around Empathize, Define, Ideate, Prototype, and Test | ambiguous contexts                                                                                            | operationalizes Probe — Sense — Respond model by using low-cost prototypes as "safe-to-fail" experiments |
| TRIZ (Theory of Inventive Problem Solving)  | systematic engineering methodology                                                                | resolving technical contradictions, turning difficult technical trade-offs into structured, solvable problems | Complicated domain                                                                                       |

## Bearing on `horai`

- `horai` retired the phase of a deliverable in favour of the [milestones](../kernel/objects/milestone.md#^milestone) of a roadmap and of the [predictability](../adr/variance-classes.md) of each work package, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. The uncertainty of the route typed by these frameworks is read on that predictability. The three former phases corresponded to these frameworks as follows:

| Former phase | Cynefin | Double diamond | Lean Startup |
| --- | --- | --- | --- |
| Exploration | complex | discover, define | search for the problem |
| Validation | complicated | develop | test of the solution |
| Delivery | clear | deliver | scaling |

- The correspondences are approximate: each framework was stated for organizations, and none for the attention of one person.
- No rule of `horai` reads the Stacey matrix, VUCA, the distinction between tame and wicked problems, the structure of Simon, or the execution loops.

## Sources

- [snowden2007] ○ Snowden and Boone, "A leader's framework for decision making", *Harvard Business Review*, 85(11), 2007, pp. 68–76
- [designcouncil2005] ○ Design Council, "The Double Diamond", 2005
- [ries2011] ○ Ries, *The Lean Startup*, Crown Business, 2011
- [cynefin-co] [thecynefin.co — About the Cynefin Framework](https://thecynefin.co/about-us/about-cynefin-framework/)
- [lemonlearning] [Lemon Learning — Cynefin framework](https://lemonlearning.com/fr/blog/framework-cynefin)
- [csps-efpc] [CSPS-EFPC — Lead Cynefin](https://www.csps-efpc.gc.ca/tools/jobaids/lead-cynefin-fra.aspx)
- [acsoe] [ACSOE — Cynefin model](https://www.acsoe.com/modele-cynefin/)
- [si-labs] [Si-labs — Cynefin framework](https://www.si-labs.com/en/articles/cynefin-framework/)
- [praxis-stacey] [Praxis Framework - Stacey Matrix](https://www.praxisframework.org/en/library/stacey-matrix)
- [csf-stacey] [Complex Systems Frameworks - Stacey matrix](https://www.complexsystemsframeworks.ca/framework/stacey-matrix/)
- [preplounge-stacey] [PrepLounge - Stacey matrix](https://www.preplounge.com/en/case-interview-basics/the-stacey-matrix)
- [opl-stacey] [Open Practice Library - Stacey matrix](https://openpracticelibrary.com/practice/stacey-matrix/)
- [learnovative] [Learnovative — Stacey matrix versus Cynefin framework](https://www.learnovative.com/stacey-matrix-vs-cynefin-framework/)
- [leaderfactor] [LeaderFactor — Decision-making framework](https://www.leaderfactor.com/learn/decision-making-framework/)
- [iapm] [IAPM — Choosing the right project management approach](https://www.iapm.net/en/blog/choosing-the-right-project-management-approach/)
- [aglx-ooda] [AGLX — The new killer app: the OODA loop and the Cynefin framework](https://www.aglx.com/aglx-thinking/the-new-killer-app-the-ooda-loop-and-cynefin-framework-part-i/)
- [mdpi] [MDPI](https://www.mdpi.com/2076-3417/12/9/4157)
- [mds] [MDS — Decision-making frameworks](https://www.mds.co/blog/decision-making-frameworks)
- [offlight] [Offlight work — Decision-making models](https://blog.offlight.work/post/decision-making-models)
- [cynefin-ooda] [thecynefin.co — The OODA loop Cynefin](https://thecynefin.co/the-ooda-loop-cynefin/)
- [brieflands] [BriefLands](https://brieflands.com/journals/apid/articles/112456)
- [rg-wicked] [ResearchGate - Interpreting the distinction between Wicked and tame problems through the cybernetic concepts of variety and constraint](https://www.researchgate.net/publication/381608525_Tame_Problems_Wicked_Possibilities_Interpreting_the_Distinction_between_Wicked_and_Tame_Problems_through_the_Cybernetic_Concepts_of_Variety_and_Constraint)
- [rightquestions-wicked] [The Right Questions - Wicked versus Tame and critical issues](https://therightquestions.co/wicked-problems-vs-tame-and-critical-issues/)
- [hbr-vuca] [Harvard Business Review (HBR) - What VUCA really means for you](https://hbr.org/2014/01/what-vuca-really-means-for-you)
- [lucid-vuca] [Lucid - What is VUCA](https://lucid.co/blog/what-is-VUCA)
- [ebsco-vuca] [EBSCO - Volatility, uncertainty, complexity and ambiguity VUCA](https://www.ebsco.com/research-starters/politics-and-government/volatility-uncertainty-complexity-and-ambiguity-vuca/)
- [vuca-world] [VUCA World](https://www.vuca-world.org/)
- [mutomorro] [Mutomoro - VUCA Prime](https://mutomorro.com/tools/vuca-prime)
- [d-labs] [D-LABS - VUCA opportunities and risks](https://www.d-labs.com/en/blog/vuca_opportunities_and_risks.html)
- [umbrex-vuca] [Umbrex - VUCA framework](https://umbrex.com/resources/frameworks/project-management-frameworks/vuca-framework/) ==TODO: very complete survey of the frameworks==
- [rg-ill-structured] [ResearchGate - The structure of ill-structured and well-structured problems revisited](https://www.researchgate.net/publication/284077688_The_Structure_of_Ill-Structured_and_Well-Structured_Problems_Revisited)
- [quizlet-structure] [Quizlet - Differences between well-structured and ill-structured problems](https://quizlet.com/study-guides/differences-between-well-structured-and-ill-structured-probl-1daa6274-fad9-467a-aafb-b9b06dd794bd)
- [serc-structure] [SERC Carleton - Well versus Ill](https://serc.carleton.edu/sp/library/quantitative_writing/wellversusill)
- [yorku-structure] [YORKU - Cogsci92 Problem Structure](https://www.yorku.ca/vgoel/reprints/cogsci92_PS.pdf)
