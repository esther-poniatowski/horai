---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Views
  - Views of a plan
---
# Views

> [!QUESTION] Goal: which views of a plan are generated, and which question does each answer?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

Each view is computed from the records and is never authored. No view displays the backlog. The parts marked with an option appear only when the option is turned on.

| View | Question answered | Records read | Content |
| --- | --- | --- | --- |
| Milestones | where does each endeavor stand, and what comes next? | agent settings, deliverables, assets, endeavor records, work packages, waits, deadlines | per role and aim, its deliverables, and per standing output, its endeavor records; per [endeavor](level-records.md#^endeavor), its status and its [roadmap](../kernel/objects/milestone.md#^roadmap), with the milestones reached and the next milestone; the [graph of work packages](../kernel/objects/dependency.md#^work-package-graph) with the successor work and the external dependencies; per work package committed for the current iteration of the cycle that commits it, the round by default, the time consumed against the budget; per deadline, its slack, the buffer consumed against the work done, and the latest start of each work package under it, with the full [retroplanning](../kernel/objects/deadline.md#^retroplanning) on demand |
| Week | what is committed now, and what is awaited? | tasks in the state `week`, calendar, waits, requests, team, log of plannings | the tasks grouped by bucket of the outer side, the side that labels the blocks, in the order of the [selection rule](../kernel/processes/task-selection.md#^selection-rule), with the marks of the day; the blocks and the appointments; the follow-ups due; the requests open, by response mode; the waits on each member; the digest of the events recorded by members since the last day planning, which the day planning reads |
| Tooling register | which work on assets is open, and which work uses each asset? | assets, their endeavor records, their work packages, the work packages that state an asset in `depends_on` | each asset with its endeavor records and its open work packages, and the work packages that use it |
| Weekly report | what was decided and completed over the week? | decision entries, completed tasks, clock entries | per deliverable, the decisions of the week with their rationales, and the tasks completed, as the [feedback process](../kernel/processes/feedback.md#^weekly-report) states; the hours of each [workstream](../kernel/objects/activity.md#^workstream), production, maintenance, capability building, overhead and none |

The view "Milestones" was formerly named "Roadmap". The decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) renamed the view so that the term "roadmap" names one object. The digest and the waits on members follow the decision on [members and delegation](../adr/members-and-delegation.md), and the hours of each workstream follow the decision on [workstreams and direction](../adr/workstreams-and-direction.md). The week planning also reads the events of the tasks of members that await a decision.

> [!NOTE]
> A planning lists the backlog by the command `horai list`, as the decision on [tracking and planning](../adr/tracking-and-planning.md#^listing) states. The waits, the requests, the deviations and the digest are parts of the week view, and the hours per workstream are part of the weekly report, so that the number of views stays at four. A further view is added only under the condition that the [feedback process](../kernel/processes/feedback.md) states.
