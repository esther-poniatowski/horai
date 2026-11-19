---
tags:
  - theory
index: "[Processes](docs/kernel/processes/_index.md)"
aliases:
  - Plannings across cycles
  - Planning across horizons
  - Rituals of planning
  - Admission of deliverables
  - Log of plannings
  - Operation of a planning
  - Unscheduled planning
  - Readjustment
  - Common policy
  - Candidate of a planning
  - Proposal
  - Lateral entry
---
# Plannings across cycles

> [!QUESTION] Goal: by which acts are the plans of the declared cycles produced and kept consistent?

A **planning** is an act that redoes the plan of one [cycle](../objects/cycle.md#^cycle). A planning takes the name of its cycle, such as the week planning. Each cycle declares the [placement](../objects/cycle.md#^placement) of its planning within its [iteration](../objects/cycle.md#^iteration). An [unscheduled planning](#^unscheduled-planning) falls outside that placement. ^planning

The plannings differ by the [declaration](../objects/cycle.md#^declaration) of their cycle, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. The plannings of the [default cycles](../objects/cycle.md#^default-cycles) are listed below from the longest cycle to the shortest. The declaration of each cycle states the duration of its planning, and the default durations are [policies](../foundations/parameters.md#^parameter-table).

| Cycle | Planning | Operations |
| --- | --- | --- |
| Season | [season planning](../../procedures/season-planning.md) | assess, admit, adjust |
| Round | [round planning](../../procedures/round-planning.md) | assess, allocate on the outer side, distribute the request windows, adjust |
| Week | [week planning](../../procedures/week-planning.md) | assess, take in, allocate on the inner side, distribute, acknowledge, adjust |
| Day | [day planning](../../procedures/day-planning.md) | take in, acknowledge, focus, adjust |

## Common policy

The **common policy** is the sequence of seven steps followed by every planning, as the decision on [plannings across cycles](../../adr/plannings-across-cycles.md) states: ^common-policy

1. read the records of the cycle above, and the logs written since the last planning of the same cycle;
2. review the ending iteration, on the records that the cycle declares: the **review** compares the work recorded in that iteration with the plan of the cycle, before any candidate is taken in;
3. take in the candidates: the proposals for the cycle, then the records drawn from the plan of the cycle above, by rank and dependencies;
4. list the proposals first;
5. commit or refuse each candidate;
6. write one entry in the log of plannings;
7. record each commitment against that entry.

A **candidate** is a record taken in by step 3: a [proposal](#^proposal) for the cycle, or a record drawn from the plan of the cycle above. No operation selects the candidates. The operations *admit* and *allocate* bound the commitment of step 5. When a planning commits or refuses a task of a member, the planning [acknowledges](../objects/member.md#^acknowledgement) that task. ^candidate

## Operations

An **operation** is one act of a planning, drawn from one catalog. Each cycle declares the operations of its planning. The catalog holds eight operations, and the [procedures of the operations](../../procedures/operations/_index.md) state the default steps of each: ^operations

- **[Assess](../../procedures/operations/assess.md):** compare the targets of the aims, and the hard and soft deadlines, with the recorded work.
- **[Admit](../../procedures/operations/admit.md):** admit deliverables under the cap and the [feasibility test](imposed-deadlines.md#^feasibility-test), by the rule of admission below.
- **[Allocate](../../procedures/operations/allocate.md):** fit the work to the amounts of the buckets, as the [allocation of capacity](capacity-allocation.md) states.
- **[Distribute](../../procedures/operations/distribute.md):** place the work in time, in blocks, request windows and appointments.
- **[Take in](../../procedures/operations/take-in.md):** decide the unexpected tasks, from the inbox, the lateral entries and the test of urgency below.
- **[Adjust](../../procedures/operations/adjust.md):** restore a plan whose commitments no longer fit, by the [order of adjustments](../objects/deadline.md#^adjustment-order).
- **[Acknowledge](../../procedures/operations/acknowledge.md):** read and acknowledge the events of [members](../objects/member.md).
- **[Focus](../../procedures/operations/focus.md):** choose a main task and other marks among the committed tasks. The marks order the work, and are not commitments.

Each operation declares a procedure of steps. Each step names its performer: the user, a member or a tool. Each step also names the records read and written by that step. `horai` ships a default procedure for each operation, and the settings assign the performers. The procedure of a planning composes the common policy with the procedures of the operations declared by its cycle. The [procedures](../../procedures/_index.md) of the four default plannings state these compositions for the default cycles.

## Unscheduled planning

An **unscheduled planning** is a planning triggered by an event, not by the calendar. Such an event is a failed feasibility test, an unexpected task that does not fit, or an overrun. An unscheduled planning performs the operation *adjust*. ^unscheduled-planning

- A cycle adjusts its plan only when it declares *adjust*. Every default cycle declares *adjust*.
- A cycle holds an unscheduled planning when it declares *adjust* and one of its commitments breaks.
- A failure that a cycle cannot absorb passes to the parent of that cycle.
- An unscheduled planning writes its own entry in the log of plannings.

The steps of the common policy followed by an unscheduled planning remain open, since no iteration ends at an unscheduled planning.

## Time of a planning

Each planning is a recurring task of the overhead, named `<key>-planning` after the key of its cycle: `day-planning`, `week-planning`, `round-planning` or `season-planning` by default. The order of the plannings held on one date, and the reserve of their time, are stated with the [placement](../objects/cycle.md#^placement) of a planning.

## Events of members

Every planning may read the events of members to plan the coming iterations, as the decision on [members and delegation](../../adr/members-and-delegation.md) states. Two default cycles declare *acknowledge*: the day and the week. Their plannings read different sets of events. The day planning reads the [digest](../objects/member.md#^digest) of the events recorded by members since the last day planning. The week planning reads the events still unacknowledged. Reading the events acknowledges no task.

## Records of a planning

- **Log of plannings.** The **log of plannings** is the log that holds one entry per planning held, keyed by its date and its cycle, since two plannings of different cycles may fall on one date. The entry lists the records that the planning commits and the proposals that it refuses. The log is kept in one file per month, `log/plannings/<month>.yml`, of type `horai:planning-log@1`. An entry takes the form `<date>: {<cycle>: {committed, refused}}`. The entry of a day planning also holds the marks of the day in `marked` and the main task in `main`. ^planning-log
- **Reference to the commitments.** **`committed_in`** is the field of a committed record that lists the entries of the log of plannings committing the record. Thus, the form of the record shows its commitment. A task committed by a declared fortnight and by the week states, for example, `committed_in: [2026-11-09/fortnight, 2026-11-16/week]`. ^committed-in
- **Proposal.** A **proposal** is the request of an author, the user or a member, that a planning consider a task. The author states the proposal in the field `proposed_for` of the task. Its value is a date or the key of a declared cycle. The default keys are `day`, `week`, `round` and `season`. A task may be proposed for every cycle. At the planning of the cycle that commits the work packages, the round planning by default, a proposed task prompts the creation or the choice of a work package. ^proposal
- **Only a planning commits.** Only a planning commits a task, and only a planning sets `scheduled`.
- **Refusal.** A refused proposal is recorded in the log entry of the planning, and its field `proposed_for` is cleared. The task stays in its store.
- **Rules of the kind of record committed.** Two rules follow the kind of record that a planning commits, not the period of its cycle. A recurring task is always in the state `week`, and no planning commits it. The admission of a deliverable holds until the deliverable is stopped or done, so the `status` of the deliverable records it.

## Admission

**Admission** is the decision that makes a deliverable active. The operation *admit* takes that decision, at the season planning by default. A deliverable is admitted when three conditions hold: ^admission

- a place is free under `active_deliverables_max`, where a deliverable derived from another, such as the talk of an article, shares the place of its source;
- the deliverable meets the `admission` criteria of its aim, when the aim states them, as the [role and aim](../objects/role-and-aim.md#^admission-criteria) state;
- the [feasibility test](imposed-deadlines.md#^feasibility-test) passes with its deadlines.

When the candidates outnumber the free places, the order of admission is fixed, as the decision on [aims and targets](../../adr/aims-and-targets.md) states. First come the candidates of a bucket of the outer side that holds no active work. Next come the candidates with the earliest deadline. Last comes the choice of the agent, recorded in the log entry of the planning.

A deliverable is stopped in two cases. First, its phase has not advanced over `stall_iterations` iterations of the cycle that commits the work packages, the round by default, and no reason is recorded. Second, its deadlines cannot be met by any adjustment. Admission is the act that keeps the plan small enough for the other rules to work.

## Rules of consistency

- **Downward by default.** A chosen record enters the plan of a cycle only from the plan of the cycle above. By default, a task enters the week only from the round, and the round only from the season plan. Work that arises during a block goes to the inbox, which the week planning empties. A run of a [member](../objects/member.md) records in the store only deferred work and work that another performer must do.
- **Lateral entries are listed.** A **lateral entry** is a task that enters a plan without passing through the plan of the cycle above. Eight kinds of lateral entry exist, and the operation *take in* decides them. By default, these tasks enter the week without passing through the round. Each of them is generated by a rule of the kernel: ^lateral-entries
  1. an [imposed commitment](../objects/commitment-state.md#^origin), through the feasibility test;
  2. a request converted by the [triage](reactive-work.md#^triage);
  3. a slice of blocking tooling, under the [constraint rule](tooling.md#^constraint-rule);
  4. a follow-up of a [wait](../objects/external-party.md#^waiting);
  5. a fallback, when the date `fallback` of a request has passed;
  6. a revision of work done on an assumption, when the response arrives;
  7. a task of the work package marked [non-negotiable](../foundations/commitments.md#^c-non-negotiable), or the task so marked;
  8. an urgent task, recorded after the weekly commitment by the user or by a member, and admitted at the day planning by the test of urgency below.

  No other work enters a plan sideways.
- **Test of urgency.** The eighth entry passes a test of importance, of date or dependency, and of room, as the decision on [members and delegation](../../adr/members-and-delegation.md) states. ^urgency-test
  - The day planning lists the candidates first: the tasks proposed for the day.
  - Admitting or refusing a candidate acknowledges it. The other tasks of members stay unacknowledged until a planning commits or refuses them, at the week planning at the latest.
  - Urgency is read on recorded facts. A member signals it by the importance of a task and by `proposed_for`, not by a label.
  - The log entry of the day planning lists the admitted tasks under `committed`, and the season planning counts them.
- **Synchronization as demonstration.** A meeting with a [party to whom the agent is accountable](../objects/external-party.md) closes a round or marks its middle. Its material is assembled from the outputs of the work packages, so that the meeting serves as the review of the round. The preparation of the appointment assembles it, as the [allocation of capacity](capacity-allocation.md) states.

## Open questions

The decision on [plannings across cycles](../../adr/plannings-across-cycles.md) leaves five questions of this process open:

- which planning lists a task proposed for a date;
- the effect of a task proposed for the season planning;
- whether a proposal that a member records is an event that needs acknowledgement;
- the order, at the week planning, of the proposals and of the unfinished tasks of the ending week;
- the group of fields of a task that holds `proposed_for`.

The decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) leaves seven further questions of this process open:

- the candidates of the longest cycle, which has no plan above it to draw from;
- whether the default declaration of the day examines any record in its review;
- the key of the log entry of an unscheduled planning that falls on the date of a scheduled planning of its cycle;
- a failure passed to a parent that does not declare *adjust*;
- the identifiers of the operations;
- the form of the procedure of an operation, and the field by which the settings assign a performer;
- the fields of the log entry of a cycle that declares the operations *focus* or *acknowledge*; the [explicit names](../../adr/explicit-names.md) state these fields only for the entry of a day planning.

The expiry of a commitment at each cycle, and the check of a log entry against the committed records, are listed among the open questions of the [commitment state](../objects/commitment-state.md).
