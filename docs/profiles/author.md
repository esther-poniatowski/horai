---
tags:
  - profile
  - wip
index: "[Profiles](docs/profiles/_index.md)"
aliases:
  - Author profile
---
# Author

> [!QUESTION] Goal: which values configure the kernel for the author of a long work, who answers to an editor and to one contractual date?

> [!WARNING] Sketch
> This profile tests the generality of the kernel. No use has validated its values.

## Roles and aims

The agent settings declare the roles and the aims in the form stated by the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md). Each role lists its missions in `missions`, the types of deliverable that it delivers in `delivers`, and the types of asset that serve it in `served_by`. The agent declares an aim only to state criteria, and the profile proposes no aim.

- **Author.** The editor evaluates this role, and the role lists that party in `evaluated_by`, a party of the kind `editor`, such as `evaluated_by: [series-editor]`. The role delivers the types `chapter` and `article`, the chapters of the book and the articles drawn from it. The types of asset of the tools of the agent and the type `domain-competence` serve the role. The profile proposes the mission "advances the book to the text delivered to the editor" in `missions`.
- **Administrator.** An authority and the accountant of the agent evaluate this role. The role lists in `evaluated_by` one party of the kind `authority` and one party of the kind `accountant`, such as `evaluated_by: [authority, accountant]`, an example value. The bucket `administration` attaches to the deliverables of this role. The role and the types that it delivers are example values: contracts and invoices. No type of asset serves the role. The profile proposes the mission "discharges the administrative obligations of the agent" in `missions`.

## Buckets

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md) states.

| Bucket | Attachment | Allocation |
| --- | --- | --- |
| `book` | outer: `{deliverables_of: author}` | a share, `exact`, the largest of the profiles |
| `tools` | outer: `{asset_types: [...]}`, the types of asset of the nature artifact that hold the tools of the agent, such as the note system and the toolchain | a share, `at_most`, low |
| `craft` | outer: `{asset_types: [domain-competence]}` | a share, `at_least` |
| `administration` | outer: `{deliverables_of: administrator}` | no amount proposed; the blocks outside the hours of high energy |
| `maintenance` | inner, proposed: `{effect: maintains}`, over the whole plan | a share, `at_least`, a floor; no amount proposed |
| `tools-maintenance` | inner, proposed: `{effect: maintains}`, `within` the bucket `tools` | a share, `at_most`, a ceiling; no amount proposed |
| `requests` | `none`: the reserve that serves requests | a reserve, small |
| `repairs` | `none`: the reserve for repairs, drawn on by the urgent repairs | a reserve, sized from the logged load of the repairs |
| `overhead` | `overhead` | a reserve per week, of at most `PT1H25M` by default |

The other types of asset, such as templates and the type `field-knowledge`, have no bucket in this sketch, although the shares of the outer side must cover all of its categories. The sketch holds no bucket on reading, since the decision on allocation retires the buckets on activities.

The sketch bounds the planned maintaining work, deferred fixes included, by the two sides of a [band](../adr/allocation-by-target-output-and-effect.md), on two scopes:

- the floor `maintenance`, over the whole plan, bounds that work from below. Its sources include the entries of the [register of debt](../kernel/processes/tooling.md#^debt) on a chapter or on the note system, whose tasks state `trigger: debt`;
- the ceiling `tools-maintenance` bounds the planned maintaining work on the tools, since a refined note system displaces the text.

A fault of the toolchain is fixed at once when it blocks work on the text, as an urgent repair drawn from the reserve `repairs`. Another fault of the toolchain is deferred, and its fix counts under the ceiling `tools-maintenance`.

The floor on maintaining work has no default amount, as the decision on allocation states, and the sketch proposes no amount yet.

The meetings with the editor and the events of publicity are appointments, removed from the plannable time. An appointment may state the type of deliverable expected for it, and the work of that deliverable prepares the appointment, as the [preparation of an appointment](../kernel/processes/capacity-allocation.md#^preparation) states. Any other appointment states the duration of its preparation when it needs one. That duration replaces the bound per appointment of the former profile. The budget of a preparation is reserved in the weeks in which its tasks are committed, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states. Its hours count against that reserve, not against the shares. Each task of a preparation reads the start of its appointment as a derived deadline, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states. The bucket that receives the hours of an appointment remains open in the decision on buckets.

## Types of deliverable

Each type states a [roadmap](../kernel/objects/milestone.md#^roadmap) template, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. The templates below are proposals of the profile. The first milestone of each template is its [early milestone on the product](../kernel/objects/milestone.md#^early-milestone), and a milestone reached by a party names in parentheses the kind of party written in its `reached_by`, which each deliverable resolves to one of its declared parties, as the [milestone](../kernel/objects/milestone.md#^milestone) states. The default domain profile ships the kind `editor`. The domain profile proposed by the author profile declares in `party_kinds` the kind `publication`, and the kinds `authority` and `accountant` of the parties that evaluate the role of administrator.

| Type | Description | Predictability | Proposed roadmap template |
| --- | --- | --- | --- |
| `chapter` | advances one part of the book to the text delivered to the editor | `exploratory` | plan of the chapter complete, with the argument of each section · draft complete · delivered to the editor · reviewed (`editor`) · revised |
| `article` | publishes a piece drawn from the book, derived from one chapter | `routine` | plan of the piece complete · draft complete · submitted · decision received (`publication`) |

## Cadences

| [Cycle](../kernel/objects/cycle.md) | Author |
| --- | --- |
| Round | synchronized with the deliveries to the editor |

## Settings of a typical agent

The profile proposes the values below for the [agent settings](../specification/agent-settings-record.md) of a typical agent, beside the enabled mechanisms of the next section:

- **Worth.** `scale: ordinal`.
- **Energy.** No span of `energy.high` is proposed, since the hours of high energy differ between agents.
- **Parameters.** No override is proposed: the defaults of the [parameters](../kernel/foundations/parameters.md#^parameter-table) apply.

## Enabled mechanisms

| Mechanism | Setting |
| --- | --- |
| Reactive work | on, light |
| External parties | on: the editor is the party to whom the agent is accountable (`reviews`, `imposes`); the publications of the articles (`reviews`); interviewees and archives (`supplies`, with a latency) |
| Imposed deadlines | on: the delivery of the manuscript is a `hard` deadline on an umbrella milestone, dependent on the milestones of every chapter; a delivery of a part agreed with the editor is the deadline of the milestone `delivered to the editor` of its chapter |

The latency of the editor on a chapter is a few weeks, and each publication has its own latency on an article. Each latency is logged per party, as the decision on [parties and derived deliverables](../adr/parties-and-derived-deliverables.md) states.

## Notes specific to the domain

- **One buffer for the manuscript.** The deadline of the manuscript spans every chapter, so it is placed on an umbrella milestone, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. The manuscript is then a deliverable of its own, whose milestone of delivery carries the date and depends on the milestones of the chapters through `depends_on`. The sketch does not yet propose the type of the manuscript or its roadmap template. The [buffer](../kernel/objects/deadline.md#^buffer) of that deadline pools the margins of all chapters, and the deliveries of parts are tested with it in the [cumulative test](../kernel/processes/imposed-deadlines.md#^feasibility-test).
- **Dates set by the author.** The author may set itself a date for a chapter before the deadline of the manuscript. That date is no deadline, but an `intended_by` on the milestone `delivered to the editor` of the chapter. The planning reads that date when it places the work, and the adjustments of the test of feasibility never read it, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states.
- **Reading has no natural end.** The plan of a chapter is its early milestone on the product. The reading that precedes the plan is bounded by the budget of its work package and by the checkpoint, as the decision on milestones and roadmaps states. The reading that a chapter needs is a task of a work package of the chapter, charged to `book`. The reading with a deferred payoff serves the asset of the type `field-knowledge`, of the nature attainment, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states. This sketch holds no bucket for that asset.
- **Pieces and editions.** An article drawn from a chapter names that chapter in `derived_from`. A second edition of the book is a new one-shot deliverable, which names the first edition in `derived_from`, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states.
- **Endeavors on the tools.** The note system and the toolchain are standing assets. A first version of a tool, or a bounded change of the note system, is an endeavor that names its asset in `serves`. A tool abandoned is retired, by the event `retired`.
- **Interviews are handed off first.** A request for an interview is made before the drafting that could run in parallel, by the [key of the hand-off](../kernel/processes/task-selection.md#^hand-off-key).
