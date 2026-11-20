---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Types of maintenance
  - Preventive maintenance
  - Corrective maintenance
  - Condition-based maintenance
  - Technical debt
---
# Types of maintenance

The types of maintenance differ by the event that starts the work. Preventive maintenance is done before any failure, and corrective maintenance after a fault is detected.

## Maintenance of items

Maintenance is the "combination of all technical, administrative and managerial actions during the life cycle of an item intended to retain it in, or restore it to, a state in which it can perform the required function" [en13306_2017]. The required function "may be expressed or implied" [en13306_2017, 2.6, Note 2]. For items, the two types are defined as follows:

- **Corrective maintenance** is "maintenance carried out after fault detection to effect restoration" (International Electrotechnical Vocabulary, IEV 192-06-06) [iso14224_2016]. Corrective maintenance is either immediate or deferred [garciamarquez2020].
- **Preventive maintenance** is done at set times or according to criteria, to reduce the probability of failure [garciamarquez2020]. Its two kinds differ by the criterion that sets the time of the work:
  - predetermined maintenance follows intervals of time or of use [garciamarquez2020];
  - condition-based maintenance is "preventive maintenance based on the assessment of physical condition" (IEV 192-06-07) [iso14224_2016]. Condition-based maintenance runs on a schedule, on request or continuously [garciamarquez2020].

Predictive maintenance is listed as a third type: its tasks follow the predicted condition of the item [garciamarquez2020].

## Maintenance of software

Software maintenance has four types. Each type answers a modification request, classed as a correction or as an enhancement [iso14764_2006]:

| Type | Class | Definition or content |
| --- | --- | --- |
| corrective | correction | "the reactive modification of a software product performed after delivery to correct discovered problems" |
| preventive | correction | "the modification of a software product after delivery to detect and correct latent faults in the software product before they become operational faults" |
| adaptive | enhancement | keeps the product usable in a changed environment |
| perfective | enhancement | improves documentation, performance, maintainability or other attributes |

Consequently, preventive and corrective maintenance are both corrections. The two types differ by whether the fault has become operational. In the edition of 2022, preventive maintenance corrects latent faults "before they occur in the live system" [iso14764_2022]. Additive maintenance becomes a fifth type in that edition [iso14764_2022].

## Technical debt

The debt metaphor applies to code shipped in its first form: "Shipping first time code is like going into debt" [cunningham1992]. Such debt is acceptable "so long as it is paid back promptly with a rewrite" [cunningham1992].

Debt accumulates where code changes without attention to its internal quality [fowler2019]. The principal of that debt is best paid "off gradually", by cleaning, during the work on features, the areas that those features modify [fowler2019].

> [!WARNING] Claims not checked
> [Electropedia](https://www.electropedia.org/iev/iev.nsf/index?openform&part=192) refused automated access, so the two IEV entries are quoted from ISO 14224. ISO 14224 marks both entries as modified. Clause 7 of EN 13306:2017 lies beyond the preview read. Therefore, every type other than corrective and condition-based maintenance is stated from a secondary source. The definition of preventive maintenance "at predetermined intervals or according to prescribed criteria" appears in none of the texts read. No source on the repayment of debt in planned increments was checked.

## Bearing on `horai`

- **Retain and restore.** Maintenance either retains an item in a state or restores it to that state. The [direction](../kernel/objects/activity.md#^direction) `maintains` covers both acts: a task maintains when it retains an output at its standard or restores it there. Therefore, work that keeps an indicator at its declared level, such as an exchange with a contact before the year closes, maintains. The activity *reconnecting* holds that exchange, and maintains, as the decision on the [vocabulary of activities](../adr/activity-vocabulary.md) states.
- **Nature of an issue.** The decision on [workstreams and direction](../adr/workstreams-and-direction.md) separates a fault from a weakness by one test: whether the output fails its standard now. The standard of an output includes its declared indicators, as the [standard](../kernel/objects/role-and-aim.md#^standard) of an asset states them, and its implied function, that the output performs its uses as delivered.
  - A fault, such as an indicator below its level, corresponds to an operational fault. A fault is entered as a *fixing* task, served at once when it blocks work and deferred otherwise.
  - A weakness leaves the output within its standard, such as an `alert` crossed, and corresponds to a latent fault. A weakness is an entry of the [register of debt](../kernel/processes/tooling.md#^debt). The register holds entries for every deliverable and every asset.

  An entry leaves the register when its weakness causes a failure, and becomes a *fixing* task. A workaround restores the use while its cause remains, so a *fixing* task closed by a workaround writes an entry of the register for that cause. On debt, `horai` departs from ISO/IEC 14764 on one point. By its content, a deferred generalization is closer to perfective maintenance. ISO/IEC 14764 classes perfective maintenance as an enhancement [iso14764_2006]. Instead, `horai` reads *refactoring* against the declared standard of the component: refactoring brings the component to that standard, and maintains.
- **Arrival of an issue.** A maintaining task states its `trigger`: the event that made its issue known. Each value corresponds to one kind of maintenance above:
  - `schedule`, a recurrence, corresponds to predetermined maintenance;
  - `condition`, an `alert` crossed, corresponds to condition-based maintenance. The alert is a value between the expected value of an indicator and its declared level, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states. Thus, the alert marks a degradation before the failure, as the assessed condition does;
  - `debt`, an entry of the register of debt, corresponds to the correction of a latent fault before it becomes operational;
  - `fault`, a fault found by use or by inspection, or a level breached, corresponds to corrective maintenance.

  Preventive and corrective maintenance remain labels of the report in `horai`, derived from the trigger and the nature of the issue. No rule of allocation reads them.
- **Service of the work.** Corrective maintenance is either immediate or deferred [garciamarquez2020], and `horai` has a counterpart of both kinds, as the decision on [allocation by target output and direction](../adr/allocation-by-target-output-and-direction.md) states. Maintaining work is planned when a planning commits it before its iteration, and unplanned when it enters laterally because it cannot wait. The band on the direction `maintains`, a floor and a ceiling, bounds the planned maintaining work, and deferred corrective maintenance falls under it. The urgent repairs, the immediate corrective maintenance, draw on the reserve for repairs, a reserve of their own beside the reserve that serves requests.
- **Improvement maintenance.** EN 13306 also names an improvement maintenance, stated from memory and unchecked, since its definition lies beyond the preview read. `horai` departs from that type. Under the [direction](../kernel/objects/activity.md#^direction) of a task, work that brings an output to its declared level maintains, and work that raises the level improves.
- **Transfer to one agent.** The transfer is doubtful at three points:
  - a competence, a field of knowledge and a network of contacts have no physical condition to assess, and the agent records the values of their indicators;
  - maintenance support performance is the ability of a "maintenance organization" to provide maintenance support where and when required [en13306_2017]. One agent both detects a fault and corrects it;
  - the sources on debt address code, and none states a debt on a competence, an article or a network. The register of debt of `horai` holds entries for every deliverable and asset.

## Sources

- [en13306_2017] ✓ (clauses 1, 2.1 and 2.8, and the table of contents, in the preview of SIST EN 13306:2018, identical with EN 13306:2017) [CEN, EN 13306:2017, *Maintenance – Maintenance terminology*](https://cdn.standards.iteh.ai/samples/59457/abcdbe4797c845d2a9ed04dadf284efb/SIST-EN-13306-2018.pdf)
- [iso14224_2016] ✓ (clauses 3.7 and 3.8, each quoting IEC 60050-192:2015, in the preview) [ISO 14224:2016, *Petroleum, petrochemical and natural gas industries – Collection and exchange of reliability and maintenance data for equipment*](https://cdn.standards.iteh.ai/samples/64076/997b35a640ef4758a4ce8c7dc4ba4a7d/ISO-14224-2016.pdf)
- [garciamarquez2020] ✓ (secondary, citing BS EN 13306:2017) [García Márquez and Papaelias, "Introductory chapter: an overview to maintenance management", in *Maintenance Management*, IntechOpen, 2020](https://doi.org/10.5772/intechopen.86892)
- [iso14764_2006] ✓ (clause 3 and Figure 1, in the preview) [ISO/IEC 14764:2006, *Software engineering – Software life cycle processes – Maintenance*](https://cdn.standards.iteh.ai/samples/39064/a132a6efa20e47d69ede63804b88a170/ISO-IEC-14764-2006.pdf)
- [iso14764_2022] ✓ (clause 3.1 and Figure 1, in the preview) [ISO/IEC/IEEE 14764:2022, *Software engineering – Software life cycle processes – Maintenance*](https://cdn.standards.iteh.ai/samples/80710/9a26fc3a1a464fa286fb85d6c1eeed31/ISO-IEC-IEEE-14764-2022.pdf)
- [cunningham1992] ✓ [Cunningham, "The WyCash portfolio management system", OOPSLA '92 experience report, 1992](http://c2.com/doc/oopsla92.html)
- [fowler2019] ✓ [Fowler, "Technical debt", 2019](https://martinfowler.com/bliki/TechnicalDebt.html)
