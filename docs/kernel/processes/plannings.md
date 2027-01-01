---
tags:
  - theory
index: "[Processes](docs/kernel/processes/_index.md)"
aliases:
  - Plannings across cycles
  - Planning across horizons
  - Rituals of planning
  - Commitment of endeavors
  - Order of commitment
  - Four decisions
  - Drop of an endeavor
  - Log of plannings
  - Operation of a planning
  - Unscheduled planning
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
| Season | [season planning](../../procedures/season-planning.md) | assess, adjust |
| Round | [round planning](../../procedures/round-planning.md) | assess, allocate on the outer side, distribute the request windows, adjust |
| Week | [week planning](../../procedures/week-planning.md) | assess, take in, allocate on the inner side, distribute, acknowledge, adjust |
| Day | [day planning](../../procedures/day-planning.md) | take in, acknowledge, focus, adjust |

## Common policy

The **common policy** is the sequence of seven steps followed by every planning, as the decision on [plannings across cycles](../../adr/plannings-across-cycles.md) states: ^common-policy

1. read the records of the cycle above, and the logs written since the last planning of the same cycle;
2. review the ending iteration, on the records that the cycle declares: the **review** compares the work recorded in that iteration with the plan of the cycle, before any candidate is taken in;
3. take in the candidates: the proposals for the cycle, then the records drawn from the plan of the cycle above, by rank and dependencies;
4. list the proposals first;
5. take one of the [four decisions](#^four-decisions) on each candidate: commit, defer, delegate or drop;
6. write one entry in the log of plannings;
7. record each decision on its record, as an event that names that entry.

A **candidate** is a record taken in by step 3: a [proposal](#^proposal) for the cycle, or a record drawn from the plan of the cycle above. No operation selects the candidates. The operation *allocate* bounds the commitment of step 5, and so do the rules of the [commitment of endeavors](#^endeavor-commitment) at the planning whose cycle commits endeavors. A task authored by another than the user is decided only once its [acknowledgement](../objects/member.md#^acknowledgement) states that the user has understood it. ^candidate

## Four decisions

A planning takes one of four decisions on each candidate that it examines, an endeavor, a work package or a task, whoever its author, as the decision on [decisions and events](../../adr/decisions-and-events.md) states: ^four-decisions

- **Commit.** The record enters the plan: an endeavor for as long as it lasts, and a work package or a task for the iteration of the planning. For a task that a member carries out itself, commit means that its work may proceed.
- **Defer.** The record waits for a later planning. A deferred proposal keeps its `proposed_for`, so that each planning of that cycle offers it again until it is committed, delegated or dropped. The planning may set a new `proposed_for` or a `ready_from`. A deferred or dropped task remains in its store.
- **Delegate.** The record passes to another performer, named in the field `to` of the event `delegated`.
- **Drop.** The record will not be carried out, and keeps its history.

Neither commit nor defer requires a date. A record enters a plan only by the decision *commit*, for endeavors as for work packages and tasks. A record ends permanently only by the decision *drop*, which replaces stop, cancel, refuse and decline.

## Operations

An **operation** is one act of a planning, drawn from one catalog. Each cycle declares the operations of its planning. The catalog holds seven operations, and the [procedures of the operations](../../procedures/operations/_index.md) state the default steps of each: ^operations

- **[Assess](../../procedures/operations/assess.md):** compare the thresholds of the aims, and the hard and soft deadlines, with the recorded work, by the [feasibility test](imposed-deadlines.md#^feasibility-test) for the deadlines.
- **[Allocate](../../procedures/operations/allocate.md):** fit the work to the amounts of the buckets, as the [allocation of capacity](capacity-allocation.md) states.
- **[Distribute](../../procedures/operations/distribute.md):** place the work in time, in blocks, request windows and appointments.
- **[Take in](../../procedures/operations/take-in.md):** decide the unexpected tasks, from the inbox, the [lateral entries](#^lateral-entries) and the test of urgency below.
- **[Adjust](../../procedures/operations/adjust.md):** restore a plan whose commitments no longer fit, by the [order of adjustments](../objects/deadline.md#^adjustment-order).
- **[Acknowledge](../../procedures/operations/acknowledge.md):** read the events of [members](../objects/member.md), and state whether the user has understood each task authored by a member.
- **[Focus](../../procedures/operations/focus.md):** choose a main task and other marks among the committed tasks. The marks order the work, and are not commitments.

Each operation declares a procedure of steps. Each step names its performer: the user, a member or a tool. Each step also names the records read and written by that step. `horai` ships a default procedure for each operation, and the settings assign the performers. The procedure of a planning composes the common policy with the procedures of the operations declared by its cycle. The [procedures](../../procedures/_index.md) of the four default plannings state these compositions for the default cycles.

## Unscheduled planning

An **unscheduled planning** is a planning triggered by an event, not by the calendar. Such an event is a failed feasibility test, an unexpected task that does not fit, or an overrun. An unscheduled planning triggered by such an event performs the operation *adjust*. A [gate](../objects/milestone.md#^gate) reached also triggers an unscheduled planning, of the cycle that commits endeavors, which records its decision, as the [gate](../objects/milestone.md#^gate) states. That planning performs *adjust* only when its decision changes the plan, as the gate states. ^unscheduled-planning

- A cycle adjusts its plan only when it declares *adjust*. Every default cycle declares *adjust*.
- A cycle holds an unscheduled planning when it declares *adjust* and one of its commitments breaks.
- A failure that a cycle cannot absorb passes to the parent of that cycle.
- An unscheduled planning writes its own entry in the log of plannings.

The steps of the common policy followed by an unscheduled planning remain open, since no iteration ends at an unscheduled planning.

## Time of a planning

Each planning is a recurring task of the overhead, named `<key>-planning` after the key of its cycle: `day-planning`, `week-planning`, `round-planning` or `season-planning` by default. The order of the plannings held on one date, and the reserve of their time, are stated with the [placement](../objects/cycle.md#^placement) of a planning.

## Events of members

Every planning may read the events of members to plan the coming iterations, as the decision on [members and delegation](../../adr/members-and-delegation.md) states. Two default cycles declare *acknowledge*: the day and the week. Their plannings read different sets of events. The day planning reads the [digest](../objects/member.md#^digest) of the events recorded by members since the last day planning. The week planning reads the events of the tasks that await a decision. Reading the events decides no task, and acknowledges none.

## Records of a planning

- **Log of plannings.** The **log of plannings** is the log that holds one entry per planning held, keyed by its date and its cycle, since two plannings of different cycles may fall on one date. The log is kept in one file per month, `log/plannings/<month>.yml`, of type `horai:planning-log@1`. An entry has the form `<date>: {<cycle>: {committed, deferred, delegated, dropped, selections}}`, as the decision on [decisions and events](../../adr/decisions-and-events.md) states. ^planning-log
  - `committed`, `deferred`, `delegated` and `dropped` list the records on which the planning took each of the [four decisions](#^four-decisions). These lists replace `not_committed` and `not_acknowledged`.
  - `continued`, in the entry of an unscheduled planning triggered by a [gate](../objects/milestone.md#^gate), lists the endeavors that the planning continues;
  - `selections` records the choices of the agent among tied candidates, by the [order of commitment](#^order-of-commitment).

  The entry of a day planning also holds the marks of the day in `marked` and the main task in `main`.
- **Reference to the decisions.** Each decision of a planning adds an event to the [events](../objects/work-hierarchy.md#^events) of its record, whose field `in` names the entry of the log of plannings. Thus, the record shows its commitments. A task committed by a declared fortnight and by the week holds, for example, the events `{event: committed, in: 2026-11-09/fortnight}` and `{event: committed, in: 2026-11-16/week}`. The field `committed_in` is retired. ^commitment-event
- **Proposal.** A **proposal** is the request of an author, the user or a member, that a planning consider a task. The author states the proposal in the field `proposed_for` of the task. Its value is a date or the key of a declared cycle. The default keys are `day`, `week`, `round` and `season`. A task may be proposed for every cycle. A date already past reads as the next day planning, and `check` reports a past date in `proposed_for`, as the decision on [dates and urgency](../../adr/dates-and-urgency.md) states. At the planning of the cycle that commits the work packages, the round planning by default, a proposed task prompts the creation or the choice of a work package. ^proposal
- **Only a planning commits.** Only a planning commits a task, and only a planning sets `scheduled_for`.
- **Rules of the kind of record committed.** Two rules follow the kind of record that a planning commits, not the period of its cycle. A recurring task is always in the state `week`, and no planning commits it. The commitment of an endeavor holds until the endeavor is paused, dropped or completed, as its events record.

## Commitment of endeavors

The **commitment** of an [endeavor](../objects/milestone.md#^endeavor), a one-shot deliverable or an endeavor record, makes it active. A standing output takes no place under a cap. The planning of the cycle that commits endeavors, the season planning by default, takes that decision at its step of commitment. The operation *admit* is retired, and its rules apply at that step. A candidate is committed when three conditions hold: ^endeavor-commitment

- a place is free under the [cap](../objects/bucket.md#^cap) of the bucket of the outer side that holds the candidate, when that bucket states a cap. The cap states the place of a derived deliverable;
- the candidate meets the `commitment_criteria` of the aim that its output names, when the output names an aim that states them, as the [role and aim](../objects/role-and-aim.md#^commitment-criteria) state;
- the [feasibility test](imposed-deadlines.md#^feasibility-test), which belongs to the operation *assess*, passes with its deadlines.

**Order of commitment.** When the candidates of a bucket outnumber its free places, the candidate with the earliest deadline comes first. Among the others, the agent chooses. The planning records that choice under `selections` in its log entry, one record per bucket, `{bucket, selected, over, reason}`: the endeavors selected, the candidates passed over, and the reason. The order that put first the candidates of a bucket without active work is retired, as the decision on [allocation by target output and effect](../../adr/allocation-by-target-output-and-effect.md) states. ^order-of-commitment

The candidates include the endeavors whose last [event](../objects/milestone.md#^computed-status) is `paused`, since the planning that commits endeavors offers them again. A committed endeavor holds its own [roadmap](../objects/milestone.md#^roadmap) from its commitment, from the template of its type when the type gives one.

**Drop.** The user drops an endeavor with the command `drop`, or a planning drops it by a decision, by the rule on the [owner of an event](../../adr/tracking-and-planning.md#^event-owner). The event `dropped` states its reason, as the decisions on [milestones and roadmaps](../../adr/milestones-and-roadmaps.md) and on [decisions and events](../../adr/decisions-and-events.md) state. When no [adjustment](../objects/deadline.md#^adjustment-order) can meet the deadlines of an endeavor, the planning of the cycle that commits endeavors, the season planning by default, decides whether to drop it. When the test of feasibility fails between two such plannings, the failure triggers an unscheduled planning of that cycle. ^drop

The commitment of endeavors keeps the plan small enough for the other rules to work.

## Roadmaps

The planning of the cycle that commits the work packages, the round planning by default, advances the roadmaps of the active endeavors. The decision on [milestones and roadmaps](../../adr/milestones-and-roadmaps.md) states its rules.

- **Rolling-wave planning.** The planning creates the work packages of the next [milestone](../objects/milestone.md#^milestone) of each roadmap only, by [rolling-wave planning](../objects/milestone.md#^rolling-wave), and each work package names that milestone in its field `milestone`.
- **Signal of a stalled roadmap.** The planning lists each endeavor whose roadmap stalls, by the [signal of a stalled roadmap](../objects/milestone.md#^stall-signal), and records one of the four outcomes of that signal. The signal calls for a decision, and does not drop the endeavor.

## Rules of consistency

- **Downward by default.** A chosen record enters the plan of a cycle only from the plan of the cycle above. By default, a task enters the week only from the round, and the round only from the season plan. Work that arises during a block is captured in the inbox, which the week planning empties. A run of a [member](../objects/member.md) records in the store only deferred work and work that another performer must do.
- **Lateral entries are listed.** By default, a record reaches the plan of a cycle only by being drawn from the plan of the cycle above, as the rule *Downward by default* states: a task reaches the week from the round, and the round from the season. A **lateral entry** is a task that reaches the plan of a cycle directly, without being drawn from the plan of the cycle above, because a rule of the kernel requires it before the next planning of that cycle, such as a request with a promised date or a fault that blocks work. Each lateral entry is listed below with the rule that generates it, is decided by the operation *take in*, and is recorded in the log entry of the planning that takes it in, so that the plan of the cycle above remains the only source of every other task. Nine kinds of lateral entry exist: ^lateral-entries
  1. an [imposed commitment](../objects/commitment-state.md#^origin), through the feasibility test;
  2. a request converted by the [triage](reactive-work.md#^triage);
  3. a slice of blocking tooling, under the [constraint rule](tooling.md#^constraint-rule);
  4. a follow-up of a [wait](../objects/external-party.md#^waiting);
  5. a fallback, when the date `fallback_by` of a request has passed;
  6. a revision of work done on an assumption, when the response arrives;
  7. a task of the work package marked [non-negotiable](../foundations/commitments.md#^c-non-negotiable), or the task so marked;
  8. an urgent task, recorded after the weekly commitment by the user or by a member, and committed at the day planning by the test of urgency below;
  9. an urgent repair, a fault that blocks work, served from the [reserve for repairs](../objects/bucket.md#^maintenance-band).

  No other work enters a plan sideways.
- **Test of urgency.** The eighth entry passes a test of importance, of date or dependency, and of room, as the decision on [members and delegation](../../adr/members-and-delegation.md) states. ^urgency-test
  - The day planning lists the candidates first: the tasks proposed for the day.
  - A candidate authored by a member is decided only once understood. The other tasks of members wait for a decision, at the week planning at the latest.
  - Urgency is read on recorded facts. A member signals it by the importance of a task and by `proposed_for`, not by a label.
  - The log entry of the day planning lists the committed tasks under `committed`, and the season planning counts them.
- **Synchronization as demonstration.** A meeting with a [party to whom the agent is accountable](../objects/external-party.md) closes a round or marks its middle. Its material is assembled from the outputs of the work packages, so that the meeting serves as the review of the round. The preparation of the appointment assembles it, as the [allocation of capacity](capacity-allocation.md) states.

## Open questions

The decision on [plannings across cycles](../../adr/plannings-across-cycles.md) leaves four questions of this process open:

- which planning lists a task proposed for a date not yet past;
- the effect of a task proposed for the season planning;
- whether a proposal that a member records is an event that calls for a decision;
- the order, at the week planning, of the proposals and of the unfinished tasks of the ending week.

The decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) leaves seven further questions of this process open:

- the candidates of the longest cycle, which has no plan above it to draw from;
- whether the default declaration of the day examines any record in its review;
- the key of the log entry of an unscheduled planning that falls on the date of a scheduled planning of its cycle;
- a failure passed to a parent that does not declare *adjust*;
- the identifiers of the operations;
- the form of the procedure of an operation, and the field by which the settings assign a performer;
- the fields that hold the marks of a cycle other than the day that declares the operation *focus*; the [explicit names](../../adr/explicit-names.md) state `marked` and `main` only for the entry of a day planning.

The expiry of a commitment at each cycle, and the check of a log entry against the committed records, are listed among the open questions of the [commitment state](../objects/commitment-state.md).
