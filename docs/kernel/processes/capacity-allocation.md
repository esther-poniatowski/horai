---
tags:
  - theory
index: "[Processes](docs/kernel/processes/_index.md)"
aliases:
  - Allocation of capacity
  - Capacity allocation
  - Distribution policy
---
# Allocation of capacity

> [!QUESTION] Goal: how much of the plannable time does each bucket receive, and where is that time placed, so that work of deferred payoff receives its amount and unplanned work does not take the rest?

Capacity is allocated to [buckets](../objects/bucket.md) before any task is selected, by the second [commitment](../foundations/commitments.md#^c-capacity). The divided quantity is the [plannable capacity](../objects/availability.md#^plannable-capacity): the available time less the appointments and less the reserves. Two policies govern a bucket. The **allocation** policy states the amount of time that the bucket receives. The **distribution** policy states the place and the grain of that time in the calendar. The rules of this note are stated in the decision on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md).

## Two sides

A bucket is a named amount of time, attached to one of four objects:

- on the **outer side**, a set of types of final output, such as articles or tools. A task of a work package that names a deliverable or an asset inherits the type of that final output. A task without a final output falls in the category **without final output**;
- on the **inner side**, a set of tasks filtered by their task class, their activity and the type of output that they produce, such as maintenance, or the tasks that produce figures;
- the overhead;
- no category, for the reserve that serves requests.

The two sides receive time by one mechanism. The buckets of the outer side receive shares, and their shares cover every category of that side that holds a final output. The buckets of the inner side receive only floors and ceilings, such as maintenance between 10 % and 20 % of the plannable time, and need not cover every task. The buckets of one side are disjoint, so that no hour counts twice on a side; `check` rejects two filters of the inner side that admit a common task. The hours of the category without final output are served only by a reserve, calibrated from the logged load as the reserve that serves requests is.

## Form of a bucket

A bucket states four properties, whose values are [policies](../foundations/parameters.md#^parameter-kinds) of the agent settings. ^bucket-form

| Property | Values | Meaning |
| --- | --- | --- |
| `mode` | `share` · `reserve` | a share is a fraction of the plannable time; a reserve is a duration |
| `bound` | `at_least` · `exact` · `at_most` | the amount is a floor, a fixed amount or a ceiling |
| `amount` | a fraction, or a duration | the fraction of a share, or the duration of a reserve |
| `per` | the key of a declared [cycle](../objects/cycle.md); `week` when absent | the cycle whose iteration bounds the amount |

The order of computation fixes the base of each share. The appointments and the reserves are removed from the available time first, and the shares divide the remainder. `check` rejects an incoherent combination, such as a share stated as a duration.

- **A share fits only time that the agent divides.** Time whose amount a party sets, such as the requests of others, or that one event calls for, is a duration.
- **Any duration is a reserve,** whatever the category or the overhead that it serves. Two reserves differ from the others. The reserve of the overhead per week serves the day plannings, the week planning and the close of each day, at most `PT1H25M` by default. The time of the planning of a cycle longer than the week is reserved in the week that holds that planning, and belongs to the overhead, as the [placement](../objects/cycle.md#^placement) of a planning states. The reserve that serves requests holds time for work whose category is unknown when the time is set aside. Its amount is a prior, which the logged load replaces, as the [reserve](reactive-work.md#^reserve) of reactive work states.
- **A reserve may be placed in a cool-down,** as the [cool-down](../objects/cycle.md#^cool-down) states.
- **The bound has one meaning in every rule that reads it.** A floor, `at_least`, holds against unrecorded departures, such as an overrun, and against every recorded adjustment until the last. A fixed amount, `exact`, holds against unrecorded departures and yields to a recorded adjustment. A ceiling, `at_most`, bounds the hours of its bucket and yields to a recorded adjustment.
- **A bucket states no further property.** The request windows, the protection of an amount and the borrowing under a deadline follow from the attachment and the bound of the bucket. The field `triggered_by` is retired.
- **The preparation of an appointment has its own reserve.** An appointment may state the type of deliverable expected for it, `deliverable_type`, and the duration of its preparation, `preparation`, independent of the length of the appointment. The rules of the preparation are stated in the decision on the [fit of work to capacity](../../adr/fit-of-work-to-capacity.md). ^preparation
  - A preparation is charged to its parent. The parent is a work package that names the expected deliverable, such as the slides of a talk, or none, such as for the reading before a meeting.
  - The budget of a preparation is reserved in the weeks in which its tasks are committed, before the shares are divided.
  - The hours spent on a preparation count against that reserve, and not against the shares.
  - The [week planning](../../procedures/week-planning.md) fills the duration of preparation by default from the allocation, the agent may adjust it, and `check` reports a duration that departs from the default.

The check of the settings on buckets remains open, as the open questions below list. The former check of the profile read the [availability](../objects/availability.md) at its low quantile. That check required that the appointments and the reserves leave a plannable capacity, and that the floors and the `exact` shares sum to at most the whole of it. Settings that failed it were revised at the strategic planning, without reducing the floors.

## Allocation policy

The allocation policy is checked on the hours logged for a bucket over each iteration of the cycle named by its field `per`, wherever those hours were spent. The hours of a bucket are compared with its amount according to its bound.

## Fit of the work packages

The fit runs at the planning of the cycle that allocates on the outer side, the round planning by default. That planning fits the work that it selects to the amount of each bucket, so that the bounds hold in the plan and not only in the logs. The rules of the fit are stated in the decision on the [fit of work to capacity](../../adr/fit-of-work-to-capacity.md). ^round-fit

- **Fit per bucket.** The budgets of the selected work packages of each bucket of the outer side are fitted against the amount of that bucket. When the budgets exceed the amount, the planning cuts the work packages of lowest rank within the bucket, never a non-negotiable one, and splits a work package larger than the amount.
- **Spare time.** When the budgets fall short of the amount of a bucket, the planning reports the shortfall, and may select further work packages of that bucket. The spare time is not moved to another bucket.
- **Inner side.** The planning of the cycle that allocates on the inner side, the week planning by default, commits tasks to meet the floors of the inner side, and reports a shortfall. The planning of the cycle that allocates on the outer side checks only that the budgets of the work packages that name an asset reach the sum of the floors on maintenance and on capability building.
- **Cool-down.** The amounts of the buckets on types of deliverable are computed on an iteration of the cycle that allocates on the outer side, less its [cool-down](../objects/cycle.md#^cool-down) when the cycle holds one. The capacity of the cool-down serves the work on debt.
- **Overrun.** The cool-down also absorbs the overrun of the work packages under a budget, as the [cool-down](../objects/cycle.md#^cool-down) states.
- **Budgets.** A recorded budget is the raw estimate of the agent. The fit reads each budget corrected once by the current median ratio of its [class of calibration](uncertainty-control.md#^calibration). A work package carried over without a checkpoint decision keeps counting from the budget set by the planning that first committed it, the earliest entry of its `committed_in`.

## Distribution policy

The distribution policy is independent of the allocation policy. A bucket of maintenance bounded at 20 % may be served in one long block or in many short ones, and its hours count in the same way. The time is placed in [blocks](../objects/cycle.md#^block), the spans of the calendar, and in [request windows](../objects/cycle.md#^window).

- **Blocks by default.** Each block is labelled with one bucket of the outer side or with the overhead, or is general. A block lasts a half-day or a day. A block that carries a floor of the outer side is fixed.
- **Fixed hour.** A block of the typical week may state `fixed`. Such a block keeps its hour when a week departs from the typical week, and a dated appointment that overlaps it is reported.
- **Request windows.** The reserve that serves requests is placed in request windows between blocks, as the seventh [commitment](../foundations/commitments.md#^c-reserve) states.
- **Energy.** The settings state the hours of high energy, `energy: {high}`, for every day or per weekday. The placement of these hours among the settings remains open, as the decision on [settings, profiles and records](../../adr/settings-and-profiles.md) states. The complexity of a block is computed from the complexity of its committed tasks, weighted by their budgets. The distribution policy places the blocks of high complexity in the hours of high energy.
- **Floors of the inner side.** A floor of the inner side is protected by the second step of the selection below. The floor is also protected by the commitments of the planning of the cycle that allocates on the inner side, the week planning by default. A block fixed for that floor is an option.
- **Pooled blocks of the inner side.** A block may serve one bucket of the inner side across the types of final output, such as one block of maintenance. Such blocks are an option, and their committed tasks count against the dedicated blocks of their types of final output.

The **cover** of a bucket is the hours logged for it in the current iteration of the cycle named by its field `per`, plus the hours of its own dedicated blocks still ahead in that iteration, divided by its amount. In a block that serves several buckets, the bucket from which the next task comes is chosen in five steps: ^block-selection

1. the buckets that have reached their ceiling are skipped;
2. the tasks of a floor of the inner side whose cover is below 1 are offered first;
3. otherwise, the bucket of the outer side with the lowest cover is served;
4. the rank orders the tasks within that bucket, completed by their complexity and by the work package served last in the block, as the [selection of the next task](task-selection.md#^selection-rule) states;
5. a started task runs to the end of its session.

*Example.* A week gives 14 hours to articles and 4 hours to tools. Articles have logged 4 hours and hold two dedicated blocks of 4 hours ahead; tools have logged 3 hours and hold none. The cover of articles is (4 + 8) / 14 = 0.86, and the cover of tools is 3 / 4 = 0.75. A general block therefore serves tools first, and the week ends at 14 and 4 hours. When no dedicated block remains ahead, the cover reduces to the fraction of the amount already logged.

A dedicated block falls back once its bucket has logged its amount for the iteration. The rest of the block then serves the bucket with the lowest cover among the buckets whose logged hours are still below their amounts.

Three further rules bound the result of the distribution policy:

- **Tolerance.** The parameter `allocation_tolerance` is the fraction of the plannable time by which the hours of a bucket bounded `exact` may depart from its amount. A week cannot hold whole sessions within that tolerance. Let n be the number of buckets compared, M the longest session, A the amount of a bucket and ΣA the sum of the amounts. In the pooled blocks of an iteration, when every bucket keeps admitted tasks and none enters the pooled blocks above its amount, two bounds hold:
  - a bucket ends at most M above its amount, unless its dedicated blocks alone exceed the amount;
  - a bucket ends at most (n − 1) · M · A / ΣA below its amount. A bucket of 70 % among three may thus end 1.4 sessions short.
- **Carry-over.** The surplus or the shortfall of a week is carried over to the next week. A bucket bounded `exact` is checked over an iteration of the cycle that allocates on the outer side, the round by default.
- **Room on a dated week.** On each dated week, the planned blocks leave room, jointly for the buckets of each side, for the amounts of the buckets bounded `at_least` or `exact`. A shortfall is reported, unless a recorded adjustment suspends a bucket. A general block of 3 hours does not give room to two buckets that each lack 2 hours.

## Rules

- **Floors are protected.** A floor is never traded for time on another bucket. Its suspension is the last [adjustment](../objects/deadline.md#^adjustment-order) under a deadline, and is recorded. While a work package is marked [non-negotiable](../foundations/commitments.md#^c-non-negotiable), the floors serve that work package. ^bound-protection
- **A deadline borrows by the bound.** An imposed deadline may take time, as a recorded adjustment, from a bucket bounded `exact` or `at_most` at the second adjustment, and from a bucket bounded `at_least` only at the last. A deadline never takes the time of the reserve that serves requests or of the overhead.
- **Blocking tooling is charged to its consumer.** A means that blocks a committed work package is built under the budget of the consuming work package, as the [constraint rule](tooling.md#^constraint-rule) requires. Its hours therefore count in the buckets of that work package.
- **Estimates are revised from the logs, policies by decision.** A deviation of the hours from an allocation is a deviation for the planning of the cycle that admits the deliverables, the season planning by default, as the [parameters](../foundations/parameters.md#^policy-not-from-logs) state.
- **Worth never reduces a floor or the reserve that serves requests,** by the ninth [commitment](../foundations/commitments.md#^c-valuation).

*Example*: the [research profile](../../profiles/research.md#^shares) states the buckets of one researcher.

## Open questions

The decision on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md) leaves these questions open:

- the categories that receive a lower bound, and the check of the settings that replaces the minimums on knowledge and competence;
- the bucket of an appointment;
- the rule by which a block may extend into the next block when the work is in flow; ^overrun
- the amendments of the distribution policy proposed by the assessment of the buckets of the inner side:
  - the precedence of the floors of the inner side in the second step of the selection;
  - the cover limited to the committed hours of a bucket;
  - the count of the hours served from a reserve;
  - the length of a block;
  - one order of the keys within a bucket;
  - the cap of the carry-over;
  - a check of room across the two sides.

The decision on the [fit of work to capacity](../../adr/fit-of-work-to-capacity.md) leaves five questions open:

- the fit of the work packages without a final output and of the overhead against their reserves;
- the default duration of a preparation, filled from the allocation;
- whether a deadline may borrow the reserve of a preparation;
- whether the hours served from the other reserves count against the shares;
- whether the reserve of a preparation counts in the check of `discretion_min`.

Three further questions come from other records:

- the time of a bucket that holds committed work, which replaces the time of a stream that held it, as the decision on [uniform selection and recurrence](../../adr/uniform-selection-and-recurrence.md) states;
- buckets of the inner side that read the activity of the hours rather than of the task, as the decision on [members and delegation](../../adr/members-and-delegation.md) states;
- the place of the energy among the settings, as the decision on [settings, profiles and records](../../adr/settings-and-profiles.md) states.
