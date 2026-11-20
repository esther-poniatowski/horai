---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Activity-based costing
  - ABC
  - Time-driven activity-based costing
  - TDABC
  - Activity-based management
  - Cost hierarchy
---
# Activity-based costing

Activity-based costing is "a costing method that identifies activities in an organization and assigns the cost of each activity to all products and services according to the actual consumption by each" [wikipedia-abc]. Activity-based costing was first clearly defined in 1987, in a chapter by Cooper and Kaplan in *Accounting & Management: Field Study Perspectives*, edited by Bruns and Kaplan [noreen1991] [wikipedia-abc]. Cooper and Kaplan then made it known through a number of articles in the *Harvard Business Review* from 1988 [wikipedia-abc], among them "Measure Costs Right: Make the Right Decisions" [cooper1988]. Kaplan and Cooper also wrote the book *Cost & Effect* [kaplan1998].

## Two-stage assignment

Activity-based costing (Cooper & Kaplan, HBR from 1988). Resources are assigned to activities, and activities to the cost objects that consume them. One hour is thus seen from two perspectives: by activity, and by the result it serves. The charge stays with the result, and the activity view serves analysis.

- **Cost object.** A cost object is "[a]ny customer, product, service, contract, project, or other work unit for which a separate cost measurement is desired", in the glossary of CAM-I [oracle-abc].
- **Resource drivers and activity drivers.** "Resource Drivers drive resource costs to an activity, cost object, or another resource", and "Activity Drivers drive the activity cost to the cost object or another activity" [oracle-drivers]. The first stage thus costs the activities, and the second charges them to the cost objects [chea2011].
- **Activity cost pool.** "A cost pool is a list of costs incurred when related activities are performed" [openstax2019].

**Illustration, constructed for this note.** A week of research is costed in hours, the only resource measured by `horai`. Each task records its activity and the work package that consumes it.

| Task | Activity | Charging parent | Hours |
| --- | --- | --- | --- |
| derive the bound for the linear case | deriving | article A, draft | 9 |
| code the simulation of experiment 2 | developing | article A, draft | 6 |
| write section 3 | writing | article A, draft | 5 |
| fix the reading of input files | fixing | library L, release 1.0 | 3 |
| add the spectral module | developing | library L, release 1.0 | 7 |
| grade the exam copies | grading | course C, session | 4 |
| review the past week at the week planning | reviewing | overhead | 2 |

The same 36 hours can be read in two ways.

- **By cost object:** article A costs 20 hours, library L 10 and course C 4; the 2 hours of the overhead go to no cost object.
- **By activity:** developing takes 13 hours, spread over article A and library L; deriving takes 9, writing 5, grading 4, fixing 3 and reviewing 2.

The 6 hours of developing for experiment 2 stay in the cost of article A, while the view by activity shows that developing took more time than deriving in that week.

## Cost hierarchy

Activities are classed into four levels of consumption [libretexts-abc]:

| Level | Activities | Illustration in academic work, constructed for this note |
| --- | --- | --- |
| Unit-level | "required to produce individual units of product" | grading one exam copy: the hours grow with the number of copies |
| Batch-level | "required to produce batches (or groups) of products" | writing one exam paper: one paper serves every copy of a session |
| Product-level, or customer-level | "required to develop, produce, and sell specific types of products" | updating the lecture notes of a course, whatever the number of its students |
| Facility-level | "required to sustain facility operations" | the week planning, or the administration of the laboratory, which serve every course and project |

In a working paper of 1989, Cooper identified three levels, unit, batch and product sustaining [noreen1991]. The textbook of the table credits the four levels to Cooper and Kaplan in 1991 [libretexts-abc], and other authors call the last two levels product-sustaining and facility-sustaining [noreen1991] [chea2011]. Cooper and Kaplan urged "that facility-level costs not be allocated down to the product level" [noreen1991]. Chea holds that these costs "are dealt with best if they can be treated as an expense of operating the facility for the period and not allocated to products" [chea2011].

## Activity-based management

Activity-based management is "a discipline that focuses on the management of activities as the route to improving the value received by the customer and the profit achieved by providing this value", and it "draws on activity-based costing as its major source of information" [oracle-abc]. One account divides it into an operational part, "doing things right", and a strategic part, "doing the right thing" [acca-abm].

## Uses and limits

- **Uses.** Activity-based costing "has predominantly been used to support strategic decisions such as pricing, outsourcing, identification and measurement of process improvement initiatives" [wikipedia-abc].
- **Limits.** Many managers who tried to implement it "on any significant scale" "abandoned the attempt in the face of rising costs and employee irritation" [kaplan2004]. An independent report of 2008 found manually driven activity-based costing "expensive and difficult to implement for small gains" [wikipedia-abc].

## Time-driven activity-based costing

Time-driven activity-based costing, proposed by Kaplan and Anderson [kaplan2004] and later stated in their book [kaplan2007], relies "on informed managerial estimates rather than on employee surveys" [kaplan2004].

- **Two parameters.** "[E]stimates of only two parameters are required: the cost per time unit of supplying resource capacity and the unit times of consumption of resource capacity by products, services, and customers" [kaplan2004].
- **Capacity cost rate.** The capacity cost rate is the cost of the capacity supplied divided by the practical capacity [barndt2015].
- **Practical capacity.** "As a rule of thumb, you could simply assume that practical full capacity is 80% to 85% of theoretical full capacity" [kaplan2004].
- **Time equations.** Time equations let the model "reflect how order and activity characteristics cause processing times to vary" [kaplan2004].
- **Unused capacity.** The time-driven cost report highlights "the difference between capacity supplied (both quantity and cost) and the capacity used" [kaplan2004].

### Worked example of Kaplan and Anderson

A customer service department costs $560,000 per quarter, and performs three activities: it processes 49,000 orders, handles 1,400 inquiries and performs 2,500 credit checks [kaplan2004].

**Conventional activity-based costing.** A survey finds that the employees spend 70 % of their time on orders, 10 % on inquiries and 20 % on credit checks. The expenses are split in these proportions, then divided by the quantities.

| Activity | Share of time | Cost assigned | Quantity | Cost per unit |
| --- | --- | --- | --- | --- |
| process an order | 70 % | $392,000 | 49,000 | $8.00 |
| handle an inquiry | 10 % | $56,000 | 1,400 | $40.00 |
| perform a credit check | 20 % | $112,000 | 2,500 | $44.80 |
| total | 100 % | $560,000 | | |

**Time-driven activity-based costing.** The managers estimate the practical capacity at about 80 % of the theoretical capacity, or 700,000 minutes per quarter, so one minute costs $560,000 / 700,000 = $0.80. The managers then estimate a unit time per activity: 8 minutes per order, 44 per inquiry and 50 per credit check.

| Activity | Unit time | Quantity | Minutes used | Cost per unit | Cost assigned |
| --- | --- | --- | --- | --- | --- |
| process an order | 8 min | 49,000 | 392,000 | $6.40 | $313,600 |
| handle an inquiry | 44 min | 1,400 | 61,600 | $35.20 | $49,280 |
| perform a credit check | 50 min | 2,500 | 125,000 | $40.00 | $100,000 |
| used capacity | | | 578,600 | | $462,880 |
| unused capacity | | | 121,400 | | $97,120 |

The two methods differ in two respects.

- **Unused capacity.** The survey assigns all $560,000 to the three activities, since the shares of time add up to 100 %. The time-driven model assigns $462,880, and reports the remaining $97,120 as the cost of unused capacity: only 83 % of the practical capacity is used.
- **Updates.** When a new database cuts a credit check from 50 to 20 minutes, the unit time changes to 20 minutes, which brings the cost of a credit check to $16 before the cost of the new database is added to the cost per minute. A conventional model would require a new survey.

## Higher education

"TRAC is an activity-based costing system, adapted for an academic culture in a way which also meets the needs of the main public funders of higher education" [trac2026]. Its cost drivers include "academic staff time allocation and space usage" [trac2026]. The guidance dates its introduction to 1999 [trac2026], and a review for the Office for Students to 2000 [kpmg2021]. The classification of TRAC by end is stated in the note on [capacity allocation by class](capacity-allocation-by-class.md).

## Bearing on `horai`

- The [activity](../adr/roles-outputs-and-activities.md) of a task gives the view by activity, and the charge of each hour stays with its [charging parent](../adr/stores-of-actions-and-task-life.md). The [target output](../kernel/objects/output.md#^target-output) of a task, the deliverable or the asset named by its work package, is the cost object. An asset is never attributed to a role. The note on [cost and financial accounting](cost-and-financial-accounting.md) compares this rule with the depreciation of a capital asset.
- `horai` uses no driver at either stage. The clock entries charge each span of time to a task, whose activity and parent are recorded, whereas activity-based costing estimates the shares of time by surveys, and its time-driven form by unit times.
- The [overhead](../adr/stores-of-actions-and-task-life.md) holds the planning rituals apart from the roles and is not allocated to them, as Cooper and Kaplan urged that facility-level costs not be allocated to products.
- The [plannable capacity](../kernel/objects/availability.md#^plannable-capacity) removes the appointments and the reserves from the available time, as the practical capacity of time-driven activity-based costing removes a part of the theoretical capacity. The two removals differ: the practical capacity removes breaks, arrival and departure, communication and training, whereas the plannable capacity removes time committed to other work.
- The [core metrics](../kernel/processes/feedback.md#^core-metrics) of the week planning compare the hours logged in each bucket with its amount, as time-driven activity-based costing compares the capacity used with the capacity supplied.

## Sources

- [wikipedia-abc] [Wikipedia - Activity-based costing](https://en.wikipedia.org/wiki/Activity-based_costing)
- [cooper1988] Cooper and Kaplan, "Measure Costs Right: Make the Right Decisions", *Harvard Business Review*, September 1988, <https://hbr.org/1988/09/measure-costs-right-make-the-right-decisions>
- [kaplan1998] ○ Kaplan and Cooper, *Cost & Effect: Using Integrated Cost Systems to Drive Profitability and Performance*, Harvard Business School Press, 1998
- [oracle-abc] Oracle, "What Is Activity-Based Costing?", Oracle Cost Management, quoting the glossary of CAM-I, <https://docs.oracle.com/cd/A60725_05/html/comnls/us/cst/abc01.htm>
- [oracle-drivers] Oracle, "Understanding Drivers", PeopleSoft Activity-Based Management, <https://docs.oracle.com/cd/E41507_01/epm91pbr3/eng/epm/pabm/concept_UnderstandingDrivers-991f03.html>
- [chea2011] Chea, "Activity-Based Costing System in the Service Sector", *International Journal of Business and Management*, 6(11), 2011, <https://pdfs.semanticscholar.org/438a/4cdcfb691f194146253b337a1870403a6d52.pdf>
- [openstax2019] Franklin, Graybeal and Cooper, *Principles of Accounting, Volume 2: Managerial Accounting*, OpenStax, 2019, section 6.3, <https://openstax.org/books/principles-managerial-accounting/pages/6-3-calculate-activity-based-product-costs>
- [libretexts-abc] *Managerial Accounting*, LibreTexts, section 3.8, "Variations of Activity-Based Costing (ABC)", <https://biz.libretexts.org/Bookshelves/Accounting/Managerial_Accounting/03%3A_How_Does_an_Organization_Use_Activity-Based_Costing_to_Allocate_Overhead_Costs/3.08%3A_Variations_of_Activity-Based_Costing_(ABC)>
- [noreen1991] Noreen, "Conditions Under Which Activity-Based Cost Systems Provide Relevant Costs", *Journal of Management Accounting Research*, 3, 1991, <https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/8/36875/files/2016/12/Noreen-JMAR-1991-vrlob7.pdf>
- [acca-abm] ACCA, "Activity-based management", technical article, <https://www.accaglobal.com/ca/en/student/exam-support-resources/professional-exams-study-resources/p5/technical-articles/activity-based-management.html>
- [kaplan2004] Kaplan and Anderson, "Time-Driven Activity-Based Costing", *Harvard Business Review*, November 2004, <https://hbr.org/2004/11/time-driven-activity-based-costing>
- [kaplan2007] ○ Kaplan and Anderson, *Time-Driven Activity-Based Costing: A Simpler and More Powerful Path to Higher Profits*, Harvard Business School Press, 2007
- [barndt2015] Barndt, Oehlers and Soltis, "Time-Driven Activity-Based Costing: A Powerful Cost Model", *Today's CPA*, March/April 2015, <https://www.tx.cpa/docs/default-source/default-document-library/activitybasedcostmodel_marapril2015.pdf?sfvrsn=2>
- [trac2026] TRAC Development Group, *TRAC guidance* v3.1, chapter 1, section 1.1.3, <https://www.trac.ac.uk/wp-content/uploads/2026/08/TRAC-guidance-v3.1-1-Introduction.pdf>
- [kpmg2021] KPMG for the Office for Students, *Review of TRAC: Executive summary*, November 2021, <https://www.officeforstudents.org.uk/media/6456/review-of-trac-executive-summary.pdf>
