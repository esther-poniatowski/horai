---
tags:
  - profile
index: "[Profiles](docs/profiles/_index.md)"
aliases:
  - Comparison of instances
---
# Comparison of instances

> [!QUESTION] Goal: what do the instances of the problem share, and on which dimensions do they differ?

The levels below are qualitative judgments, and none is measured.

## Buckets by attachment

Each row groups the [buckets](../kernel/objects/bucket.md) that share an attachment, under the decision on [allocation by target output and direction](../adr/allocation-by-target-output-and-direction.md). The last row groups the appointments. An appointment is removed from the plannable time, and the bucket that receives its hours remains open in the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md).

| Attachment | Research | Solo founder | Independent developer | Author | Consultant |
| --- | --- | --- | --- | --- | --- |
| Outer: the deliverables of the main role | articles, abstracts, posters, talks, chapters, software | offers, releases | prototypes, releases | chapters, articles | proposals, engagements |
| Outer: the types of asset of the nature artifact | research tools | internal tooling | build and infrastructure | note system, toolchain | templates, processes |
| Outer: the competence of the agent, an asset of the nature attainment | mathematics | new skills | new techniques | craft | upskilling |
| Outer, proposed: the knowledge of the field, two assets of the nature attainment | state of the art, open problems | market, needs of customers | ecosystem, needs of users | — | market, needs of clients |
| Outer: the deliverables of the role of administrator | — | administration | — | administration | accounting |
| Outer: the deliverables of a second role | teaching, if assigned | — | — | — | — |
| Inner, proposed: a floor on the direction `maintains`, for planned maintaining work | over the whole plan: recurring tasks, debt | `within` the product: dependencies, debt | `within` the releases: dependencies, debt | over the whole plan: debt | over the whole plan: debt |
| Inner, proposed: a floor on the direction `maintains` `within` the knowledge of the field | *watching* | *watching* | *watching* | — | *watching* |
| Inner, proposed: a ceiling on the direction `maintains`, the upper side of the band | `within` the tools | — | — | `within` the tools | — |
| Urgent repairs, served by the reserve for repairs | faults of the tools that block work | outages | defects that break a use | faults of the toolchain that block the writing | errors reported by clients |
| Reserve that serves requests | correspondence | customer support | issues, contributions | correspondence | client requests |
| Reserve of the overhead | planning | planning | planning | planning | planning |
| Appointments | supervision, lab meetings | investors, partners | community | editor, publicity | client meetings, time sold |

## Modulators

| Modulator | Research | Solo founder | Independent developer | Author | Consultant |
| --- | --- | --- | --- | --- | --- |
| Reactive load | low | medium | high | low | medium to high |
| External dependence | medium: supervisor, co-authors, reviewers | medium: customers, contractors | medium: upstream projects, contributors | medium: editor, interviewees | high: clients, subcontractors |
| Imposed deadlines | few, hard: submissions; on tasks, the checks run for the supervisor and grading | few: the runway, as a hard deadline | rare | one, contractual, over the whole manuscript | many, contractual |
| Time sold or owed | none, or teaching | none | none | none | retainers, time sold |
| Delegation | members, AI agent runs | contractors | rare | rare | subcontractors |
| Accountability | one | several investors, or none | none, or a sponsor | one | one per engagement |
| Quantifiable cost | no | yes: revenue and burn | rarely | no | yes: fees and penalties |

## Types of deliverable

| Dimension | Research | Solo founder | Independent developer | Author | Consultant |
| --- | --- | --- | --- | --- | --- |
| Types of deliverable | `abstract`, `article`, `poster`, `talk`, `chapter`, `software` | `offer`, `release` | `prototype`, `release` | `chapter`, `article` | `proposal`, `engagement` |
| Early milestones on the product | argument plan; minimal version running end to end | offer shown to customers; minimal version running end to end | minimal prototype; main change running in a build | plan of the chapter or of the piece | outline of the proposal; first version of the result |

Each profile proposes a [roadmap](../kernel/objects/milestone.md#^roadmap) template for each of its types, and each template opens on an [early milestone on the product](../kernel/objects/milestone.md#^early-milestone).

## Characteristic failure

Each instance has its form of the displacement of ends by means, and a second failure that its dominant modulator produces.

| Profile | Means displace ends | Second failure | Rule of the kernel that bears on it |
| --- | --- | --- | --- |
| Research | tools built for days without a result | learning and reading receive no time | [pull rule](../kernel/processes/tooling.md#^pull-rule), the shares `at_least` of the competence and of the [knowledge of the field](../adr/outputs-capital-and-investments.md), and the [floor](../adr/allocation-by-target-output-and-direction.md) on maintaining work within the knowledge of the field |
| Solo founder | a platform built before the product is wanted | discovery stops once building starts | [early milestone](../kernel/objects/milestone.md#^early-milestone), [drop by value](../kernel/processes/uncertainty-control.md#^drop-by-value), the share `at_least` of the knowledge of the needs of the customers |
| Independent developer | an engine built instead of the application | the queue of issues decides the content of the releases | [reserve and triage](../kernel/processes/reactive-work.md) |
| Author | a note system refined instead of the text | reading without end before drafting | [pull rule](../kernel/processes/tooling.md#^pull-rule), [early milestone](../kernel/objects/milestone.md#^early-milestone) |
| Consultant | templates polished between engagements | all capacity is sold, and the floors receive no time | [feasibility test](../kernel/processes/imposed-deadlines.md), [floors](../adr/allocation-by-target-output-and-direction.md) |

## Domains at the boundary

The second review tested further domains against the kernel:

| Domain | Fit | What it required |
| --- | --- | --- |
| Doctoral researcher with teaching | fits | a second role, teacher, whose lectures are appointments |
| Clinician-scientist | fits, near the boundary | the rota as appointments, the response mode `immediate` for on-call, and the check of `discretion_min` |
| Parent-carer with a side project | fits | the [availability](../kernel/objects/availability.md) with a short minimum block, and slots in place of blocks |
| Freelance designer | fits | several parties to whom the agent is accountable, review loops and dates set by clients |
| Principal investigator of a lab | partly | the relation `delegates` covers the work handed to the staff of the lab; the allocation of the work of the lab is outside the kernel |

## What the comparison shows

- **The same buckets recur in every instance.** On the outer side, buckets attach to the deliverables of the main role, to the types of asset of the nature artifact and to the competence of the agent. On the inner side, a floor bounds the planned maintaining work. The reserve that serves requests, the reserve for repairs and the reserve of the overhead complete the set. A second role occurs where an affiliation assigns one, such as assigned teaching in research. The differences lie in the amounts, the bounds and the modulators, which supports their separation in the [dimensions](../kernel/foundations/dimensions.md).
- **The knowledge of the field replaces the floors on reading, watching and discovery.** The decision on allocation retires the buckets on activities and on types produced. The decision on [outputs, capital and investments](../adr/outputs-capital-and-investments.md) declares two assets of the nature attainment: the knowledge of the state of the art and the knowledge of needs and open problems. Four profiles propose a bucket of the outer side on both assets. Its share `at_least` protects *surveying* and *discovering*. Each of them also proposes a floor on maintaining work `within` that bucket, and that floor protects *watching*. The sketch of the author holds no such bucket.
- **Planned maintaining work is bounded by a band.** The band bounds the maintaining work committed by a planning before its iteration, deferred fixes included, as the decision on [allocation by target output and direction](../adr/allocation-by-target-output-and-direction.md) states. Every profile proposes the floor of the band. Where the tools of the agent displace its deliverables, the research profile and the sketch of the author also propose the ceiling of the band, `within` the bucket of the tools. The urgent repairs enter laterally, because they cannot wait, and draw on the reserve for repairs in every profile. Preventive and corrective work are labels of the report, which no rule of allocation reads.
- **Each modulator dominates one instance.** Reactive load dominates the developer, deadlines and cost the consultant, cost and a single hard deadline the founder. Research and authorship are the instances closest to the [minimal core](../kernel/foundations/core-and-options.md#^core).
- **The floors are hardest to keep where the worth is cardinal.** A billable hour has an observed price and an hour of training has none, which is the case that the ninth [commitment](../kernel/foundations/commitments.md#^c-valuation) addresses.
