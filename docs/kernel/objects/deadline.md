---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Deadline
  - Imposed deadline
  - Buffer
  - Slack
  - Scheduled date
  - Intended date
  - Ready date
  - Latest start
---
# Deadline

> [!QUESTION] Goal: what is a date that the agent cannot move alone, how does it differ from the other dates of a milestone or a task, and which margin protects it?

A **deadline** is a date that the agent cannot move alone, because missing it imposes a cost on a party, closes an external opportunity, or exhausts a resource. It is the imposed counterpart of an [appetite](appetite.md): in both, time is fixed and scope varies, and they differ by who can move the time. ^deadline

## Strictness

| Strictness | After the date | Moved by |
| --- | --- | --- |
| `hard` | the result loses its value, or incurs a penalty | nobody, or a party by exception; the date of exhaustion of a resource is re-estimated |
| `soft` | the value of the result decays with the delay | negotiation with the party |

## Placement

A deadline is recorded on a [milestone](milestone.md#^milestone) or on a task, in the field `deadline: {due_by, strictness, party}` or `deadline: {due_by, strictness, resource}`, as the decision on [dates and urgency](../../adr/dates-and-urgency.md) states. The field `due_by` holds the date. A recorded deadline names either the party that relies on it, in `party`, or the resource whose exhaustion fixes it, in `resource`, such as the runway of a founder. Each record bears its deadline by one of the rules below: ^deadline-placement

- **Task.** A task carries a deadline when the party receives the result of that task itself, such as grades returned to students or a check run for a supervisor. A task under a deadline must state its budget.
- **Work package.** A [work package](work-package.md) states no deadline. The work package derives the earliest deadline of its tasks, which the [selection of the next task](../processes/task-selection.md#^selection-rule) reads.
- **Endeavor.** The deadline of an [endeavor](milestone.md#^endeavor) is the deadline of its last milestone. A deadline shared by several endeavors is placed on an [umbrella milestone](milestone.md#^umbrella-milestone).
- **Preparation.** A task that prepares an appointment reads the start of the appointment as a derived deadline.

[Rolling-wave planning](milestone.md#^rolling-wave) creates the work packages of the next milestone only, and each later milestone may state a prior estimate in `estimate`. Therefore, the **work** $w$ of a deadline is the sum of two terms:

- the remaining budgets of the work packages and of the loose tasks that must be completed before the deadline;
- the prior estimates of the milestones that have no work package yet, up to the milestone of the deadline.

The [feasibility test](../processes/imposed-deadlines.md#^feasibility-test) reads that sum.

## Other dates

A milestone or a task may state two further dates, each set by one author, as the decision on [dates and urgency](../../adr/dates-and-urgency.md) states: ^other-dates

- **Scheduled date.** A planning sets `scheduled_for`, formerly `scheduled`, when it places the work. The [urgency](../processes/task-selection.md#^urgency) of a task reads that date, and so does the report of a missed date.
- **Intended date.** The user sets `intended_by`, as a margin before a deadline or as a commitment to oneself. The planning reads that date when it places the work and sets `scheduled_for`. The [adjustments](#^adjustment-order) of the feasibility test never read it, since an adjustment may cut other work.

A task may also state `ready_from`, the earliest date at which the task can start, set by a fact of the world. For example, grading cannot start before the copies are handed in. Before that date, the task is not [ready](../processes/task-selection.md#^readiness), and the selection skips it. ^ready-date

The two kinds of date below are told apart from a deadline:

- **A date that the agent sets for itself is not a deadline.** Such a date is an intended date, or an appetite. ^no-self-deadline
- **A date that the agent proposes to a party becomes a deadline once the party relies on it.** It is therefore proposed only after the [feasibility test](../processes/imposed-deadlines.md#^feasibility-test), so that a promise does not escape the test that an imposed date passes. ^promised-date

## Demand, buffer and slack

Let $r_{50}$ and $r_q$ be the median and the quantile `calibration_quantile` of the logged ratio of time consumed to budget, in the [class of calibration](../processes/uncertainty-control.md#^calibration) of each work package. Let $C(D)$ be the capacity received by the work of the deadline until the date $D$, at the low quantile of the [availability](availability.md). That capacity is counted first in the [bucket](bucket.md#^sides) of the outer side that holds the target output of the deadline, then over the plan. The decision on [cumulative feasibility](../../adr/cumulative-feasibility.md) states this order. The capacity of a deadline whose work has no target output remains open. For a deadline $j$: ^slack

- the **planned demand** is $W_j = r_{50}\, w_j$: a recorded budget is the raw estimate of the agent, and this product corrects it once;
- the **buffer** is $B_j = (r_q - r_{50})\, w_j$, the margin pooled for the whole deadline, after the [critical chain](../../references/critical-path-and-constraints.md). A work package that states three durations contributes its pessimistic duration less its PERT value, in place of its share of that product; ^buffer
- with the deadlines sorted by date, $D_1 \le \dots \le D_n$, the **slack** at the $k$-th deadline is

$$s_k = C(D_k) - \sum_{j \le k} \left( W_j + B_j \right).$$

The slack is cumulative, in the bucket and over the plan: a deadline is charged with the demand of every earlier deadline that draws on the same capacity. The cumulative slack is the test of feasibility of earliest-deadline-first scheduling for one agent.

## Consumption of the buffer

For a deadline $j$, the **work done** $p_j$ is the fraction of $w_j$, as set at the last test, carried by completed work packages. The **overrun** $o_j$ is the time consumed on completed work packages in excess of $r_{50}$ times their budgets, plus the time consumed on open work packages in excess of $r_{50}$ times theirs. The buffer consumed is $\beta_j = \max(0, o_j) / B_j$. ^buffer-consumption

The buffer is **running ahead** when $\beta_j > p_j$: the margin is spent faster than the work advances. This raises the first key of the [selection rule](../processes/task-selection.md#^selection-rule).

## Retroplanning

The **retroplanning** of a deadline places its work packages backward from its date. The latest end of a work package is the date $D$ of the deadline, or the latest start of the earliest work package that must follow it; the work packages that follow one another are those of the graph of work packages, and otherwise those of lower rank. Its **latest start** is the latest date from which the capacity available to it covers its demand and its share of the buffer before its latest end. ^retroplanning

- **The latest starts are shown by default.** For each deadline, the view [Milestones](../../specification/views.md) shows the latest start of each work package under it. The view flags an open work package whose latest start has passed.
- **The full retroplanning is shown on demand.** The full retroplanning adds the latest end of each work package, and the latest start and end of each task that states a budget, within its work package and in its local order.
- **The selection reads the latest start of a task.** The latest start of a task is its deadline less the budget of the work before it. A task becomes [urgent](../processes/task-selection.md#^urgency) once its latest start is reached.
- The method follows the retroplanning of the [time-management course](../../references/time-management-course.md), with the buffer as its margin of safety.

## Order of the adjustments

When a slack is negative, the variables are adjusted in a fixed order: ^adjustment-order

1. the scope of the result, except for a work package or a task marked [non-negotiable](../foundations/commitments.md#^c-non-negotiable), whose scope is reduced only by an explicit decision of the agent;
2. the capacity, taken from the [buckets](bucket.md#^bound) bounded `exact` or `at_most`, as the exception of the second [commitment](../foundations/commitments.md#^c-capacity) admits, and never from the reserve that serves requests or from the overhead;
3. the date, by negotiation with the party; for a deadline set by the exhaustion of a resource, the resource itself, by reducing its consumption or replenishing it, levers that lie outside the allocation of attention and are recorded as such;
4. the floors of the buckets bounded `at_least`, suspended for a stated period, as a recorded exception.

The process that applies this order is the [test of imposed deadlines](../processes/imposed-deadlines.md).
