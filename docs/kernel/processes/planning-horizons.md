---
tags:
  - theory
index: "[Processes](docs/kernel/processes/_index.md)"
aliases:
  - Planning across horizons
  - Rituals of planning
  - Admission of deliverables
  - Log of plannings
---
# Planning across horizons

> [!QUESTION] Goal: by which acts are the plans of the nested planning horizons produced and kept consistent?

Each [planning horizon](../objects/horizon.md) has one planning, named after its horizon. Each planning draws on the plan of the planning horizon above it. The durations of the plannings are [policies](../foundations/parameters.md#^parameter-table).

| Planning horizon | Planning | Duration | Output |
| --- | --- | --- | --- |
| Strategic | [strategic planning](../../procedures/strategic-planning.md) | `ritual_durations.strategic_planning` | the reading of the targets of the aims, the admission of deliverables with their phases and deadlines, decisions on policies, the review of the ideas file |
| Cycle | [cycle planning](../../procedures/cycle-planning.md) | `ritual_durations.cycle_planning` | work packages with budgets and ranks, fitted to each bucket, explorations with appetites, the feasibility of the deadlines |
| Week | [week planning](../../procedures/week-planning.md) | `ritual_durations.week_planning` | committed tasks, blocks and request windows, the reserves of preparation, due follow-ups, the acknowledgement of the events of members |
| Day | [day planning](../../procedures/day-planning.md) | `ritual_durations.day_planning` | one main task and the other marks, the urgent tasks admitted, the watermark `acknowledged` |

## Common policy

Every planning follows six steps, as the decision on [plannings across horizons](../../adr/plannings-across-horizons.md) states: ^common-policy

1. read the records of the planning horizon above, and the logs written since the last planning of the same horizon;
2. take in the proposals for its horizon;
3. list the proposals first;
4. commit or refuse each proposal;
5. write one entry in the log of plannings;
6. record each commitment against that entry.

The plannings differ by six parameters: the period, the object committed, the limit, the test of entry, the expiry of a commitment, and whether the planning reads the events of members.

- **Log of plannings.** Each planning held writes one entry in the log of plannings, keyed by its date and its horizon, since two plannings of different horizons may fall on one date. The entry lists the records that the planning commits and the proposals that it refuses. Each committed record names its entry in `committed_by`, such as `committed_by: 2026-11-18/week`, so that the form of the record shows its commitment. The log is kept in one file per month, `log/plannings/<month>.yml`, of type `horai:planning-log@1`. An entry takes the form `<date>: {<horizon>: {committed, refused}}`. The entry of a day planning also holds the marks of the day in `marked`, the main task in `main`, and the watermark `acknowledged`. ^planning-log
- **Proposal.** Any author, the user or a member, may state `proposed_for` on a task: a date, or a planning horizon, `day`, `week`, `cycle` or `strategic`. A task may be proposed for every horizon. At the cycle planning, a proposed task prompts the creation or the choice of a work package. ^proposal
- **Only a planning commits.** Only a planning commits a task, and only a planning sets `scheduled`. A decision on a proposal recorded by a member acknowledges that proposal.
- **Refusal.** A refused proposal is recorded in the log entry of the planning, and its field `proposed_for` is cleared. The task stays in its store.
- **Rules of one horizon.** The marks of the day stay marks, not commitments. A recurring task is always in the state `week`, and no planning commits it. The admission of a deliverable at the strategic planning holds until the deliverable is stopped or done, so the `status` of the deliverable records it.

## Admission

The strategic planning decides which deliverables are active. A deliverable is admitted when three conditions hold: ^admission

- a place is free under `active_deliverables_max`, where a deliverable derived from another, such as the talk of an article, shares the place of its source;
- the deliverable meets the `admission` criteria of its aim, when the aim states them, as the [role and aim](../objects/role-and-aim.md#^admission-criteria) state;
- the [feasibility test](imposed-deadlines.md#^feasibility-test) passes with its deadlines.

When the candidates outnumber the free places, the order of admission is fixed, as the decision on [aims and targets](../../adr/aims-and-targets.md) states. First come the candidates of a bucket of the outer side that holds no active work. Next come the candidates with the earliest deadline. Last comes the choice of the agent, recorded in the log entry of the planning.

A deliverable is stopped when its phase has not advanced over `stall_cycles` cycles without a recorded reason, or when its deadlines cannot be met by any adjustment. Admission is the act that keeps the plan small enough for the other rules to work.

## Rules of consistency

- **Downward by default.** A chosen task enters the week only from the cycle, and the cycle only from the strategic plan. Work that arises during a block goes to the inbox, which the week planning empties. A run of a [member](../objects/member.md) records in the store only deferred work and work that another performer must do.
- **Lateral entries are listed.** Eight kinds of task enter a week without passing through the cycle, each generated by a rule of the kernel: ^lateral-entries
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
  - Admitting or refusing a candidate acknowledges it. The other tasks of members wait in the digest, to be acknowledged at the latest at the week planning.
  - Urgency is read on recorded facts. A member signals it by the importance of a task and by `proposed_for`, not by a label.
  - The log entry of the day planning lists the admitted tasks under `committed`, and the strategic planning counts them.
- **Synchronization as demonstration.** A meeting with a [party to whom the agent is accountable](../objects/external-party.md) closes a cycle or marks its middle. Its material is assembled from the outputs of the work packages, so that the meeting serves as the review of the cycle. The preparation of the appointment assembles it, as the [allocation of capacity](capacity-allocation.md) states.
- **Cool-down.** The end of a cycle holds no work package of a deliverable. The cool-down receives the debt of the means, the maintenance and the planning of the next cycle.
- **Bounded overhead.** The plannings are tasks of the overhead, bounded by its reserve per week, at most `PT1H45M` by default, as the note on [core and options](../foundations/core-and-options.md#^overhead) states.

## Open questions

The decision on [plannings across horizons](../../adr/plannings-across-horizons.md) leaves six questions of this process open:

- which planning lists a task proposed for a date;
- the effect of a task proposed for the strategic planning;
- whether a proposal that a member records is an event that needs acknowledgement;
- whether the cycle planning and the strategic planning read the events of members;
- the order, at the week planning, of the proposals and of the unfinished tasks of the ending week;
- the group of fields of a task that holds `proposed_for`.

The expiry of a commitment at each horizon, and the check of a log entry against the committed records, are listed among the open questions of the [commitment state](../objects/commitment-state.md).
