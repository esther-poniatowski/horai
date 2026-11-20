---
tags:
  - profile
index: "[Profiles](docs/profiles/_index.md)"
aliases:
  - Comparison of instances
---
# Comparison of instances

> [!QUESTION] Goal: what do the instances of the problem share, and on which dimensions do they differ?

The levels below are qualitative judgments, and none is measured. The columns name the profiles: research, teacher, platform administrator, solo founder, independent developer, author and consultant.

## Buckets by attachment

Each row groups the [buckets](../kernel/objects/bucket.md) that share an attachment, under the decision on [allocation by target output and direction](../adr/allocation-by-target-output-and-direction.md). The last row groups the appointments. An appointment is removed from the plannable time, and the bucket that receives its hours remains open in the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md).

| Attachment | Research | Teacher | Platform administrator | Solo founder | Independent developer | Author | Consultant |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Outer: the deliverables of the main role | articles, abstracts, posters, talks, software; chapters and thesis, or grant proposals, supervisions and reviews, by variant | courses | the platform, tutorials | offers, the product | the library | chapters, articles | proposals, engagements, retainers |
| Outer: the types of asset of the nature artifact | — | banks of materials | scripts | internal tooling | build and infrastructure | note system, toolchain | templates, processes |
| Outer: the type `domain-competence`, of the nature attainment | competence | competence | competence | new skills | new techniques | craft | upskilling |
| Outer: the type `field-knowledge`, of the nature attainment | state of the art, open problems | the subject and its teaching, needs of the students | tools and practices, needs of the team | market, needs of customers | ecosystem, needs of users | — | market, needs of clients |
| Outer: the deliverables of the role of administrator | — | — | — | administration | — | administration | accounting |
| Inner: a floor on the direction `maintains`, for planned maintaining work | over the whole plan: recurring tasks, reconnecting, debt | `within` the courses: update of the materials, debt | `within` the platform: review of the permissions, alerts, debt | `within` the product: dependencies, debt | `within` the releases: dependencies, debt | over the whole plan: debt | over the whole plan: debt |
| Inner: a floor on the direction `maintains` `within` the knowledge of the field | *watching* | *watching* | *watching* | *watching* | *watching* | — | *watching* |
| Inner: a ceiling on the direction `maintains`, the upper side of the band | — | — | — | — | — | `within` the tools | — |
| Urgent repairs, served by the reserve for repairs | faults that block work | errors in the materials of the next lesson | faults that block the team | outages | defects that break a use | faults of the toolchain that block the writing | errors reported by clients |
| Reserve that serves requests | correspondence; questions of the group, by variant | office hours, questions of pupils and parents | requests of access, questions, incidents | customer support | issues, contributions | correspondence | client requests |
| Reserve of the overhead | planning | planning | planning | planning | planning | planning | planning |
| Appointments | supervision, meetings of the group, seminars | lectures, lessons of the timetable | meetings of the team | investors, partners | community | editor, publicity | client meetings, time sold |

## Standing outputs and endeavors

The decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) separates the outputs that never complete from the bounded efforts that change them. The rows below name, for each profile, the standing deliverables and the endeavors that name them in `serves`:

| Dimension | Research | Teacher | Platform administrator | Solo founder | Independent developer | Author | Consultant |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Standing deliverables | supervisions; a maintained library, declared as a new standing deliverable | courses | the platform | the product in operation | the library | — | retainers |
| Endeavors on a standing deliverable | new versions of a library | new or revised courses | migrations, new repositories or workflows, permission schemes, setups of the meetings | releases | releases | — | — |
| End of a standing output, by `retired` | the student leaves; maintenance stops | the course is no longer taught | the platform is handed over | operation stops | maintenance stops or passes to others | a tool abandoned | the contract ends |

## Modulators

| Modulator | Research | Teacher | Platform administrator | Solo founder | Independent developer | Author | Consultant |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Reactive load | low early in a career, medium for a principal investigator | medium | high | medium | high | low | medium to high |
| External dependence | medium: supervisor, co-authors, reviewers, funders | low: the department or the school | medium: the providers of the services | medium: customers, contractors | medium: upstream projects, contributors | medium: editor, interviewees | high: clients, subcontractors |
| Imposed deadlines | few, hard: submissions and calls; on tasks, the checks run for the supervisor and the letters of recommendation | many, small: grading and reports, on tasks | rare: the withdrawal of a service, disclosures | few: the runway, as a hard deadline | rare | few, contractual: the manuscript and the deliveries of parts | many, contractual |
| Time sold or owed | none | the lessons of the term | none | none | none | none | retainers, time sold |
| Delegation | AI agent runs; the students and the staff of a principal investigator | — | a second administrator, where one exists | contractors | rare | rare | subcontractors |
| Accountability | one, the supervisor; several for a principal investigator: the institution and the funders | one: the department or the school | two: the team and its lead | several: the customers and the investors; an authority and the accountant for the role of administrator | one: the users | one, the editor; an authority and the accountant for the role of administrator | one client per engagement; an authority and the accountant for the role of administrator |
| Quantifiable cost | no | no | no | yes: revenue and burn | rarely | no | yes: fees and penalties |

## Types of deliverable

| Dimension | Research | Teacher | Platform administrator | Solo founder | Independent developer | Author | Consultant |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Types of deliverable | `abstract`, `article`, `poster`, `talk`, `software`; `chapter`, `thesis`, or `grant-proposal`, `review`, `supervision`, by variant | `course` | `platform`, `tutorial` | `offer`, `product` | `library` | `chapter`, `article` | `proposal`, `engagement`, `retainer` |
| Early milestones on the product | argument plan written; minimal version running end to end; aims of a grant stated on one page | assessment of the course stated | the change running on one repository or one case; worked example of a tutorial | offer shown to customers; minimal version running end to end | prototype running end to end, the gate of a release, with `decides: [continue, drop]` | plan of the chapter or of the piece | outline of the proposal; first version of the result |

Each [roadmap](../kernel/objects/milestone.md#^roadmap) template proposed by a profile opens on an [early milestone on the product](../kernel/objects/milestone.md#^early-milestone), reached by the agent.

## Characteristic failure

Each instance has its form of the displacement of ends by means, and a second failure that its dominant modulator produces.

| Profile | Means displace ends | Second failure | Rule of the kernel that bears on it |
| --- | --- | --- | --- |
| Research | tools built for days without a result | learning and reading receive no time; for a principal investigator, supervision and grants displace writing | [pull rule](../kernel/processes/tooling.md#^pull-rule), the shares `at_least` of the competence and of the knowledge of the field, and the [floor](../adr/allocation-by-target-output-and-direction.md) on maintaining work within the knowledge of the field |
| Teacher | materials polished beyond the needs of the assessment | grading under deadlines absorbs the time left by the lessons | [early milestone](../kernel/objects/milestone.md#^early-milestone), [feasibility test](../kernel/processes/imposed-deadlines.md) |
| Platform administrator | automation built instead of the changes needed by the team | the requests of the team leave no time for the standard of the platform | [reserve and triage](../kernel/processes/reactive-work.md), the [floor](../adr/allocation-by-target-output-and-direction.md) on maintaining work within the platform |
| Solo founder | a platform built before the product is wanted | discovery stops once building starts | [early milestone](../kernel/objects/milestone.md#^early-milestone), [drop by value](../kernel/processes/uncertainty-control.md#^drop-by-value), the share `at_least` of the knowledge of the field |
| Independent developer | an engine built instead of the application | the queue of issues decides the content of the releases | [reserve and triage](../kernel/processes/reactive-work.md) |
| Author | a note system refined instead of the text | reading without end before drafting | [pull rule](../kernel/processes/tooling.md#^pull-rule), [early milestone](../kernel/objects/milestone.md#^early-milestone) |
| Consultant | templates polished between engagements | all capacity is sold, and the floors receive no time | [feasibility test](../kernel/processes/imposed-deadlines.md), [floors](../adr/allocation-by-target-output-and-direction.md) |

## Domains at the boundary

The second review tested further domains against the kernel:

| Domain | Fit | What it required |
| --- | --- | --- |
| Researcher who teaches | fits | the research profile and the teacher profile merged: two roles, whose lectures are appointments |
| Clinician-scientist | fits, near the boundary | the rota as appointments, the response mode `immediate` for on-call, and the check of `discretion_min` |
| Parent-carer with a side project | fits | the [availability](../kernel/objects/availability.md) with a short minimum block, and slots in place of blocks |
| Freelance designer | fits | several parties to whom the agent is accountable, review loops and dates set by clients |
| Principal investigator of a lab | fits as a variant of the research profile, partly | the relation `delegates` covers the work handed to the staff of the lab; the allocation of the work of the lab is outside the kernel |

## What the comparison shows

- **The same buckets recur across the instances.** On the outer side, buckets attach to the deliverables of the main role and to the type `domain-competence` in every profile. Buckets also attach to the types of asset of the nature artifact in every profile except research, since the typical researcher keeps no tool suite. On the inner side, a floor bounds the planned maintaining work. The reserve that serves requests, the reserve for repairs and the reserve of the overhead complete the set. A second role occurs where the agent holds two, and the profiles of the two roles then merge. The differences lie in the amounts, the bounds and the modulators, which supports their separation in the [dimensions](../kernel/foundations/dimensions.md).
- **Standing deliverables occur in every profile except the author.** A supervision, a course, a platform, a library, a product in operation and a retainer never complete, keep a standard and receive maintaining work. The cap counts the endeavors that change them, whereas the standing deliverables take no place under it.
- **The knowledge of the field replaces the floors on reading, watching and discovery.** Every profile except the author proposes a bucket of the outer side on the type `field-knowledge`, whose share `at_least` protects *surveying* and *discovering*. Each of them also proposes a floor on maintaining work `within` that bucket, and that floor protects *watching*.
- **Planned maintaining work is bounded by a band.** Every profile proposes the floor of the band. The sketch of the author also proposes the ceiling of the band, `within` the bucket of the tools, since the tools of the agent displace its deliverables there. The urgent repairs enter laterally, because they cannot wait, and draw on the reserve for repairs in every profile.
- **Each modulator dominates one instance or two.** The dominant modulators are the following:
  - reactive load, for the developer and the platform administrator;
  - deadlines and cost, for the consultant;
  - cost and a single hard deadline, for the founder;
  - the fixed calendar of the lessons, for the teacher. Research and authorship are the instances closest to the [minimal core](../kernel/foundations/core-and-options.md#^core).
- **The floors are hardest to keep where the worth is cardinal.** A billable hour has an observed price and an hour of training has none, which is the case that the ninth [commitment](../kernel/foundations/commitments.md#^c-valuation) addresses.
