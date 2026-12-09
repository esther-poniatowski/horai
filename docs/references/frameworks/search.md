---
tags:
  - reference
index: "[Frameworks](docs/references/frameworks/_index.md)"
aliases:
  - Search of the frameworks
---
# Search of the frameworks

> [!QUESTION] Goal: which frameworks does the protocol of inclusion admit, from which sources and search terms, so that the completeness of the inventory can be assessed?

This note records the search run on 2026-11-22 under the protocol of inclusion of the [fundamental questions](../questions.md), section "Inclusion of the frameworks", against the list of about 25 frameworks ratified before it. Its verdicts are provisional until each admitted framework is read in its primary source.

Conventions of the note:

- The question identifiers refer to the questions as they stood on 2026-11-22, before the question D13 was added: Q0, O1 to O9, D1 to D12 and R1.
- "Thin" marks an admission that rests on one weak answer, usually a single attribute under O8.
- "(from memory, unchecked)" marks a claim that no query of this search confirmed.
- The descriptions of candidates come from the summaries returned by the search tools, not from the primary sources. The question mapping of each candidate is therefore provisional.

## 1. Protocol as run

### 1.1 Sources used for every domain

| Kind of source required by the protocol | Source used in this run | Limitation |
| --- | --- | --- |
| Standards bodies | ISO (TC 258, JTC 1), PMI, AXELOS and PeopleCert, IPMA, APM, CEN and DIN, SAE, OMG, ISACA, IFRS Foundation, UN Statistics Division, OECD, reached through web search | The search tool returns a model summary of the result pages, not the standards themselves |
| Guides published by the authors | Official sites reached through web search (kanban.university, scrum.org, agilebusiness.org, pm2.europa.eu, hermes.admin.ch, bulletjournal.com, markforster.squarespace.com, theoryofchange.org, aiai.ed.ac.uk) | Same as above |
| Bibliographic databases | Consensus (index over Semantic Scholar, OpenAlex and PubMed) | Google Scholar is not reachable by an automated client, so Consensus replaced it; the free plan returns only the first page of results, and two queries hit the rate limit |
| Practitioner literature | Web search over practitioner sites, plus one fetch of the Wikipedia article on time management | Summaries mix official and secondary pages |

### 1.2 Sources and terms per domain

| Domain | Sources searched | Search terms (abridged; the exact strings are in the log) |
| --- | --- | --- |
| Project management | ISO TC 258; PMI standards; IPMA; AXELOS; APM; European Commission (PM²); Swiss federal HERMES; DIN; ISO/IEC/IEEE JTC 1 SC 7; Lean Construction Institute; Consensus | ISO 21500 family; ICB4, PEB; PMI portfolio, program, earned value standards; MSP, MoP, P3O, M_o_R; PM²; APM Body of Knowledge; Last Planner; reference class forecasting; spiral model, rolling wave, Stage-Gate; estimation methods (COCOMO, Wideband Delphi, planning poker, evidence-based scheduling); ISO 21511, HERMES, DIN 69901; ISO/IEC/IEEE 15288 |
| Agile and flow | scrum.org; kanban.university; Agile Business Consortium; author books (Beck, Reinertsen, Poppendieck, Vacanti); practitioner comparisons; Consensus | DSDM, MoSCoW, timeboxing; XP planning game; LeSS, Nexus, Disciplined Agile, Scrum@Scale; product development flow; Kanban Method and Kanban Maturity Model; Evidence-Based Management; lean software development; NoEstimates, Monte Carlo forecasting; Crystal, FDD, RUP, OpenUP; Agile-Stage-Gate; agile methods for academic research |
| Personal organization | Author sites and books (Forster, Carroll, Covey, Moran, Meier, Knapp); Wikipedia article on time management; Consensus | Autofocus, Do It Tomorrow; Bullet Journal; First Things First, Quadrant II; 12 Week Year, Agile Results, Zen To Done, Make Time; weekly review, Franklin Planner; review of time-management models |
| Objectives and results | Author books (Akao, McChesney, Earl, Adzic, Basili, Drucker); UNDG; Center for Theory of Change; psychology journals | Hoshin Kanri, catchball; 4DX; Outcome Mapping; Theory of Change; UNDG RBM handbook; GQM, GQM+Strategies; impact mapping; MBO, OGSM, V2MOM; goal-setting theory, implementation intentions, mental contrasting |
| Operations and maintenance | SAE; ISO; ISACA; DORA; SEI; ASCM practitioner material | RCM, SAE JA1011; ISO 55000, TPM; ISO/IEC 20000-1, COBIT, VeriSM, DORA metrics; technical debt; Lehman laws; S&OP, MRP II, capacity requirements planning |
| Accounting and capital | HBS and author books (Kaplan, Corbett, Hope, Maskell); IFRS Foundation; UN Statistics Division; EU MERITUM | time-driven ABC, practical capacity; throughput accounting; six capitals; ICATUS, HETUS; Beyond Budgeting, zero-based budgeting; Skandia Navigator, Intangible Assets Monitor, MERITUM; lean accounting, box score |
| Modeling of functions | US Air Force and NASA reports; OMG; AIAI Edinburgh; University of Toronto; author books (Steward, Eppinger, Rother, Checkland) | IDEF3, SADT; BPMN, workflow patterns, Petri nets; design structure matrix; TOVE, Enterprise Ontology, PSL; value stream mapping, SIPOC, ArchiMate; Soft Systems Methodology, Viable System Model |
| Typologies of problems | Journals of project management and organization theory; OECD; Consensus | goals-and-methods matrix, Obeng; NTCP diamond; uncertainty, ambiguity and complexity; Thompson, Perrow; Heifetz, post-normal science, Ackoff; Boehm and Turner home grounds; Walker uncertainty matrix, Knight, Frascati Manual; Jonassen; contingency typologies of projects; Kepner-Tregoe, AHP; Lean Startup, double diamond |
| Theories (across domains) | Operations research and economics literature; Consensus | single-machine scheduling (Smith, Jackson, Moore-Hodgson); Gittins index, real options; Pandora's box, optimal stopping, Brooks's law; planning fallacy; temporal motivation theory |

### 1.3 Reading of the admission criterion applied in this run

The criterion admits a framework that prescribes an answer to at least one question of layers 1 to 3, and a theory that establishes a result on one of them. Five operational rules were needed to apply it to the candidates. Each rule is a design choice inferred by this run, and each is reported as a gap in section 5.

1. **Typologies.** A typology is admitted when it assigns a property to an entity of layer 1, such as an end, an output or a unit of work, because O8 asks which properties of the entities the rules read. A typology that classifies only the environment of an organization answers Q0 alone and is excluded (gap G2).
2. **Variants.** A candidate that renames, scales or specializes a listed framework is marked as a variant of it and proposed for reading inside the note of that framework (gap G4).
3. **Competence and maturity models.** A model that prescribes the competences of a manager or the maturity levels of an organization prescribes no answer about the work, and is excluded (gap G5).
4. **Vocabularies and generic formalisms.** A vocabulary standard or a notation without prescribed content, such as Petri nets, is excluded from the inventory; a vocabulary is routed to the concordance (gap G6, G8).
5. **Empirical results and reviews.** A measured result, a meta-analysis or a literature review is outside this protocol, which covers frameworks and theories, and is routed to `empirical-results/` or used as a source of further candidates (gap G7).

## 2. Log of queries

All queries ran on 2026-11-22. "Web search" denotes the web search tool of the agent; the target names the body or author sought. Candidates already in the ratified list are not repeated in the last column.

| # | Source | Terms | Candidates surfaced |
| --- | --- | --- | --- |
| 1 | Web search; target ISO TC 258 | ISO 21502 21503 21504 project programme portfolio management guidance standard | ISO 21500:2021, 21502:2020, 21503:2022, 21504:2022, 21505, 21506:2024, 21513:2026, 21514 (in development) |
| 2 | Web search; target IPMA | IPMA Individual Competence Baseline ICB4 Project Excellence Baseline | ICB4, PEB, OCB, IPMA Delta |
| 3 | Web search; target PMI | PMI Standard for Portfolio Management Standard for Program Management Standard for Earned Value Management | PMI portfolio (4th, 5th in development), program (5th), EVM standards; ISO 21508 |
| 4 | Web search; target AXELOS, PeopleCert | AXELOS PeopleCert MSP Managing Successful Programmes MoP Management of Portfolios P3O MoR | MSP 5th ed., MoP, P3O, M_o_R, PRINCE2 Agile, P3M3 |
| 5 | Web search; target European Commission | PM² project management methodology European Commission guide openPM2 | PM² Guide 3.1, PM²-Agile, PM² Programme, PM² Portfolio |
| 6 | Web search; target APM | APM Body of Knowledge 7th edition project management framework contents | APM BoK 7th and 8th editions |
| 7 | Web search; target Lean Construction Institute | Last Planner System Ballard look-ahead planning weekly work plan percent plan complete | Last Planner System |
| 8 | Web search; practitioner and PMI library | reference class forecasting Flyvbjerg method planning fallacy outside view | reference class forecasting; inside and outside view |
| 9 | Web search; target Agile Business Consortium | DSDM Agile Project Framework handbook MoSCoW prioritisation timeboxing Agile Business Consortium | DSDM Agile Project Framework, MoSCoW, timeboxing |
| 10 | Web search; author books | Extreme Programming Beck planning game release planning iteration planning yesterday's weather | XP and its planning game |
| 11 | Web search; practitioner and academic comparisons | Large-Scale Scrum LeSS Nexus Disciplined Agile Scrum@Scale scaling frameworks comparison | LeSS, Nexus, Scrum@Scale, Disciplined Agile |
| 12 | Web search; author book | Reinertsen Principles of Product Development Flow queues WIP cost of delay batch size principles | Principles of Product Development Flow |
| 13 | Web search; target Kanban University | Kanban Guide Anderson Kanban Method Kanban Maturity Model service delivery cadences | Kanban Method, Official Kanban Guide, Kanban Maturity Model |
| 14 | Web search; target Scrum.org | Evidence-Based Management guide Scrum.org key value areas goals | Evidence-Based Management |
| 15 | Web search; author book | Poppendieck Lean Software Development seven principles eliminate waste decide as late as possible | Lean Software Development |
| 16 | Web search; practitioner literature | NoEstimates Duarte forecasting throughput Monte Carlo Vacanti Actionable Agile Metrics | Actionable Agile Metrics, #NoEstimates |
| 17 | Web search; author site | Mark Forster Autofocus system "Do It Tomorrow" closed list time management method | Do It Tomorrow, Autofocus, Final Version Perfected, Simple Scanning |
| 18 | Web search; author site | Bullet Journal method Ryder Carroll rapid logging migration monthly log | Bullet Journal |
| 19 | Web search; author book | Covey First Things First time management matrix quadrant II weekly planning roles goals big rocks | First Things First |
| 20 | Web search; practitioner literature | "12 Week Year" Moran OR "Agile Results" Meier OR "Zen To Done" OR "Make Time" Knapp personal productivity system | 12 Week Year, Agile Results (Zen To Done and Make Time not returned) |
| 21 | Web search; author book | Knapp Zeratsky "Make Time" highlight laser energy reflect daily system | Make Time |
| 22 | Web fetch; en.wikipedia.org/wiki/Time_management | list of named methods on the page | Ivy Lee method, Lakein ABC, Morgenstern numbering, Franklin Planner, PICK chart, MoSCoW |
| 23 | Web search; practitioner literature | Weekly review personal planning methods comparison GTD Covey Franklin Planner Hyrum Smith productivity pyramid | Full Focus Planner (Franklin Planner not returned) |
| 24 | Web search; author book and practitioner | Hoshin Kanri X-matrix catchball Akao policy deployment annual objectives | Hoshin Kanri |
| 25 | Web search; target FranklinCovey | 4 Disciplines of Execution wildly important goal lead measures scoreboard cadence of accountability | 4DX |
| 26 | Web search; target IDRC | Outcome Mapping IDRC Earl Carden Smutylo boundary partners progress markers; Theory of Change; UNDG Results-Based Management handbook | Outcome Mapping |
| 27 | Web search; author papers | Goal Question Metric Basili GQM+Strategies; impact mapping Adzic goals actors impacts deliverables | GQM, GQM+Strategies |
| 28 | Web search; author site | impact mapping Gojko Adzic goal actors impacts deliverables book | Impact Mapping |
| 29 | Web search; target UNDG | UNDG Results-Based Management Handbook 2011 harmonizing RBM concepts outputs outcomes impact | UNDG RBM Handbook 2011 |
| 30 | Web search; practitioner literature | Drucker management by objectives Odiorne MBO; OGSM objectives goals strategies measures; V2MOM | MBO, Odiorne MBO, OGSM (V2MOM not returned) |
| 31 | Web search; psychology journals | Locke Latham goal setting theory 2002 American Psychologist; Gollwitzer implementation intentions meta-analysis; Oettingen mental contrasting WOOP | goal-setting theory, implementation intentions, mental contrasting (WOOP not returned) |
| 32 | Web search; target SAE | reliability-centred maintenance SAE JA1011 Moubray RCM II seven questions | RCM, SAE JA1011, JA1012, RCM II |
| 33 | Web search; target ISO, JIPM | ISO 55000 asset management standard; Total Productive Maintenance Nakajima eight pillars autonomous maintenance | ISO 55000, TPM |
| 34 | Web search; target ISO, ISACA, DORA | ISO/IEC 20000-1 service management system; COBIT; VeriSM; DORA four key metrics DevOps capabilities | ISO/IEC 20000-1, COBIT, VeriSM, FitSM, DORA metrics |
| 35 | Web search; target SEI | technical debt management framework Kruchten Nord Ozkaya "Managing Technical Debt" 2019; Lehman laws of software evolution | Managing Technical Debt (Lehman laws only as bibliography) |
| 36 | Web search; target HBS | time-driven activity-based costing Kaplan Anderson capacity cost rate practical capacity | time-driven ABC |
| 37 | Web search; practitioner and author | throughput accounting Goldratt Corbett throughput operating expense investment decisions constraint | throughput accounting |
| 38 | Web search; target IFRS Foundation | International Integrated Reporting Framework six capitals financial manufactured intellectual human social natural | International `<IR>` Framework |
| 39 | Web search; target UN Statistics Division | ICATUS 2016 International Classification of Activities for Time-Use Statistics UN; HETUS activity coding list | ICATUS 2016, HETUS 2008 coding list |
| 40 | Web search; target ACCA, BBRT | Beyond Budgeting principles rolling forecasts Hope Fraser; zero-based budgeting Pyhrr decision packages | Beyond Budgeting, zero-based budgeting (Pyhrr not returned) |
| 41 | Web search; academic | Skandia Navigator Edvinsson; Sveiby Intangible Assets Monitor; MERITUM guidelines intellectual capital measurement | Skandia Navigator, Intangible Assets Monitor, MERITUM Guidelines |
| 42 | Web search; author book | lean accounting value stream costing box score Maskell; personal time budget accounting method | lean accounting (no personal time budget method returned) |
| 43 | Web search; US Air Force, NASA | IDEF family IDEF3 process description capture method; SADT Ross; relation to IDEF0 | IDEF3, SADT |
| 44 | Web search; target OMG | BPMN 2.0 OMG specification activity event gateway; Workflow Patterns van der Aalst; Petri nets process modeling | BPMN 2.0 (workflow patterns and Petri nets not returned) |
| 45 | Web search; author papers | design structure matrix Steward 1981 Eppinger Browning task dependencies sequencing partitioning | design structure matrix |
| 46 | Web search; AIAI, Toronto | TOVE enterprise ontology Fox activity resource time ontology; Enterprise Ontology Uschold AIAI; Process Specification Language ISO 18629 | Enterprise Ontology, TOVE (PSL not returned) |
| 47 | Web search; academic and practitioner | Turner Cochrane 1993 goals-and-methods matrix project types; Obeng painting by numbers quest movie fog | goals-and-methods matrix, Obeng's four types |
| 48 | Web search; author book | Shenhar Dvir Reinventing Project Management diamond model novelty technology complexity pace NTCP | NTCP diamond |
| 49 | Web search; journal | Pich Loch De Meyer 2002 On uncertainty ambiguity and complexity in project management instructionism learning selectionism | Pich, Loch and De Meyer 2002 |
| 50 | Web search; organization theory | Thompson 1967 pooled sequential reciprocal interdependence coordination standardization plan mutual adjustment; Perrow technology typology task variability analyzability | Thompson interdependence, Perrow technology typology |
| 51 | Web search; academic and practitioner | Heifetz technical problems versus adaptive challenges; Funtowicz Ravetz post-normal science system uncertainty decision stakes; Ackoff messes problems puzzles | adaptive challenges, post-normal science, messes |
| 52 | Web search; author book | Boehm Turner "Balancing Agility and Discipline" home grounds five factors size criticality dynamism personnel culture | home grounds |
| 53 | Web search; academic | Walker Harremoës levels of uncertainty location nature 2003 uncertainty matrix; Knight risk uncertainty profit; Frascati Manual basic applied research experimental development | Walker uncertainty matrix, Knight (Frascati not returned) |
| 54 | Web search; operations research | single machine scheduling Smith's rule weighted shortest processing time earliest due date Jackson Moore-Hodgson Pinedo textbook | Smith's rule, EDD |
| 55 | Web search; economics and statistics | Gittins index multi-armed bandit optimal allocation research projects; real options R&D project abandonment decision | Gittins index, real options in R&D |
| 56 | Consensus | personal time management behaviours planning prioritization review of models | Claessens 2007, Tag 2026, Soliz Estrada 2011, Dmytryshyn 2022, Wolters 2025, Piddiachyi 2024, Aeon 2021, Macan 1994 |
| 57 | Consensus | project typology contingency theory selecting project management approach by project type | failed: rate limit; rerun as 66 |
| 58 | Consensus | temporal motivation theory procrastination Steel; planning fallacy task completion time predictions Buehler | failed: rate limit; rerun as 67 and 79 |
| 59 | Web search; target OECD | Frascati Manual 2015 OECD definitions basic research applied research experimental development five criteria novelty uncertainty | Frascati Manual 2015 |
| 60 | Web search; academic | Lehman laws of software evolution continuing change increasing complexity E-type programs | Lehman laws |
| 61 | Web search; practitioner and academic | software cost estimation methods COCOMO II Wideband Delphi planning poker evidence-based scheduling Spolsky | COCOMO II, Wideband Delphi, planning poker (evidence-based scheduling not returned) |
| 62 | Web search; author papers | Boehm spiral model risk-driven; rolling wave planning; Stage-Gate next generation agile-stage-gate hybrid Cooper | spiral model (rolling wave and Stage-Gate not returned) |
| 63 | Web search; Center for Theory of Change | Theory of Change method Weiss 1995 backwards mapping preconditions; Center for Theory of Change | Theory of Change |
| 64 | Web search; academic and practitioner | project management framework for academic research projects researchers agile research method planning scientific projects | Scrum for science (Heliyon 2019), ScrumAdemia, The Turing Way chapter, lean-hybrid research framework |
| 65 | Web search; author papers | Cooper Agile-Stage-Gate hybrid model sprints within stages 2016 Research-Technology Management | Agile-Stage-Gate |
| 66 | Consensus | project typology contingency theory selecting project management approach by project type | Shenhar 1996, 1998, 2001; Loch 2024; Boonstra 2023; Howell 2009; Zwikael 2026; Mirzaei 2024; Silvius-Zuchi 2026; Thesing 2021; Hanisch 2012 |
| 67 | Consensus | planning fallacy task completion time underestimation theory | Buehler 1994, 2010; Roy 2005; Brunnermeier 2008; Kruger and Evans; Wiese 2016; Halkjelsvik 2026; Ahmetoglu 2025 |
| 68 | Web search; practitioner | Cockburn Crystal Clear methodology; Feature-Driven Development; Rational Unified Process phases iterations; OpenUP | RUP, OpenUP, Crystal Clear and FDD (named only) |
| 69 | Web search; practitioner | Sales and Operations Planning; MRP II manufacturing resource planning capacity requirements planning; APICS planning hierarchy master production schedule | MRP II planning hierarchy, S&OP, rough-cut capacity planning, CRP |
| 70 | Web search; practitioner and PMI library | Kepner-Tregoe situation appraisal seriousness urgency growth prioritize concerns; Saaty AHP project prioritization | Kepner-Tregoe situation appraisal, AHP |
| 71 | Web search; academic | Jonassen typology of problems well-structured ill-structured eleven types "Toward a design theory of problem solving" | Jonassen typology |
| 72 | Web search; author and Design Council | Eric Ries Lean Startup build measure learn pivot persevere; double diamond Design Council discover define develop deliver | Lean Startup, double diamond (both already in the typologies note) |
| 73 | Web search; ISO, Swiss federal, DIN | ISO 21511 work breakdown structures; HERMES Swiss project management method; DIN 69901 Projektmanagement | HERMES, DIN 69901, V-Modell XT (ISO 21511 not returned) |
| 74 | Web search; economics | Weitzman Pandora's box optimal search; optimal stopping project termination kill decision R&D; Brooks's law adding manpower late project | Pandora's rule (Brooks's law not returned) |
| 75 | Web search; ISO/IEC/IEEE | ISO/IEC/IEEE 15288 system life cycle processes technical management processes project planning decision management | ISO/IEC/IEEE 15288:2023, 16326:2019, 24748-4:2016 |
| 76 | Web search; author book | value stream mapping Rother Shook Learning to See; SIPOC; ArchiMate business layer process function | value stream mapping (SIPOC and ArchiMate not returned) |
| 77 | Web search; academic | Checkland Soft Systems Methodology CATWOE root definition; Beer Viable System Model systems 1-5 | Soft Systems Methodology (Viable System Model not returned) |
| 78 | Consensus | temporal motivation theory procrastination expectancy value delay | Steel 2007; temporal motivation theory |

Totals: 78 queries attempted (71 web searches, 1 web fetch, 6 Consensus searches), of which 76 returned results and 2 failed on the rate limit of Consensus and were rerun.

## 3. Candidates and verdicts

Each table gives, for every candidate not already in the ratified list: the verdict, its reason under the criterion, the questions that the candidate would answer, the primary source, and its relation to the list. "Variant" and "duplicate" candidates are recorded once, with the listed framework that holds them.

### 3.1 Project management

| Candidate | Verdict | Reason | Questions | Primary source | Relation to the list |
| --- | --- | --- | --- | --- | --- |
| ISO 21500 | Admitted | defines project, programme and portfolio and their governance roles | O1, O4 | ISO 21500:2021, *Project, programme and portfolio management — Context and concepts* | new |
| ISO 21502 | Admitted | prescribes practices for managing a project from inception to completion, focused on benefits | O2, O4, O9, D1, D12 | ISO 21502:2020, *Guidance on project management* | new; neighbour of PMBOK |
| ISO 21503 | Admitted (thin) | prescribes concepts, roles and practices of a programme, and states that it gives no processes | O1, O4 | ISO 21503:2022 | new |
| ISO 21504 | Admitted | prescribes the management of a portfolio of projects and programmes | D4 | ISO 21504:2022 | new |
| ISO 21505 | Admitted (thin) | prescribes governance roles | O1 | ISO 21505 (2017, from memory, unchecked) | new |
| ISO 21506 | Excluded | vocabulary; defines terms and prescribes no answer; routed to the concordance | none | ISO 21506:2024 | not applicable |
| ISO 21508 | Admitted | prescribes earned value measures of progress | O8, R1, D12 | ISO 21508 (2018, from memory, unchecked) | duplicate in substance of the PMI standard on earned value below |
| ISO 21511 | Admitted (from memory, unchecked; query 73 did not return it) | prescribes a work breakdown structure | O4 | ISO 21511:2018 (from memory, unchecked) | overlaps the WBS treatment in the note on work decomposition |
| ISO 21513 | Admitted | prescribes post-project and post-programme evaluation | D12 | ISO 21513:2026 | new |
| PMI *Standard for Portfolio Management* | Admitted | prescribes portfolio management | D4 | PMI, 4th edition (5th in development) | sibling of PMBOK; whether the ratified "PMBOK" covers it is gap G12 |
| PMI *Standard for Program Management* | Admitted | prescribes programme management, including benefits | O2, O4 | PMI, 5th edition | sibling of PMBOK (gap G12) |
| PMI *Standard for Earned Value Management* | Admitted | prescribes earned value management | O8, R1, D12 | PMI standard (edition not identified) | duplicate in substance of ISO 21508 |
| IPMA ICB4 | Excluded | prescribes the competences of an individual, not answers about the work | none | IPMA, *Individual Competence Baseline* 4.0, 2015 | not applicable (gap G5) |
| IPMA PEB and OCB | Excluded | assessment models of project excellence and of organisational competence | none | IPMA PEB 1.0, 2016; IPMA OCB | not applicable (gap G5) |
| P3M3 | Excluded | maturity model | none | AXELOS P3M3 | not applicable (gap G5) |
| MSP | Admitted | prescribes programmes by benefits, tranches and projects | O2, O4, D1, D12 | AXELOS, *Managing Successful Programmes*, 5th edition | sibling of PRINCE2 |
| MoP | Admitted | prescribes the management of a portfolio | D4 | AXELOS, *Management of Portfolios* (2011, from memory, unchecked) | new |
| P3O | Admitted (thin) | prescribes the roles of portfolio, programme and project offices | O1 | AXELOS, *P3O* (2013, from memory, unchecked) | new |
| M_o_R | Admitted | prescribes the identification and control of risk to objectives | O8, D12 | AXELOS, *Management of Risk* (4th edition, 2022, from memory, unchecked) | overlaps ISO 31000 in the note on risk and uncertainty |
| PRINCE2 Agile | Variant | PRINCE2 combined with agile delivery | as PRINCE2 | AXELOS, *PRINCE2 Agile* | variant of PRINCE2 |
| PM² | Admitted | prescribes governance, a life cycle of four phases, processes and artefacts | O1, O4, O9, R1 | European Commission, *PM² Project Management Methodology Guide* 3.1, 2023 | new |
| PM²-Agile, PM² Programme, PM² Portfolio | Variant | extensions of PM² | as PM² | pm2.europa.eu | variants of PM² |
| APM Body of Knowledge | Admitted | prescribes scheduling, cost planning and change control | D1, D3, D12 | APM, *APM Body of Knowledge*, 8th edition (7th edition 2019) | neighbour of PMBOK |
| Last Planner System | Admitted | prescribes four levels of planning (master, phase, lookahead, weekly), weekly commitment, the measure of percent plan complete and the analysis of missed commitments | D1, D7, R1, D12 | Ballard, *The Last Planner System of Production Control*, PhD thesis, University of Birmingham, 2000 | new |
| Reference class forecasting | Admitted | prescribes estimation from the distribution of a class of past projects | D3 | Flyvbjerg and COWI, guidance for the UK Department for Transport, 2004; Flyvbjerg, "From Nobel Prize to project management", 2006 (year from memory, unchecked) | grounded on the inside and outside model (theory T5) |
| HERMES | Admitted | prescribes scenarios, phases, modules and outcomes | O3, O4, O9 | Swiss Federal Administration, HERMES 2022 (hermes.admin.ch) | new |
| DIN 69901 | Admitted | prescribes a process model and a data model of project management | O4, R1 | DIN 69901 parts 1 to 5 (revision drafts of 2025) | new |
| V-Modell XT | Admitted (from memory, unchecked) | prescribes decision gates and tailoring (from memory, unchecked) | O4, O9 | German federal V-Modell XT (from memory, unchecked) | new |
| Spiral model | Admitted | prescribes risk-driven cycles and anchor point milestones | D1, D7, D12 | Boehm, "A Spiral Model of Software Development and Enhancement", *Computer*, 1988 | new |
| ISO/IEC/IEEE 15288 | Admitted | prescribes the processes of project planning (6.3.1) and decision management (6.3.3) | D1, D12, R1 | ISO/IEC/IEEE 15288:2023 | new; systems engineering lies outside the eight domains (gap G1) |
| ISO/IEC/IEEE 16326 | Admitted (thin) | prescribes the content of a project management plan | R1 | ISO/IEC/IEEE 16326:2019 | new |
| ISO/IEC/IEEE 24748-4 | Admitted (thin) | prescribes the content of a systems engineering management plan | R1 | ISO/IEC/IEEE 24748-4:2016 | variant of the 15288 family |
| Rolling wave planning | Duplicate (from memory, unchecked; query 62 did not return it) | a technique of PMBOK | D1 | PMBOK (from memory, unchecked) | inside PMBOK |
| Wideband Delphi | Admitted | prescribes estimation by rounds of individual estimates and discussion | D3 | Boehm, *Software Engineering Economics*, 1981 (from memory, unchecked) | new |
| COCOMO II | Admitted | prescribes parametric estimation from cost drivers | D3 | Boehm and colleagues, *Software Cost Estimation with COCOMO II*, 2000 (title from memory, unchecked) | new |
| Evidence-based scheduling | Admitted (from memory, unchecked; query 61 did not return it) | prescribes estimates calibrated on the recorded history of the estimator (from memory, unchecked) | D3, R1 | Spolsky, "Evidence Based Scheduling", 2007 (from memory, unchecked) | new |

### 3.2 Agile and flow

| Candidate | Verdict | Reason | Questions | Primary source | Relation to the list |
| --- | --- | --- | --- | --- | --- |
| Extreme Programming | Admitted | prescribes release and iteration planning, estimation of stories and the rule of yesterday's weather | D1, D2, D3, D7 | Beck and Fowler, *Planning Extreme Programming*, 2000; Beck, *Extreme Programming Explained*, 2nd edition, 2004 (from memory, unchecked) | new |
| DSDM Agile Project Framework | Admitted | prescribes MoSCoW prioritisation and timeboxing | D7, D8, D9 | Agile Business Consortium, *DSDM Agile Project Framework Handbook* | new |
| Nexus | Variant | Scrum for three to nine teams with an integration team | as Scrum | Scrum.org, *Nexus Guide* (from memory, unchecked) | variant of Scrum |
| LeSS | Variant | Scrum for several teams with one Product Owner and one Product Backlog | as Scrum | Larman and Vodde, *Large-Scale Scrum*, 2016 (from memory, unchecked) | variant of Scrum |
| Scrum@Scale | Variant | extension of Scrum | as Scrum | Sutherland, *Scrum@Scale Guide* (from memory, unchecked) | variant of Scrum |
| Disciplined Agile | Admitted | prescribes process goals with options chosen by context | O4, D1 | Ambler and Lines, *Choose Your WoW!*, PMI, 2020 (from memory, unchecked) | new |
| Principles of Product Development Flow | Admitted | prescribes the economics of queues, limits on work in progress, batch size and the cost of delay | O8, D5, D7, D8 | Reinertsen, *The Principles of Product Development Flow*, 2009 | primary source of the note on cost of delay |
| Kanban Method | Duplicate | the listed "Kanban" | as Kanban | Anderson, *Kanban*, 2010; Kanban University, *The Official Kanban Guide* | the list leaves open which of two guides "Kanban" designates (gap G13) |
| Kanban Maturity Model | Excluded | maturity model | none | Anderson and Bozheva, *Kanban Maturity Model*, 2019 | not applicable (gap G5) |
| Evidence-Based Management | Admitted | prescribes strategic, intermediate and immediate tactical goals and four Key Value Areas | O2, O8, D12 | Scrum.org, *Evidence-Based Management Guide*, 2024 | new |
| Lean Software Development | Admitted | prescribes deciding at the last responsible moment and options thinking | D7, D9 | Poppendieck and Poppendieck, *Lean Software Development*, 2003 | new |
| Actionable Agile Metrics | Admitted | prescribes flow metrics and Monte Carlo forecasts from throughput | D3, O8, R1 | Vacanti, *Actionable Agile Metrics for Predictability* (2015, from memory, unchecked) | new; neighbour of Kanban |
| #NoEstimates | Admitted | prescribes forecasting by counting items in place of estimating them | D3 | Duarte, *NoEstimates*, 2016 (from memory, unchecked) | new |
| Crystal Clear | Admitted (from memory, unchecked) | prescribes frequent delivery and reflection workshops (from memory, unchecked) | D1, D12 | Cockburn, *Crystal Clear*, 2004 (from memory, unchecked) | new |
| Feature-Driven Development | Admitted (from memory, unchecked) | prescribes a feature list and planning by feature (from memory, unchecked) | O4, D8 | Palmer and Felsing, *A Practical Guide to Feature-Driven Development*, 2002 (from memory, unchecked) | new |
| Rational Unified Process | Admitted | prescribes phases divided into timeboxed iterations that address the greatest risks first | O4, O5, D1, D8 | Kruchten, *The Rational Unified Process: An Introduction* (from memory, unchecked) | new |
| OpenUP | Variant | agile subset of RUP | as RUP | Eclipse Process Framework, OpenUP | variant of RUP |
| Planning poker | Admitted | prescribes estimation by simultaneous disclosure of estimates | D3 | Grenning, "Planning Poker", 2002; Cohn, *Agile Estimating and Planning*, 2005 (from memory, unchecked) | new |
| Agile-Stage-Gate | Variant | Stage-Gate with sprints inside the stages | as Stage-Gate | Cooper, "Agile–Stage-Gate Hybrids", *Research-Technology Management*, 59(1), 2016 | variant of Stage-Gate |
| Scrum for science; ScrumAdemia | Variant | Scrum adapted to research teams and to doctoral research | as Scrum | Heliyon case study, 2019 (PMC6441834); "Introducing ScrumAdemia", Cambridge, 2022 | variants of Scrum |
| The Turing Way, project management chapter | Excluded | secondary overview of methods; used as a source of further candidates | none | The Turing Way | not applicable |
| Lean Startup; double diamond | Duplicate | already stated in the note on problem typologies | as listed | Ries, 2011; Design Council, 2005 | inside the typologies |

### 3.3 Personal organization

| Candidate | Verdict | Reason | Questions | Primary source | Relation to the list |
| --- | --- | --- | --- | --- | --- |
| Do It Tomorrow | Admitted | prescribes a closed daily list, with new work deferred to the next day | D7, D8 | Forster, *Do It Tomorrow and Other Secrets of Time Management*, 2006 (year from memory, unchecked) | new |
| Autofocus and its long-list successors | Admitted | prescribes the choice of the next task by scanning one long list | D8 | Forster, blog posts at markforster.squarespace.com | new |
| Bullet Journal | Admitted | prescribes rapid logging, future, monthly and daily logs, and periodic migration | R1, D1, D9 | Carroll, *The Bullet Journal Method*, 2018 | new |
| First Things First | Admitted | prescribes roles, weekly goals per role, Quadrant II scheduling and the big rocks scheduled first | O1, O2, D1, D6, D8 | Covey, Merrill and Merrill, *First Things First*, 1994 | the urgency and importance matrix already appears in the course note as the Eisenhower matrix |
| Franklin Planner | Admitted | prescribes ABC priorities with numeric ranks, linked to long-term goals | O2, D8 | Smith, *The 10 Natural Laws of Successful Time and Life Management*, 1994 (from memory, unchecked) | new |
| Lakein ABC | Admitted | prescribes A, B, C priorities | D8 | Lakein, *How to Get Control of Your Time and Your Life*, 1973 | new |
| Ivy Lee method | Admitted | prescribes a short daily list worked in order of importance | D7, D8 | no primary text identified; transmitted as an anecdote (gap G10) | new |
| 12 Week Year | Admitted | prescribes a cycle of twelve weeks with weekly plans and weekly scores | O5, D1, R1 | Moran and Lennington, *The 12 Week Year*, 2013 | new |
| Agile Results | Admitted | prescribes three outcomes per day and per week, with weekly vision and reflection (outcome names from memory, unchecked) | D1, D7 | Meier, *Getting Results the Agile Way*, 2010 (title and year from memory, unchecked) | new |
| Make Time | Admitted | prescribes one daily Highlight, protection of attention, energy and nightly reflection | D6, D8, R1 | Knapp and Zeratsky, *Make Time*, 2018 | new |
| Zen To Done | Variant (from memory, unchecked; query 20 did not return it) | GTD reduced to habits and most important tasks | as GTD | Babauta, *Zen To Done*, 2008 (from memory, unchecked) | variant of Getting Things Done |
| Full Focus Planner | Admitted (thin, from memory, unchecked) | prescribes three daily and weekly priorities (from memory, unchecked) | D1, D7 | Hyatt, Full Focus Planner (from memory, unchecked) | new |
| Eat That Frog | Admitted (from memory, unchecked) | prescribes doing the hardest task first | D8 | Tracy, *Eat That Frog!*, 2001 (from memory, unchecked) | the law of Laborit in the course note states the same rule |
| Pomodoro Technique | Duplicate | already in the course note; its primary source is not yet read | D6 | Cirillo, *The Pomodoro Technique*, 2018 (from memory, unchecked) | inside the time-management course |
| Weekly review | Duplicate | a practice of Getting Things Done | D1, D12 | Allen | inside Getting Things Done |
| Soliz Estrada model | Admitted (thin) | prescribes an audit of time, then weekly and daily planning | D1, D2 | Soliz Estrada and colleagues, *Revista de Administração da UFSM*, 2011 | new; low uptake (gap G9) |
| Dmytryshyn system | Admitted (thin) | prescribes tracking of time, diagnosis of problems and repetition | R1, D12 | Dmytryshyn and colleagues, *Management*, 2022 | new; low uptake (gap G9) |
| Macan process model | Excluded | empirical model of time-management behaviours; routed to `empirical-results/` | none | Macan, *Journal of Applied Psychology*, 1994 | not applicable (gap G7) |
| Claessens review; Aeon meta-analysis; Wolters review | Excluded | reviews and meta-analysis; routed to `empirical-results/` | none | Claessens and colleagues, *Personnel Review*, 2007; Aeon and colleagues, *PLoS ONE*, 2021; Wolters and colleagues, 2025 | not applicable (gap G7) |
| Tag review; Piddiachyi review | Excluded | secondary reviews; the methods they name (GROW, 5S, Kaizen, "Energy Cycles", "Priority Outcomes", adaptive time management) were not assessed | none | Tag and colleagues, *Scholars Bulletin*, 2026; Piddiachyi, 2024 | sources for snowballing (gap G11) |

### 3.4 Objectives and results

| Candidate | Verdict | Reason | Questions | Primary source | Relation to the list |
| --- | --- | --- | --- | --- | --- |
| Management by objectives | Admitted | prescribes objectives agreed for each manager, and management by self-control | O2, D12 | Drucker, *The Practice of Management*, 1954 | new; Odiorne's systematization is a variant |
| Hoshin Kanri | Admitted | prescribes the deployment of long-term goals into annual objectives through catchball and the X-matrix | O1, O2, O7, D1 | Akao, *Hoshin Kanri: Policy Deployment for Successful TQM*, 1991 | new |
| 4DX | Admitted | prescribes one or two wildly important goals, lead and lag measures, a scoreboard and a weekly cadence | O2, O8, R1, D1 | McChesney, Covey and Huling, *The 4 Disciplines of Execution*, 2012 | new |
| OGSM | Admitted | prescribes objectives, goals, strategies and measures | O2 | no primary source identified (gap G10) | new |
| V2MOM | Admitted (from memory, unchecked; query 30 did not return it) | prescribes vision, values, methods, obstacles and measures (from memory, unchecked) | O2 | Benioff and Adler, *Behind the Cloud*, 2009 (from memory, unchecked) | new |
| Theory of Change | Admitted | prescribes backward mapping from a long-term goal through necessary preconditions | O2, O7 | Weiss, in Connell and colleagues (eds), *New Approaches to Evaluating Comprehensive Community Initiatives*, 1995; Center for Theory of Change | neighbour of the logical framework |
| UNDG Results-Based Management Handbook | Variant | harmonized results chain of the UN system | O2, O7 | UNDG, *Results-Based Management Handbook*, 2011 | variant of the listed results chains |
| Outcome Mapping | Admitted | prescribes boundary partners, outcome challenges, graduated progress markers and three journals | O1, O2, O8, R1 | Earl, Carden and Smutylo, *Outcome Mapping*, IDRC, 2001 | new |
| GQM and GQM+Strategies | Admitted | prescribes measurement derived from goals, with linked goals and strategies across levels | O2, R1 | Basili and colleagues, *Aligning Organizations Through Measurement*, Springer, 2014 | new |
| Impact Mapping | Admitted | prescribes a map of goal, actors, impacts and deliverables | O1, O2, O3, O7 | Adzic, *Impact Mapping*, 2012 | new |
| Goal-setting theory | Admitted (theory) | establishes that specific and difficult goals raise performance over vague goals | O2 | Locke and Latham, *American Psychologist*, 2002; Locke and Latham, 1990 | new |
| Implementation intentions | Admitted (theory) | establishes that if-then plans linking a situation to an action raise goal attainment (d = .65 over 94 studies) | D6 | Gollwitzer and Sheeran, 2006 | new |
| Mental contrasting and WOOP | Admitted (theory and framework) | establishes that contrasting a wish with its obstacles ties commitment to expectancy; WOOP is its procedure (from memory, unchecked) | O2, D4 | Oettingen, 2012 (Hamburg PDF surfaced) | new |

### 3.5 Operations and maintenance

| Candidate | Verdict | Reason | Questions | Primary source | Relation to the list |
| --- | --- | --- | --- | --- | --- |
| Reliability-centred maintenance | Admitted | prescribes seven questions from functions to failure consequences and task selection | D11 | SAE JA1011, 1999; SAE JA1012, 2002; Moubray, *RCM II*, 1997 | neighbour of EN 13306 |
| Total Productive Maintenance | Admitted | prescribes pillars including autonomous and planned maintenance | O1, D11 | Nakajima, *Introduction to TPM*, 1988 (from memory, unchecked); JIPM | new |
| ISO 55000 and 55001 | Admitted | prescribes an asset management system over the whole life cycle of assets | O3, D4, D11 | ISO 55000 series (edition not checked) | new |
| ISO/IEC 20000-1 | Admitted | prescribes the requirements of a service management system | D7, D11, R1 | ISO/IEC 20000-1 (2018, from memory, unchecked) | requirements standard aligned with ITIL |
| FitSM | Variant | lightweight service management standard | as ISO/IEC 20000-1 | fitsm.eu | variant of ISO/IEC 20000-1 |
| COBIT | Admitted (thin) | prescribes governance and management objectives for information technology | O2, R1 | ISACA, COBIT 2019 (edition from memory, unchecked) | new |
| VeriSM | Admitted (thin) | prescribes an organizational service management model | O1, O3 | VeriSM (from memory, unchecked) | new |
| DORA metrics | Admitted | prescribes four delivery measures (five since 2024) with performance classes | O8, R1 | Forsgren, Humble and Kim, *Accelerate*, 2018 (from memory, unchecked); DORA reports | new; partly an empirical result (gap G7) |
| Managing technical debt | Admitted | prescribes the identification, assessment, limitation and repayment of debt items | O3, D5, D11 | Kruchten, Nord and Ozkaya, *Managing Technical Debt*, 2019 | new |
| Lehman's laws | Admitted (theory) | establishes that a program in use must be adapted continually and that its complexity grows unless work reduces it | D11 | Lehman, "Laws of Software Evolution Revisited", 1996; Lehman, 1980 | new |
| MRP II, S&OP and the planning hierarchy | Admitted | prescribes a hierarchy of plans (S&OP, master schedule, MRP) with rough-cut and detailed capacity checks | D1, D2, D7 | Wight, *Manufacturing Resource Planning: MRP II*, 1984 (from memory, unchecked); ASCM CPIM body of knowledge | new |
| ISO/IEC 14764; ISO 14224; IEC 60050-192 | Duplicate | already cited in the note on types of maintenance | D11 | as cited there | inside EN 13306 note |

### 3.6 Accounting and capital

| Candidate | Verdict | Reason | Questions | Primary source | Relation to the list |
| --- | --- | --- | --- | --- | --- |
| Time-driven ABC | Variant | ABC with capacity cost rates; prescribes practical capacity at about 80 to 85 percent of theoretical capacity | D2, D5 | Kaplan and Anderson, "Time-Driven Activity-Based Costing", *HBR*, 2004; book, 2007 | variant of activity-based costing; its answer to D2 is absent from ABC (gap G4) |
| Throughput accounting | Variant | judges decisions by the change in throughput at the constraint | D4, D8 | Corbett, *Throughput Accounting* (1998 from memory; one summary gives 1999) | variant of the theory of constraints |
| International `<IR>` Framework | Admitted | prescribes six capitals as stocks transformed by the activities and outputs of an organisation | O3, O6 | IFRS Foundation, *International `<IR>` Framework*, 2021 | overlaps the note on intellectual capital |
| Beyond Budgeting | Admitted | prescribes rolling forecasts and resources made available on demand | D1, D5 | Hope and Fraser, Beyond Budgeting Round Table white paper, 2001; *Beyond Budgeting*, 2003 (from memory, unchecked) | new |
| Zero-based budgeting | Admitted | prescribes allocation from zero by ranked decision packages (decision packages from memory, unchecked) | D4, D5 | Pyhrr, *Zero-Base Budgeting*, 1973 (from memory, unchecked) | new |
| Lean accounting | Admitted (thin) | prescribes value stream costing and a weekly box score of operational, financial and capacity measures | R1, D2 | Maskell, Baggaley and Grasso, *Practical Lean Accounting*, 2nd edition (2011 or 2017; the two sources disagree) | new |
| ICATUS 2016 | Admitted | prescribes a three-level classification of activities for time-use records | O8, R1, D5 | UN Statistics Division, *ICATUS 2016*, ST/ESA/STAT/SER.M/98, 2021 | new; time-use statistics lie outside the eight domains (gap G1) |
| HETUS activity coding list | Variant | European coding list matched to ICATUS in its annex | as ICATUS | Eurostat, HETUS 2008 guidelines | variant of ICATUS |
| MERITUM Guidelines | Variant | guidelines for managing and reporting intangibles | O3, O6 | MERITUM project, *Guidelines for Managing and Reporting on Intangibles*, 2002 | variant of intellectual capital |
| Skandia Navigator; Intangible Assets Monitor | Duplicate | already in the note on intellectual capital | O6 | Edvinsson and Malone, 1997; Sveiby, 1997 | inside intellectual capital |
| Real options | Admitted (theory) | establishes the value of waiting and of abandonment under uncertainty | D4, D9 | Dixit and Pindyck, *Investment under Uncertainty*, 1994 (from memory, unchecked) | new |

### 3.7 Modeling of functions

| Candidate | Verdict | Reason | Questions | Primary source | Relation to the list |
| --- | --- | --- | --- | --- | --- |
| IDEF3 | Admitted | prescribes process flow descriptions with precedence links and object state transitions | O7, O9 | US Air Force, IDEF3 Process Description Capture Method report (DTIC ADA329632) | sibling of IDEF0 in the IDEF family |
| SADT | Duplicate | ancestor of IDEF0 | as IDEF0 | Ross, "Structured Analysis (SA)", *IEEE TSE*, 1977 (from memory, unchecked) | inside IDEF0 |
| BPMN | Admitted | prescribes pools and lanes, activities, flows and events | O1, O4, O7, O9 | OMG, BPMN 2.0.2; ISO/IEC 19510 (from memory, unchecked) | new |
| Workflow patterns | Admitted (from memory, unchecked; query 44 did not return it) | prescribes control-flow and resource patterns (from memory, unchecked) | O7, O9, D10 | van der Aalst and colleagues, *Distributed and Parallel Databases*, 2003 (from memory, unchecked) | new |
| Petri nets | Excluded | formalism of states and transitions without prescribed content | none | Petri, 1962 (from memory, unchecked) | not applicable (gap G8) |
| Design structure matrix | Admitted | prescribes a matrix of task dependencies, sequencing and partitioning of coupled tasks | O7, D8, D10 | Steward, "The Design Structure System", *IEEE TEM*, 1981; Eppinger and Browning, *Design Structure Matrix Methods and Applications*, 2012 | new |
| Enterprise Ontology | Admitted | prescribes definitions of activity, plan, capability, resource, time and organisation | O1, O4, O5, O6, O7 | Uschold and colleagues, "The Enterprise Ontology", *Knowledge Engineering Review*, 1998 | new |
| TOVE | Admitted | prescribes enterprise ontologies; the activity, resource and time ontologies were not confirmed by the query | O4, O6, O9 | Fox and Grüninger, "Enterprise Modelling", *AI Magazine*, 1998 | new |
| Process Specification Language | Admitted (from memory, unchecked; query 46 did not return it) | prescribes an ontology of activities and occurrences (from memory, unchecked) | O4, O9 | ISO 18629 (from memory, unchecked) | new |
| Value stream mapping | Admitted | prescribes current and future state maps of material and information flow | O7, R1, D12 | Rother and Shook, *Learning to See*, 1998 and 2003 | new |
| ArchiMate | Admitted (from memory, unchecked; query 76 did not return it) | prescribes actors, roles, processes and functions of an enterprise (from memory, unchecked) | O1, O4, O7 | The Open Group, ArchiMate 3 (from memory, unchecked) | new |
| SIPOC | Admitted (thin, from memory, unchecked) | prescribes suppliers, inputs, process, outputs and customers | O1, O3 | no primary source identified (gap G10) | new |
| Soft Systems Methodology | Admitted | prescribes root definitions built on CATWOE | O1, O2, O6 | Checkland, *Systems Thinking, Systems Practice*, 1981 (from memory, unchecked) | new |
| Viable System Model | Admitted (from memory, unchecked; query 77 did not return it) | prescribes five systems of operations, coordination, control, intelligence and policy | O1, D10 | Beer, *Brain of the Firm*, 1972 (from memory, unchecked) | new |

### 3.8 Typologies of problems

| Candidate | Verdict | Reason | Questions | Primary source | Relation to the list |
| --- | --- | --- | --- | --- | --- |
| Goals-and-methods matrix | Admitted | types projects by how well their goals and methods are defined; the planning approach per type is from memory, unchecked | O8, D1 | Turner and Cochrane, *International Journal of Project Management*, 11(2), 1993 | new |
| Obeng's four project types | Variant | the same matrix renamed (painting by numbers, quest, movie, fog) | as the matrix | Obeng, *All Change!*, 1994 (from memory, unchecked) | variant of the goals-and-methods matrix |
| NTCP diamond | Admitted | types projects by novelty, technology, complexity and pace, and matches a management approach to each profile | O8 | Shenhar and Dvir, *Reinventing Project Management*, 2007 | Shenhar and Dvir 1996, Shenhar 1998 and 2001 are earlier versions |
| Pich, Loch and De Meyer | Admitted | prescribes instructionism, learning or selectionism by the adequacy of information | O8, D4, D12 | Pich, Loch and De Meyer, *Management Science*, 48(8), 2002 | new |
| Howell contingency framework | Admitted | prescribes the selection and tuning of processes by uncertainty, complexity, urgency, team empowerment and criticality | O8 | Howell, Windahl and Seidel, *IJPM*, 2009 | new |
| Boonstra complexity framework | Admitted | matches four strategies to structural and dynamic complexity | O8 | Boonstra and colleagues, *Project Management Journal*, 2023 | new |
| Loch typology of project types and processes | Admitted | matches project types to process types | O8 | Loch and colleagues, *Project Management Journal*, 2024 | new |
| Zwikael classification | Admitted (thin) | types projects by ambiguity and urgency | O8 | Zwikael and colleagues, *IEEE TEM*, 2026 | new |
| Boehm and Turner home grounds | Admitted | rates a project on size, criticality, dynamism, personnel and culture | O8 | Boehm and Turner, *Balancing Agility and Discipline*, 2003 | new |
| Thesing, Mirzaei, Silvius-Zuchi decision models | Admitted (thin) | select a project approach from criteria of the project | O8 | Thesing and colleagues, *Procedia Computer Science*, 2021; Mirzaei and colleagues, *Production Planning & Control*, 2024; Silvius-Zuchi and colleagues, 2026 | new (gap G9) |
| Thompson interdependence | Admitted (theory) | matches pooled, sequential and reciprocal interdependence to coordination by standardization, plan and mutual adjustment (the pairings are from memory, unchecked) | D10 | Thompson, *Organizations in Action*, 1967 | new |
| Perrow technology typology | Admitted (thin) | types work by task variability and analyzability | O8 | Perrow, *American Sociological Review*, 1967 (journal from memory, unchecked) | new |
| Technical and adaptive challenges | Admitted (thin) | types challenges by whether a known solution exists, and prescribes learning for the adaptive ones | O8, D12 | Heifetz, Grashow and Linsky, *The Practice of Adaptive Leadership*, 2009 | new |
| Post-normal science | Admitted (thin) | types problems by system uncertainty and decision stakes, and prescribes an extended peer community | O1, O8 | Funtowicz and Ravetz, "Science for the post-normal age", *Futures*, 1993 | new |
| Messes | Admitted (thin) | treats problems as linked into messes | O7 | Ackoff, *Redesigning the Future*, 1974 (from memory, unchecked) | new |
| Jonassen typology | Admitted (thin) | types problems by structuredness, domain specificity and complexity | O8 | Jonassen, *ETR&D*, 48(4), 2000 | neighbour of Simon's problem structure |
| Walker uncertainty matrix | Admitted | types uncertainty by location, level and nature | O8 | Walker and colleagues, "Defining Uncertainty", *Integrated Assessment*, 4(1), 2003 | may resolve the FIX of the note on risk and uncertainty on the source of the three kinds of uncertainty (unchecked) |
| Knight's risk and uncertainty | Admitted (thin, theory) | distinguishes risk with known probabilities from uncertainty without them | O8 | Knight, *Risk, Uncertainty and Profit*, 1921 | new |
| Frascati Manual | Admitted | types R&D as basic research, applied research or experimental development, with five criteria | O8 | OECD, *Frascati Manual 2015* | neighbour of the research taxonomies |
| Kepner-Tregoe situation appraisal | Admitted | prescribes the priority of concerns by seriousness, urgency and growth | D8 | Kepner and Tregoe, *The New Rational Manager* (1981, from memory, unchecked) | new; decision analysis lies outside the eight domains (gap G1) |
| Analytic hierarchy process | Admitted | prescribes prioritization by pairwise comparison of criteria and alternatives | D4, D8 | Saaty, *The Analytic Hierarchy Process*, 1980 (from memory, unchecked) | new (gap G1) |
| Hanisch and Wald bibliometric study | Excluded | review; used as a source of further candidates | none | *Project Management Journal*, 2012 | not applicable (gap G11) |

### 3.9 Theories

| Candidate | Verdict | Reason | Questions | Primary source | Relation to the list |
| --- | --- | --- | --- | --- | --- |
| Single-machine scheduling theory | Admitted (theory) | establishes the optimality of Smith's rule for weighted completion time and of earliest due date for maximum lateness | D8 | Smith, *Naval Research Logistics Quarterly*, 1956; Jackson, 1955; Pinedo, *Scheduling* (from memory, unchecked) | new |
| Gittins index | Admitted (theory) | establishes the optimality of an index policy for allocating effort among projects, with a retirement option | D4, D8, D9 | Gittins, *JRSS B*, 1979 (from memory, unchecked) | new |
| Pandora's rule | Admitted (theory) | establishes the order of search by reservation price and the rule of stopping | D4, D9 | Weitzman, "Optimal Search for the Best Alternative", *Econometrica*, 1979 | new |
| Inside and outside model of the planning fallacy | Admitted (theory) | explains underestimation of completion time by a plan-based inside view | D3 | Kahneman and Tversky, 1979; Buehler, Griffin and Peetz, *Advances in Experimental Social Psychology*, 2010 | ground of reference class forecasting |
| Memory-bias account | Admitted (theory) | explains underestimation by underestimated memories of past durations | D3 | Roy, Christenfeld and McKenzie, *Psychological Bulletin*, 2005 | rival of the inside and outside model |
| Economic model of the planning fallacy | Admitted (theory, thin) | derives underprediction and self-imposed deadlines from anticipatory utility | D3, D7 | Brunnermeier and colleagues, NBER working paper, 2008 | new |
| Temporal motivation theory | Admitted (theory) | predicts the choice of an activity from expectancy, value, impulsiveness and delay | D6, D8 | Steel, *Psychological Bulletin*, 2007 | new |
| Brooks's law | Admitted (theory, from memory, unchecked; query 74 did not return it) | states that adding people to a late project delays it further | D2, D10 | Brooks, *The Mythical Man-Month*, 1975 (from memory, unchecked) | new |
| Little's law; Kingman's formula | Duplicate | results of queueing theory | D7, D10 | as in the queueing note | inside queueing theory |
| Empirical results on planning and time management | Excluded | measured results routed to `empirical-results/`: Buehler 1994, Kruger and Evans on unpacking, Wiese 2016 on backward planning, Halkjelsvik 2026, Ahmetoglu 2025 | none | as listed in the log, query 67 | backward planning bears on retroplanning in the course note (gap G7) |

## 4. Listed frameworks that the criterion would exclude or that it strains

Each entry names the listed framework, the reading of the criterion that excludes it or strains it, and the decision that the author must take.

- **VUCA** (note on problem typologies). VUCA classifies the environment of an organization, and VUCA Prime answers with leadership dispositions: vision, understanding, clarity, agility. Neither assigns a property to an end, an output or a unit of work. Under rule 1 of section 1.3, VUCA answers Q0 alone, so the criterion excludes it.
- **TRIZ** (table of iterative methodologies in the note on problem typologies). TRIZ prescribes the resolution of technical contradictions in the design of an artefact. It answers no question of layers 1 to 3, so the criterion excludes it.
- **Epistemic depth** (note on research taxonomies). The taxonomy types research problems, so it passes the criterion thinly through O8. However, it cites only practitioner websites, and no primary source was identified. The sources rule therefore cannot be met.
- **Time-management course** (note of the same name). The course prescribes answers, for example to D3 and D8, so it passes the criterion. However, it is a compilation of other frameworks taught from secondary sources. Under the sources rule, each method that it gathers needs its own primary source: the Eisenhower matrix, the PERT three-point estimate, retroplanning, the Pomodoro Technique, SMART objectives and the 2-20-2-2 rule.
- **Tame and wicked problems; Simon's problem structure; OODA; design thinking** (note on problem typologies). Each passes only through one thin answer: an attribute of a problem under O8, or a loop under D12. The note itself states that no rule of `horai` reads the Stacey matrix, VUCA, the distinction between tame and wicked problems, the structure of Simon or the execution loops. A stricter criterion would exclude these frameworks (gap G2, G9).

No other listed framework fails the criterion. That check rests on the descriptions in the notes and in the user's list, not on a reading of each primary source.

## 5. Gaps

Each gap names a design choice inferred by this run or a limit of the search. None is resolved here.

- **G1. Domains.** Several admitted candidates lie outside the eight domains of the protocol: systems engineering (ISO/IEC/IEEE 15288, 16326), time-use statistics (ICATUS, HETUS), decision analysis (Kepner-Tregoe, AHP), production planning (MRP II, S&OP), the psychology of goals (goal-setting theory, implementation intentions, temporal motivation theory) and operations research (scheduling theory, Gittins, Weitzman). Their assignment to a domain in section 3 is inferred. The protocol may need further domains.
- **G2. Typologies and Q0.** The criterion admits only answers to layers 1 to 3, although Q0 is a question of the model. A typology passes only through O8, and O8 admits any property that "the rules read", a set not yet fixed before the decisions. Rule 1 of section 1.3 is inferred.
- **G3. Theory and framework.** A typology such as Thompson's or Knight's is both a theory and a framework. The verdicts label it as one or the other without a stated rule.
- **G4. Variants.** Whether a variant gets its own note or is read inside the note of its parent is inferred. Two variants answer a question that the parent does not: time-driven ABC answers D2 by practical capacity, and throughput accounting answers D8.
- **G5. Competence and maturity models.** The exclusion of ICB4, PEB, OCB, P3M3 and the Kanban Maturity Model is inferred.
- **G6. Vocabularies.** The routing of ISO 21506 to the concordance, in place of the inventory, is inferred.
- **G7. Empirical results and reviews.** The protocol names frameworks and theories only. The routing of measured results, meta-analyses and reviews to `empirical-results/`, outside this protocol, is inferred. DORA metrics are both a framework of measures and an empirical result.
- **G8. Generic formalisms.** The exclusion of Petri nets as a formalism without prescribed content is inferred. The same rule would apply to UML activity diagrams, which were not searched.
- **G9. Thin admissions.** The criterion has no threshold of strength or uptake, and completeness requires that every admitted framework be read. Section 3 holds 123 admitted rows, of which 22 are thin; a few rows group several candidates. The rule of order, which reads first the frameworks expected to answer most questions, limits the cost but not the size. A strength tag or an uptake threshold would change the criterion and needs ratification.
- **G10. Primary sources.** No primary source was identified for OGSM, SIPOC, the Ivy Lee method or the epistemic depth taxonomy. The sources rule then allows a marked secondary source.
- **G11. Discovery and snowballing.** Most queries name candidates already known to the searcher, which biases the search toward known items. Open queries were run only in a few places: queries 11, 22, 56, 64 and 66. Backward snowballing from the reviews surfaced (Tag 2026, Piddiachyi 2024, Howell 2009, Hanisch 2012, Claessens 2007) was not run, and the methods named by Piddiachyi were not assessed. The protocol could add, for each domain, one open query and one round of snowballing.
- **G12. Scope of "PMBOK".** Whether the ratified "PMBOK" covers the PMI standards for portfolios, programmes and earned value is not stated.
- **G13. Ambiguity of "Kanban".** Settled by the author on 2026-11-22: the inventory records the Kanban Method of Kanban University, and the Kanban Guide of Vacanti and Coleman as its variant, in the note on the [Kanban Method](kanban.md).
- **G14. Tools.** Google Scholar was replaced by Consensus, whose free plan returns only the first page. Every description comes from a model summary of the result pages. The verdicts are therefore provisional until the primary sources are read.
- **G15. Searches planned but not run.** UML, SysML, the Function-Behaviour-Structure ontology, activity theory, Galbraith's information processing theory, Scrumban, strategy maps and EFQM were not searched.
- **G16. Record of the search.** This note is the record of the search that the protocol requires.
