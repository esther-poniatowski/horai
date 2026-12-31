---
tags:
  - decision
status: accepted
created: 2026-11-20
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Dates and urgency
  - Deadline of a task
  - Scheduled date
  - Intended date
  - Ready date
  - Latest start
---
# Dates and urgency

> [!QUESTION] Goal: which records carry which kinds of date, who sets each date, and which rule reads it, so that urgency remains meaningful?

The decision on [milestones and roadmaps](milestones-and-roadmaps.md) placed every deadline on a milestone. An assessment against the reference frameworks found four defects in that placement:

- **A promised date had no record.** A request accepted with a date, such as a quick check run for the supervisor, has its date on no milestone, and a loose task names none.
- **Small imposed dates distorted the milestones.** A date imposed on one grading task would become a milestone, which resets the signal of a stalled roadmap and counts toward the aims, although it marks no progress of a product.
- **A self-set date had no field on a milestone.** A date such as "the draft by 15 December" is no deadline, since the agent can move it alone, and `scheduled` existed only on tasks.
- **No date excluded a task before a fact of the world.** Grading cannot start before the copies are handed in, and `proposed_for` only shows a task to a planning.

## Decision

- **Three dates set by three authors.** Each kind of date has one author and one rule that reads it:

  | Field | Set by | On | Read by |
  | --- | --- | --- | --- |
  | `deadline: {due_by, strictness, party}` or `deadline: {due_by, strictness, resource}` | a party, which the deadline names, or the exhaustion of a resource, such as the runway of a founder | a milestone or a task | the test of feasibility of deadlines and its adjustments |
  | `scheduled_for` | a planning | a milestone or a task | the urgency of the work, and the report of a missed date |
  | `intended_by` | the user, as a margin before a deadline or a commitment to oneself | a milestone or a task | the planning, when it places the work and sets `scheduled_for`; never the adjustments of the test of feasibility, which may cut other work |

  A date that the agent sets for itself is never a deadline: a deadline names the party that relies on it, or the resource whose exhaustion fixes it.
- **Deadline of a task.** A task may carry a deadline when its completion is what the party receives, such as grades returned to students or a check run for a supervisor. A work package states no deadline, and derives the earliest deadline of its tasks, which the selection of tasks reads. The deadline of an endeavor is the deadline of its last milestone.
- **Deadline of a preparation.** A task that prepares an appointment reads the start of the appointment as a derived deadline.
- **Ready date.** A task may state `ready_from`, the earliest date at which it can start, set by a fact of the world. Before that date, the task is not ready, and the selection skips it.
- **Past proposal.** When `proposed_for` holds a past date, it reads as the next day planning, and `check` reports that date.
- **Urgency.** A task becomes urgent when its `scheduled_for` is reached, or when its latest start is reached. The latest start is the deadline less the budget of the work before it, as the retroplanning computes it. `check` reports a `scheduled_for` later than the latest start.
- **Feasibility at every planning.** The test of feasibility of deadlines belongs to the operation *assess*, which every cycle may declare. Each planning tests the deadlines within its own horizon, with the capacity counted at the grain of the cycle below it: the season by rounds, the round by weeks, the week by days, and the day by hours.
- **Names of the date fields.** A field that holds a date is named by a participle and a preposition, and each preposition keeps one meaning. The rule covers every field that holds a date, on every record:

  | Preposition | Meaning | Fields |
  | --- | --- | --- |
  | `on` | the exact day of a fact | `starts_on`, `reached_on`, formerly `reached`, `follow_up_on`, formerly `follow_up`, `sent_on` and `received_on`, formerly `sent` and `received`, `accepted_on` of the review of a request, formerly `accepted`, `ends_on` of an iteration beside its `starts_on`, formerly `end` and `start`, and the day `on` of an event |
  | `at` | the exact moment of a fact, with its offset | the moment `at` of an event, such as the events recorded by members, `joined_at` and `left_at` of a member, formerly `joined` and `left`, and `arrived_at` and `responded_at` of a request entry, formerly `arrived` and `responded` |
  | `for` | the period or the day targeted | `proposed_for`, `scheduled_for`, formerly `scheduled`, and `marked_for` |
  | `by` | the latest date | `intended_by`, `due_by`, the date of a deadline, and `fallback_by` of a request, formerly `fallback` |
  | `from` | the earliest date | `ready_from` |

## Constraints that decide the design

- **A date is read by one rule, or it is a false date.** Each kind of date above has one reader.
- **The frameworks date single actions, and separate self-set dates from deadlines.** Getting Things Done keeps day-specific actions on the calendar and rejects self-set due dates. Things separates "When" from "Deadline", Todoist a date from a deadline, and OmniFocus a planned date from a due date, as the assessment of the dates found. Kanban places a due date on a work item, and MS Project constrains one task by "Finish No Later Than".
- **A self-imposed deadline helps the work.** Self-imposed deadlines improve performance over none (Ariely and Wertenbroch, 2002, stated from memory and unchecked), which justifies a field for the date that the user intends.
- **The procedure of the plannings is homogeneous.** The decision on [cycles, horizons and operations](cycles-horizons-and-operations.md) gives every cycle one policy, so the test of feasibility runs at every planning that declares *assess*, and not at the week only.

## Options weighed

- **Deadlines on milestones only.** Rejected by the author: a promised date on a task has no record, and small imposed dates distort the milestones.
- **A deadline on any record.** Rejected: a work package derives its date from its tasks, and an endeavor from its last milestone.
- **A self-set deadline of strictness `self`.** Rejected by the author in favour of a separate field set by the user.
- **The condition before which a task cannot start, recorded as a wait.** Rejected: a wait names a party, and a fact of the calendar has none.
- **`planned_for` in place of `scheduled_for`.** Rejected by the author: "scheduled" keeps its sense in project scheduling, the date of the plan committed by a planning.
- **`wanted_by` or `margin_date` for the date of the user.** Rejected by the author in favour of `intended_by`.
- **The test of feasibility at the week only.** Rejected by the author: every planning follows one procedure.

## Consequences

- This decision replaces, in the decision on [milestones and roadmaps](milestones-and-roadmaps.md), the placement of deadlines on milestones only, and its rejection of a deadline on a task.
- The decision on [explicit names](explicit-names.md) records the renamed fields.
- The command of the deadlines and the selection of tasks read the latest start of each task that has a budget; the budget of a task under a deadline becomes required.
- This decision is amended in place on 2026-11-20: a past date in `proposed_for` reads as the next day planning.
