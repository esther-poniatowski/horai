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

- **Author.** The editor evaluates this role. The role holds one aim for each type of deliverable below: the chapters of the book and the articles drawn from it.
- **Administrator.** The bucket `administration` attaches to the types of deliverable of this role. The role and its aims are example values: contracts and invoices.

## Buckets

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) states.

| Bucket | Attachment | Allocation |
| --- | --- | --- |
| `book` | outer: the types of deliverable of the role of author | a share, `exact`, the largest of the profiles |
| `tools` | outer: the types of capability other than the competence of the agent, such as the note system and the toolchain | a share, `at_most`, low |
| `craft` | outer: the competence of the agent, a capability | a share, `at_least` |
| `administration` | outer: the types of deliverable of the role of administrator | no amount proposed; the blocks outside the hours of high energy |
| `reading` | inner: the tasks of the activity *surveying* | a share, `at_least` |
| `requests` | the reserve that serves requests, without category | a reserve, small |
| `overhead` | the overhead | a reserve per week, of at most `PT1H45M` by default |

The process assets have no bucket in this sketch, although the shares of the outer side must cover all of its categories.

The meetings with the editor and the events of publicity are appointments, removed from the plannable time. An appointment may state the type of deliverable expected for it and the duration of its preparation. That duration replaces the bound per appointment of the former profile. The budget of a preparation is reserved in the weeks in which its tasks are committed, as the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md) states. Its hours count against that reserve, not against the shares. The bucket that receives the hours of an appointment remains open in the decision on buckets.

## Types of deliverable

| Type | Description | Predictability | Starting phase | Stages |
| --- | --- | --- | --- | --- |
| `chapter` | advances one part of the book to the text delivered to the editor | `exploratory` | exploration | outline · draft · revision after the editor |
| `article` | publishes a piece drawn from the book | `routine` | delivery | draft · submission |

## Cadences

| [Cycle](../kernel/objects/cycle.md) | Author |
| --- | --- |
| Round | synchronized with the deliveries to the editor |

## Enabled mechanisms

| Mechanism | Setting |
| --- | --- |
| Reactive work | on, light |
| External parties | on: the editor is the party to whom the agent is accountable (`reviews`, `imposes`); the publications of the articles (`reviews`); interviewees and archives (`supplies`, with a latency) |
| Imposed deadlines | on: the delivery of the manuscript is a `hard` deadline over every chapter; the deliveries of parts agreed with the editor are deadlines on deliverables |
| Worth | ordinal |

The latency of the editor on a chapter is a few weeks, and each publication has its own latency on an article. Each latency is logged per party, as the decision on [parties and derived deliverables](../adr/parties-and-derived-deliverables.md) states.

## Notes specific to the domain

- **One buffer for the manuscript.** The deadline of the manuscript lies over every chapter, so its [buffer](../kernel/objects/deadline.md#^buffer) pools the margins of all chapters, and the deliveries of parts are tested with it in the [cumulative test](../kernel/processes/imposed-deadlines.md#^feasibility-test). This deadline lay on a purpose, whose record is retired, and the records do not yet state the object that carries it.
- **Reading has no natural end.** The passage from exploration to validation is a [transition of phase](../kernel/objects/phase.md) decided at a round planning. Afterwards, the reading that a chapter needs is a task of a work package of the chapter, charged to `book`. That task also counts toward the floor of `reading`, since that floor holds every task of surveying. The former minimum on the reading of sources held only the reading tied to no chapter.
- **Interviews are handed off first.** A request for an interview is made before the drafting that could run in parallel, by the [key of the hand-off](../kernel/processes/task-selection.md#^hand-off-key).
