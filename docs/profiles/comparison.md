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

Each row groups the [buckets](../kernel/objects/bucket.md) that share an attachment. The last row groups the appointments. An appointment is removed from the plannable time, and the bucket that receives its hours remains open in the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md).

| Attachment | Research | Solo founder | Independent developer | Author | Consultant |
| --- | --- | --- | --- | --- | --- |
| Outer: the deliverables of the main role | articles, abstracts, posters, talks, chapters, software | offers, releases | prototypes, releases | chapters, articles | proposals, engagements |
| Outer: the capabilities other than the competence, or the process assets | research tools | internal tooling | build and infrastructure | note system, toolchain | templates, processes |
| Outer: the competence of the agent | mathematics | new skills | new techniques | craft | upskilling |
| Outer: the deliverables of the role of administrator | — | administration | — | administration | accounting |
| Outer: the deliverables of a second role | teaching, if assigned | — | — | — | — |
| Inner: reading, watching or discovery | surveying, watching | interviews of customers | ecosystem watch | source reading | market watch |
| Inner: maintenance or debt | maintenance of the vault and the tools | — | dependencies, debt | — | — |
| Reserve that serves requests | correspondence | customer support | issues, contributions | correspondence | client requests |
| Reserve of the overhead | planning | planning | planning | planning | planning |
| Appointments | supervision, lab meetings | investors, partners | community | editor, publicity | client meetings, time sold |

## Modulators

| Modulator | Research | Solo founder | Independent developer | Author | Consultant |
| --- | --- | --- | --- | --- | --- |
| Reactive load | low | medium | high | low | medium to high |
| External dependence | medium: supervisor, co-authors, reviewers | medium: customers, contractors | medium: upstream projects, contributors | medium: editor, interviewees | high: clients, subcontractors |
| Imposed deadlines | few, hard: submissions | few: the runway, as a hard deadline | rare | one, contractual, over the whole manuscript | many, contractual |
| Time sold or owed | none, or teaching | none | none | none | retainers, time sold |
| Delegation | members, AI agent runs | contractors | rare | rare | subcontractors |
| Accountability | one | several investors, or none | none, or a sponsor | one | one per engagement |
| Quantifiable cost | no | yes: revenue and burn | rarely | no | yes: fees and penalties |

## Types of deliverable

| Dimension | Research | Solo founder | Independent developer | Author | Consultant |
| --- | --- | --- | --- | --- | --- |
| Types of deliverable | `abstract`, `article`, `poster`, `talk`, `chapter`, `software` | `offer`, `release` | `prototype`, `release` | `chapter`, `article` | `proposal`, `engagement` |

The phases keep the names of the kernel in every profile.

## Characteristic failure

Each instance has its form of the displacement of ends by means, and a second failure that its dominant modulator produces.

| Profile | Means displace ends | Second failure | Rule of the kernel that bears on it |
| --- | --- | --- | --- |
| Research | tools built for days without a result | learning and reading receive no time | [pull rule](../kernel/processes/tooling.md#^pull-rule), [floors](../adr/buckets-and-capacity-allocation.md) |
| Solo founder | a platform built before the product is wanted | discovery stops once building starts | [phase](../kernel/objects/phase.md), [stop by value](../kernel/processes/uncertainty-control.md#^stop-by-value) |
| Independent developer | an engine built instead of the application | the queue of issues becomes the roadmap | [reserve and triage](../kernel/processes/reactive-work.md) |
| Author | a note system refined instead of the text | reading without end before drafting | [pull rule](../kernel/processes/tooling.md#^pull-rule), [phase](../kernel/objects/phase.md) |
| Consultant | templates polished between engagements | all capacity is sold, and the floors vanish | [feasibility test](../kernel/processes/imposed-deadlines.md), [floors](../adr/buckets-and-capacity-allocation.md) |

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

- **Six buckets occur in every instance.** Three attach to the deliverables of the main role, to the capabilities or the process assets, and to the competence of the agent. The fourth is an inner bucket of reading, watching or discovery, and the last two are the reserves. A second role occurs where an affiliation assigns one, such as assigned teaching in research. The differences lie in the amounts, the bounds and the modulators, which supports their separation in the [dimensions](../kernel/foundations/dimensions.md).
- **Each modulator dominates one instance.** Reactive load dominates the developer, deadlines and cost the consultant, cost and a single hard deadline the founder. Research and authorship are the instances closest to the [minimal core](../kernel/foundations/core-and-options.md#^core).
- **The floors are hardest to keep where the worth is cardinal.** A billable hour has an observed price and an hour of training has none, which is the case that the ninth [commitment](../kernel/foundations/commitments.md#^c-valuation) addresses.
