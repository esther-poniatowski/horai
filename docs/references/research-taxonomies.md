---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Research taxonomies
  - Pasteur's quadrant
  - Technology Readiness Levels
  - Epistemic depth
---
# Research taxonomies

Among the taxonomies and methodologies stated in [problem typologies](problem-typologies.md), several formal taxonomies are specifically designed to classify research problems, scientific inquiry, and knowledge production, helping researchers match their questions to the appropriate methodology and funding goals.

| Taxonomy                  | Primary axis of classification                       | Best used for                                                                                        |
| ------------------------- | ---------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Pasteur's Quadrant        | fundamental understanding vs. practical utility      | positioning R&D strategy, grant proposals, academic-industry partnerships                            |
| Epistemic Depth           | exploratory → descriptive → explanatory → evaluative | selecting the exact research design, statistical methods, and sampling strategy                      |
| Simon's Problem Structure | well-structured vs. ill-structured problem spaces    | determining whether a problem can be solved algorithmically or requires heuristic, iterative framing |

Simon's problem structure is stated in the note on [problem typologies](problem-typologies.md).

## Pasteur's Quadrant (Stokes' Model)

*Origin*: introduced by political scientist Donald E. Stokes in his 1997 book [Pasteur's Quadrant: Basic Science and Technological Innovation](https://www.brookings.edu/books/pasteurs-quadrant/) [wikipedia-pasteur] [rg-stokes] [rndtoday-pasteur] [goodreads-pasteur].

*Goal*: classify scientific research. It challenges the traditional post-WWII linear model (pioneered by Vannevar Bush) which claimed that basic and applied science sit on opposite ends of a single spectrum.

*Categorization*: The framework plots research along two axes:

- **Quest for fundamental understanding** (Low/No vs. High/Yes)
- **Consideration of use** (Low/No vs. High/Yes)

It yields a 2x2 matrix:

| Quadrant                       | Axes                                           | Characteristics                                                                                                                        | Model figure  |
| ------------------------------ | ---------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ------------- |
| Use-Inspired Basic Research    | high understanding + high consideration of use | seeks deep, fundamental scientific breakthroughs while simultaneously being driven by urgent practical societal or commercial problems | Louis Pasteur |
| Pure Basic Research            | high understanding + low consideration of use  | seeks pure discovery to expand human knowledge and formulate universal laws, with no immediate practical application                   | Niels Bohr    |
| Pure Applied Research          | low understanding + high consideration of use  | aims at building a specific device or solution, without advancing core theory                                                          | Thomas Edison |
| Tinkering / Unfocused Research | low understanding + low consideration of use   | unfocused activity or low-level empirical observation that neither builds general scientific theory nor yields practical utility       |               |

## Technology Readiness Levels (TRL)

*Origin*: developed by NASA in the 1970s, the system is now widely used across defense, space agencies, and European Union innovation programs [nasa-trl] [ised-trl] [masscec-trl] [ukri-trl] [euraxess-trl] [horizon-europe-trl].

*Categorization*: TRL is a 1-to-9 scale that classifies R&D problems by maturity:

| Stage | Characteristics                                                          | Examples stages                                              |
| ----- | ------------------------------------------------------------------------ | ------------------------------------------------------------ |
| TRL 1 | basic principles observed and reported                                   | scientific research begins transitioning to applied research |
| TRL 2 | technology concept or application formulated                             | speculative ideas with little or no experimental proof       |
| TRL 3 | analytical and experimental proof of concept                             | active R&D, lab studies, and proof-of-concept models         |
| TRL 4 | component or basic validation in a laboratory environment                | alpha prototypes or integrated lab pieces                    |
| TRL 5 | component or basic validation in a relevant or simulated environment     | beta prototypes, breadboard testing                          |
| TRL 6 | system model or prototype demonstration in a relevant/lab environment    | fully functional prototype                                   |
| TRL 7 | system prototype demonstration in an operational environment             | field testing                                                |
| TRL 8 | actual technology completed and qualified through test and demonstration | pre-commercial or flight-qualified                           |
| TRL 9 | actual technology proven through successful mission                      | real-life operational deployment                             |

Breakdown by phase:

- **TRL 1–3 (Basic Research & Proof of Concept):** focused on scientific discovery and initial lab validation.
- **TRL 4–7 (Technology Development & Prototyping):** often called the "technology valley of death," where lab ideas are scaled up into operational prototypes.
- **TRL 8–9 (Deployment & Commercialization):** systems are fully qualified, certified, and deployed in real-world or mission environments.

## Epistemic Depth & Inquiry

In academic methodology, research problems are classified along independent axes depending on what kind of knowledge gap exists [thesisai-types] [rg-taxonomy-studies] [indeed-problem] [projectguru-problem]:

| Type of problem      | Goal                                                                                                                                 |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| Exploratory          | when a phenomenon is poorly understood or newly emerging, mapping the territory, identify variables, and generate hypotheses         |
| Descriptive          | accurately measuring characteristics without manipulating the environment                                                            |
| Relational           | identifying correlations and patterns between variables                                                                              |
| Explanatory (Causal) | proving why a phenomenon happens by isolating cause-and-effect relationships through controlled experiments or longitudinal modeling |
| Translational        | turning lab discoveries into clinical guidelines                                                                                     |
| Implementation       | studying how policies and interventions succeed in messy real-world settings                                                         |
| Evaluative           | judging the merit or effectiveness of a program, policy or intervention against stated criteria                                       |

## Bearing on `horai`

- No rule of `horai` reads these taxonomies.
- The [phases of research](research-phases.md) type the state of knowledge of one project, whereas these taxonomies type the aim of research (Pasteur's quadrant), the maturity of a technology (TRL) and the kind of knowledge gap (epistemic depth).

## Sources

- [wikipedia-pasteur] [Wikipedia - Pasteur's quadrant](https://en.wikipedia.org/wiki/Pasteur%27s_quadrant)
- [rg-stokes] [ResearchGate - Stokes' quadrant model of scientific research](https://www.researchgate.net/figure/Stokess-quadrant-model-of-scientific-research-Source-Pasteurs-Quadrant-Basic-Science_fig1_258153619)
- [rndtoday-pasteur] [R&D today - Pasteur's quadrant](https://www.rndtoday.co.uk/theme-editor-blog/pasteurs-quadrant-a-wonderful-example-of-kiss/)
- [goodreads-pasteur] [GoodReads - Pasteur's Quadrant](https://www.goodreads.com/book/show/701167.Pasteur_s_Quadrant)
- [nasa-trl] [NASA - Technology Readiness Levels](https://www.nasa.gov/directorates/somd/space-communications-navigation-program/technology-readiness-levels/)
- [ised-trl] [ISED/ISDE - Technology Readiness Levels](https://ised-isde.canada.ca/site/innovation-canada/en/technology-readiness-levels)
- [masscec-trl] [MASSCEC - Technology Market TRL](https://www.masscec.com/masscec-funding/technology-market/trl)
- [ukri-trl] [UKRI - Eligibility of Technology Readiness Levels TRL](https://www.ukri.org/councils/stfc/guidance-for-applicants/check-if-youre-eligible-for-funding/eligibility-of-technology-readiness-levels-trl/)
- [euraxess-trl] [EURAXESS - Manual scientific entrepreneurship](https://euraxess.ec.europa.eu/career-development/researchers/manual-scientific-entrepreneurship/major-steps/trl)
- [horizon-europe-trl] [Horizon Europe - L'échelle TRL](https://www.horizon-europe.gouv.fr/l-echelle-trl-38806)
- [thesisai-types] [ThesisAI - Types of research](https://www.thesisai.io/cs/blog/types-of-research/)
- [rg-taxonomy-studies] [ResearchGate - A model for the taxonomy of research studies: a practical guide to knowledge production and knowledge management](https://www.researchgate.net/publication/351612031_A_Model_for_the_Taxonomy_of_Research_Studies_A_Practical_Guide_to_Knowledge_Production_and_Knowledge_Management) ==TODO: Use in gnomon==
- [indeed-problem] [Indeed - Research problem](https://ca.indeed.com/career-advice/career-development/research-problem)
- [projectguru-problem] [Project Guru - Research problems, types and example](https://www.projectguru.in/research-problem-types-and-example/) ==TODO: Use in gnomon==
