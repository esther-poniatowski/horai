---
tags:
  - decision
status: accepted
created: 2026-11-18
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Fit of work to capacity
  - Fit per bucket
  - Reserve of a preparation
  - Class of calibration
---
# Fit of work to capacity

> [!QUESTION] Goal: how does a planning fit the work that it commits to the time of each bucket, so that the bounds of the buckets hold in the plan and not only in the logs?

The cycle planning checked that the budgets of a cycle fit its capacity. The decision on [buckets and capacity allocation](buckets-and-capacity-allocation.md) left open the fit per bucket, and the procedure checked the fit in total, an option that the decision on buckets had rejected. An assessment of the planning procedures against the records and the reference frameworks found four further defects:

- **Cool-down.** The capacity of a cycle counted its cool-down. The cool-down holds no work package of a deliverable.
- **Double correction.** The median ratio of calibration could be applied twice to one budget: once when the cycle planning recorded the budget, and once in the test of deadlines.
- **Preparation counted twice.** The decision on [appointments and stages](appointments-and-stages.md) removed the budget of a preparation from the plannable time, and the decision on buckets budgeted the same preparation like any work package.
- **Unread parameter.** The parameter `milestones_open` was read by no rule.

The class of calibration also remained open, since its former definition named the type of deliverable only.

## Decision

- **Fit per bucket.** The fit runs at the planning of the cycle that allocates on the outer side, the round by default. That planning fits the budgets of the selected work packages of each bucket of the outer side against the amount of that bucket. When the budgets exceed the amount, the planning cuts the work packages of lowest rank within the bucket, never a non-negotiable one, and splits a work package larger than the amount.
- **Spare time.** When the budgets fall short of the amount of a bucket, the planning reports the shortfall, and may select further work packages of that bucket. The spare time is not moved to another bucket.
- **Inner side.** The planning of the cycle that allocates on the inner side, the week by default, commits tasks to meet the floors of the inner side, and reports a shortfall. The planning of the cycle that allocates on the outer side checks the budgets of the work packages against the floors of the inner side. That check is the check of the floors at the round, stated in the decision on [allocation by target output and effect](allocation-by-target-output-and-effect.md).
- **Cool-down.** The amounts of the buckets of the outer side are computed on an iteration of the cycle that allocates on the outer side, less its cool-down when the cycle holds one. The capacity of the cool-down serves the work on debt.
  - The cool-down is the span at the end of the iteration served by the reserves placed there, as the decision on [cycles, horizons and operations](cycles-horizons-and-operations.md) states.
  - The cool-down also absorbs overrun: every work package under a budget may draw on it when it overruns, and a work package that states a question never does.
- **Budgets.** A recorded budget is the estimate of the agent. A rule applies the current median ratio of the class of calibration once, when it reads a budget. A work package carried over without a checkpoint decision keeps counting from the budget set by the planning that first committed it, named by the earliest of its events `committed`.
- **Class of calibration.** The class of calibration of a work package is the type of its output and its predictability.
- **Preparation of an appointment.**
  - A preparation is charged to its parent: a work package that names the deliverable expected for the appointment, such as the slides of a talk, or no parent, such as the reading before a meeting.
  - The budget of a preparation is reserved in the weeks in which its tasks are committed, before the shares are divided.
  - The hours spent on a preparation count against that reserve, and not against the shares.
- **Count of open work packages.** The parameter `milestones_open` is retired.

## Constraints that decide the design

- **A class receives its time within the class.** The methods that allocate capacity by class fit and rank the work within each class: Cooper divides the resources among buckets before any project is ranked, and Kanban limits the work in progress per class of service, as the note on [capacity allocation by class](../references/capacity-allocation-by-class.md) states.
- **The amount of a bucket never depends on the urgency of its tasks,** under the second [commitment](../kernel/foundations/commitments.md#^c-capacity).
- **Time that one event calls for is a duration,** as the decision on buckets states. Outside the reference notes, SAFe first reduces the capacity of an iteration for known events and then divides the rest ([SAFe, iteration planning](https://scaledagileframework.com/iteration-planning)).
- **The activity, which fixes the effect, is recorded on each committed task,** not on its work package, so the inner side can be fitted only on tasks.
- **One estimate is corrected once.** A budget corrected when it is recorded and again when it is read is corrected twice.

## Options weighed

- **A fit in total, with a report per bucket.** Rejected: it ranks work packages across buckets, whereas the [ninth commitment](../kernel/foundations/commitments.md#^c-valuation) lets worth order them within a bucket, and between buckets only through a recorded trade-off at the season planning. A fit in total may also cut work under a floor while another bucket exceeds its share.
- **A recorded transfer of spare time to another bucket.** Rejected by the author: the amount of a bucket would depend on the work at hand.
- **The inner side fitted only at the week.** Rejected by the author in favour of a check of the floors at the round.
- **A preparation paid from the shares.** Rejected: a week with two talks overruns the share of the talks, and a week without a talk leaves a debt that no policy caused.
- **A preparation removed from the plannable time without a charge.** Rejected: its hours had no parent, and a preparation spread over two weeks was reserved only in the week of the appointment.
- **A budget recorded already corrected.** Rejected: each change of the ratio would rewrite the budgets.
- **The type of deliverable as the class of calibration.** Rejected by the author in favour of the type of output, so that the work packages of assets are calibrated too.
- **`milestones_open` renamed and checked.** Rejected: the decision on [uniform selection and recurrence](uniform-selection-and-recurrence.md) rejects a count of items beside the fit.

## Consequences

- This decision amends in place the decision on [buckets and capacity allocation](buckets-and-capacity-allocation.md): it settles the preparation of an appointment, the fit of a round per bucket and the class of calibration of that decision.
- This decision also replaces points of other decisions, and each of them names it in a callout:
  - the removal of the budget of a preparation from the plannable time, of the decision on [appointments and stages](appointments-and-stages.md);
  - the class of calibration of the decisions on [request windows and stages](request-windows-and-stages.md) and on the [typical week and the types of deliverable](typical-week-and-deliverable-types.md).
- The decision on [cycles, horizons and operations](cycles-horizons-and-operations.md) amends this decision in place: the cycle that allocates in place of the cycle, the cool-down that serves the debt and absorbs overrun, and the budget of a work package carried over.
- The procedures of the round planning and of the week planning, the notes on capacity allocation and on uncertainty control, and the parameters adopt these rules when they are restated.
- The decision on [cumulative feasibility](cumulative-feasibility.md) tests the deadlines per bucket, then over the plan.
- The decision on [decisions and events](decisions-and-events.md) amends this decision in place: the events `committed` replace `committed_in`.
- The author retired the default duration of a preparation on 2026-11-21, which the agent settings had stated in `preparation_default` since 2026-11-20. An appointment that expects a deliverable is prepared by the work of that deliverable, budgeted by its own estimate. Any other appointment states `preparation` when it needs one, and has none otherwise. One duration for every appointment was rejected by the author, since the preparation depends on what is prepared.
- Four questions remain open:
  - the fit of the work packages without a target output and of the overhead against their reserves;
  - whether a deadline may borrow the reserve of a preparation;
  - whether the hours served from the other reserves count against the shares;
  - whether the reserve of a preparation counts in the check of `discretion_min`.
