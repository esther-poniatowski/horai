---
tags:
  - decision
status: accepted
created: 2026-11-18
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Plannings across cycles
  - Plannings across horizons
  - Day planning
  - Week planning
  - Strategic planning
  - Log of plannings
  - Proposal of a task
---
# Plannings across cycles

> [!QUESTION] Goal: how does a planning take in the proposals of every author and record its commitments, so that one policy serves the user and the members at every cycle?

A plan is planned at four planning horizons: the day, the week, the cycle and the strategic level. Each procedure took in work, committed it and recorded the commitment in its own way. An assessment of the procedures against the records found four defects:

- **Four forms of commitment.** The daily planning listed its marks in the log of days, the weekly review wrote `committed_week` on each task, the cycle planning wrote `cycle` on each work package, and the strategic review set the `status` of a deliverable.
- **Two records of one admission.** A task admitted into the week at the daily planning was listed in the entry of the day, and no record stated how the task entered the state `week`.
- **A proposal held by a commitment.** A member signalled an urgent task by a proposed `scheduled` date, whereas only the weekly review assigned `scheduled`.
- **Plannings not logged.** A cycle planning held was not logged, and a strategic review held was known only from the last completion of its recurring task.

## Decision

- **Names.** Each planning takes the name of its [cycle](cycles-horizons-and-operations.md): the *day planning*, formerly the daily planning; the *week planning*, formerly the weekly review; the *round planning*, formerly the cycle planning; and the *season planning*, formerly the strategic review and then the strategic planning. The activity *reviewing* and its management output, the review of a period, keep their names, since they name the retrospective step of a planning.
- **Common policy.** Every planning follows seven steps:
  1. Read the records of the cycle above, and the logs written since the last planning of the same cycle.
  2. Review the ending iteration, on the records that the cycle declares.
  3. Take in the candidates: the proposals for the cycle, then the records drawn from the plan of the cycle above, by rank and dependencies.
  4. List the proposals first.
  5. Take one of four decisions on each candidate: commit, defer, delegate or drop, as the decision on [decisions and events](decisions-and-events.md) states. A task authored by another than the user is decided only once the user has understood it.
  6. Write one entry in the log of plannings.
  7. Record each decision as an event of its record, whose field `in` names that entry.
- **Declaration of a cycle.** The plannings differ by the declaration of their cycle. The declaration replaces the six parameters first stated here, as the decision on [cycles, horizons and operations](cycles-horizons-and-operations.md) states.
- **Rules specific to a cycle.** The marks of the day remain marks, not commitments. A recurring task is always in the state `week`, and no planning commits it. The commitment of an endeavor at the season planning does not expire at the next season planning. The commitment holds until the endeavor is paused, dropped or completed, as the decision on [milestones and roadmaps](milestones-and-roadmaps.md) states.
- **Log of plannings.** Each planning held writes one entry in the log of plannings, keyed by its date and its cycle, since two plannings of different cycles may fall on one date.
  - The entry lists the decided records under `committed`, `deferred`, `delegated` and `dropped`, beside `selections`. These lists replace `not_committed`, and `not_committed` had replaced `refused`.
  - Each decided record keeps the event of the decision, whose field `in` names the entry, so that the form of the record shows its commitment. The events replace the field `committed_in`.
  - The log of plannings replaces the review log, the log of days, the field `planning.committed_week` of a task and the field `cycle` of a work package. The status of an endeavor is computed from its events, and its commitment does not expire.
- **Proposal.** Any author, the user or a member, may state on a task `proposed_for`: a date, or the key of a cycle, `day`, `week`, `round` or `season` by default.
  - A task may be proposed for every cycle. At the round planning, a proposed task prompts the creation or the choice of a work package.
  - Each planning lists first the tasks proposed for its cycle. Only a planning commits a task, and only a planning sets `scheduled_for`.
  - When a planning does not commit a proposal, its log entry records the proposal under the decision taken. A deferred proposal keeps its `proposed_for`, so that each planning of that cycle offers it again, and the planning may set a new one, as the decision on [decisions and events](decisions-and-events.md) states. The task remains in its store.
- **Urgent tasks.** The candidates that the day planning lists first, under the decision on [members and delegation](members-and-delegation.md), are the proposals of the day. A member signals an urgent task by `proposed_for` and by the importance of the task.

## Constraints that decide the design

- **One process for every author.** The user and the members record tasks in the same stores, so one rule takes in the work of both.
- **A commitment belongs to the planning that made it,** as the decision on [dates, reviews and recurring tasks](dates-reviews-and-recurring-tasks.md) states for the week.
- **The stores are spread across the projects.** If a planning recorded each commitment only on its task, the planning would rewrite the stores of the projects. The decision on [keyed records, groups of fields and requests](keyed-records-groups-and-requests.md) kept the marks of the day out of the stores for that reason.
- **Any author proposes, and one owner commits.**
  - Kanban keeps the submitted items as options until a commitment point, as the note on the [Kanban Method](../references/frameworks/kanban.md#^option) states.
  - Getting Things Done brings an item back on a date without committing it, by "date-specific triggers", as the note on [Getting Things Done and PARA](../references/getting-things-done-and-para.md) states.
  - In Scrum, outside the reference notes, "those wanting to change the Product Backlog can do so by trying to convince the Product Owner" ([Scrum Guide 2020](https://scrumguides.org/scrum-guide.html)).

## Options weighed

- **Commitments recorded by fields per horizon.** Rejected: four forms of commitment would remain, and a task committed at the day would keep two records.
- **The log of plannings without a reference on the committed record.** Rejected by the author: the form of a record would no longer show its commitment.
- **A proposal written in `scheduled_for`.** Rejected: a proposal and a commitment would look the same.
- **A proposed date without a planning horizon.** Rejected by the author in favour of a date or a cycle.
- **Proposals limited to the object that each horizon commits.** Rejected by the author: a task may be proposed for every cycle.
- **A proposal not committed, listed again at every planning, or discarded without a record.** Rejected: the first lists one decision again at each planning, and the second loses the decision.
- **`consider_at` or `bring_to` for the proposal.** Rejected in favour of `proposed_for`, whose name states that an author proposes the task.
- **"Review" in the names of the procedures.** Rejected by the author: "review" also names the check of an output, and the names of the procedures follow the cycles.

## Consequences

- This decision amends in place:
  - the [explicit names](explicit-names.md): the name "weekly review" is no longer kept;
  - the decision on [members and delegation](members-and-delegation.md), whose signal of an urgent task becomes `proposed_for`.
- This decision also replaces points of other decisions, and each of them names it in a callout:
  - the review log and the field `committed_week` of the decision on [dates, reviews and recurring tasks](dates-reviews-and-recurring-tasks.md);
  - the field `planning.committed_week` and the log of days of the decision on [keyed records, groups of fields and requests](keyed-records-groups-and-requests.md).
- The kernel notes, the procedures and the specification adopt the names and the log of plannings when they are restated.
- The [explicit names](explicit-names.md) fix the files of the log of plannings, the form of its entries, and the entry of a day planning, which holds the marks of the day.
- The decision on [cycles, horizons and operations](cycles-horizons-and-operations.md) amends this decision in place: the names of the round planning and the season planning, the review step, the candidates drawn from the plan above, the declaration of a cycle, and `committed_in`.
- The decision on [decisions and events](decisions-and-events.md) amends this decision in place: the four decisions of step 5, the lists of the log entry, and the events. The decision on [dates and urgency](dates-and-urgency.md) amends it in place by the name `scheduled_for`.
- Seven questions remain open:
  - which planning lists a task proposed for a date;
  - the effect of a task proposed for the season planning;
  - whether a proposal that a member records is an event that calls for a decision;
  - the order, at the week planning, of the proposals and of the unfinished tasks of the ending week;
  - the group of fields of a task that holds `proposed_for`, settled on 2026-12-29 by the [group `planning`](tracking-and-planning.md#^planning-group);
  - the check that compares a log entry with the references on the committed records, and which of the two prevails;
  - the expiry of a commitment at each cycle, such as a task committed into the week by a day planning.
