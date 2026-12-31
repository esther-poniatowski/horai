---
tags:
  - decision
status: accepted
created: 2026-11-15
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Keyed records
  - Groups of the fields of a task
  - Request of a task
  - Log of days
---
# Keyed records, groups of fields and requests

> [!QUESTION] Goal: how are the records of a store identified, how are the fields of a task grouped, and how does a task state its risk, its dependencies, its exchanges with parties and its marks of the day, so that each form shows only what its record admits?

The stores of actions, read as forms, exposed further defects. Ekphrasis headed each milestone and each task by its position, `#1` or `#2`, since each list entry held its identifier in a field. A task offered about thirty optional fields in one flat list, among them `stream`, `recurs` and `consumed_by` on a task of a milestone, which forbids them. A checkbox, such as `riskiest` or `main_objective`, could not be removed once set, and nothing enforced the uniqueness that the labels `riskiest` and `main objective` suggested. A dependency could name only a record of the same level and stated no reason. The hand-off and the wait of one exchange sat in four fields spread over two tasks, `hands_off`, `follow_up`, `awaits` and `verifies`, and `awaits` and `verifies` named a record of wait that horai never defined. The daily planning wrote its marks into the stores of the projects every morning. The check refused an item that stated both a budget and three durations.

> [!WARNING] Partly replaced
> The decision on [answers, decisions and outputs](answers-decisions-and-outputs.md) renames the main objective of a day the main task. The decisions on [buckets and capacity allocation](buckets-and-capacity-allocation.md) and on [answers, decisions and outputs](answers-decisions-and-outputs.md) replace the keyed streams and questions, the `stream` of a loose task, and a dependency on a question, and the decision on [stores of actions and the life of a task](stores-of-actions-and-task-life.md) retires `consumed_by`. The decision on the [ratified ontology](ratified-ontology.md) retires the holding file and `held_since`. The decision on [members and delegation](members-and-delegation.md) addresses a request to a member without `party`. The decision on [plannings across cycles](plannings-across-cycles.md) replaces `committed_week` and the log of days by the log of plannings, and states that only a planning sets `scheduled`. The decision on [wait records](wait-records.md) moves `expects`, `follow_up` and `received` of a request to the wait that the request names. The decision on [dates and urgency](dates-and-urgency.md) renames `sent`, `fallback` and `accepted` of a request `sent_on`, `fallback_by` and `accepted_on`, and the fields of the wait `follow_up_on` and `received_on`. The decision on [milestones and roadmaps](milestones-and-roadmaps.md) retires the stages and the command `stages`. The decision on [decisions and events](decisions-and-events.md) replaces the group `lifecycle` by the list `events`, and the event `cancelled` by `dropped`. The decision on [dates and urgency](dates-and-urgency.md) renames `scheduled` to `scheduled_for`, and `follow_up` to `follow_up_on`. The decision on [tracking and planning](tracking-and-planning.md) counts a work package or a task as completed for its dependents once it is completed or dropped, and a wait once it records `received_on`, and lets the user record the completion of a task with a review only once the review accepts the output.

## Decision

- **Keyed records.** The milestones, the questions and the tasks of a store, the tasks of the holding file and of the archive, the streams, the deliverable types, the stages and the parties are mappings keyed by their identifiers. The appointments keep their field `id` in a list, since one appointment held on several weekdays repeats its identifier. The order of the stages is the order of their keys.
- **Groups of fields.** A task groups `lifecycle` (`created`, `started`, `completed`, `cancelled`), `planning` (`committed_week`, `scheduled`, set by the weekly review), and `coordination` (`request`, `prepares`).
- **Variants of a task.** A task of a milestone or a question admits no `stream`, `recurs` or `consumed_by`; a loose task admits them; only a task of the holding file states `held_since`, which it must.
- **Dependencies.** An entry of `depends_on` is `{on, because}`: `on` names a milestone, a question or a task; `because`, optional, states why. An item counts as done once closed, and a task once closed or, when its request delegates no review, once the response is received.
- **Risk.** A task may state `risk: {level, reason}`, `high`, `medium` or `low`; within a quadrant, the higher level comes first, and a task without risk comes between `medium` and `low`.
- **Request.** A task that opens an exchange with a party states `coordination.request: {party, expects, sent, follow_up, fallback, received, review: {test, accepted}}`. The task is offered until the request is sent, first within its milestone and also in the request windows; it waits until the response is received; it is then offered again to process the response. A request addressed to a [member](members-and-delegation.md) omits `party`, and its `follow_up` states the expected delivery. For a delegated output, to a person or to a member, the review states the test of acceptance, the time spent after the response counts as verification, and the task is completed once the review accepts the output.
- **Log of days.** The daily planning writes the marked tasks and the main objective of each day in `log/days/<month>.yml`, of type `horai:day-log@1`. A day bears one main objective by construction, among its marked tasks.
- **Budget.** A stated budget prevails; the PERT value of three durations is the budget of an item that states none.
- **Forms.** The labels of the fields are lowercase, as Obsidian writes the properties of a note. Each categorical value bears a title and a description. The mark of a non-negotiable record is `non_negotiable_since`, so that its label announces a date.

## Constraints that decide the formats

- **A field is read by a rule, and a form offers only what its record admits.** Ekphrasis builds its forms from the properties that a schema declares, so a field forbidden by a rule must be absent from the schema of its variant.
- **Events where they happen.** The marks of a day belong to the day, as the sessions of work belong to the clock log; an exchange belongs to the task that opens it.
- **A uniqueness belongs to the scope that holds it.** One main objective per day is held by the day; the risk of a task is a level, which needs no uniqueness.

## Options weighed

- **Lists with a field `id`.** Rejected: the form heads each entry by its position, and a duplicate within a file passes YAML.
- **A mark `riskiest` on the parent.** Rejected by the author for a level with its reason.
- **One group of every date of a task.** Rejected: the dates of the life of a task, written when an event occurs, and the marks of the weekly review, written by a procedure, have different authors.
- **A group `delegation` with the hand-off and the review.** Rejected: a hand-off is any act that starts the delay of a party, such as a submission, of which a delegation is one case.
- **A hand-off and a wait on two tasks.** Rejected: the expected return of the hand-off restates the wait.
- **The marks of the day on the task, in one group.** Rejected: one main objective per day would remain a check, and the daily planning would rewrite the stores of the projects.
- **One field `budget` holding a duration or three durations.** Rejected by the author: the budget is set freely, and the PERT value is its default.

## Consequences

- The loader reads the keyed mappings and locates an invalid entry by its key, so that it excludes that entry alone, also for a key that is not a slug.
- The selection reads the dependencies on any record, the level of risk and the requests; the check reports a dependency on an unknown record, the dates of a request out of order, a delegated task completed before its review, and the marks of a day.
- The command `stages` writes the milestone of a stage under its key.
- The type `horai:day-log@1` joins the exported formats, and the plans move to the keyed forms.
- This decision replaces the field `id` of the entries of a store, of the decision on [stores of actions and the life of a task](stores-of-actions-and-task-life.md), the names `marked_for`, `main_objective`, `follow_up`, `awaits`, `hands_off`, `verifies` and `riskiest` of the decision on [explicit names](explicit-names.md), and the replacement of the budget by three durations of the [alignment with the time-management course](time-management-alignment.md).
