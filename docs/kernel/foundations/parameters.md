---
tags:
  - theory
index: "[Foundations](docs/kernel/foundations/_index.md)"
aliases:
  - Parameters
  - Policies and estimates
---
# Parameters

> [!QUESTION] Goal: which numerical constants does the kernel use, what is the default of each, and by which act is each revised?

## Kinds of parameter

Every parameter is of one of three kinds, which are revised by different acts. ^parameter-kinds

| Kind | Meaning | Revised by |
| --- | --- | --- |
| Policy | a rule of conduct that the agent sets for itself | a decision at the planning of the cycle that commits the endeavors, the season planning by default, recorded with its reason |
| Estimate | a quantity of the world, measured from the logs | the [feedback process](../processes/feedback.md), at each iteration of the cycle that commits the work packages, the round by default |
| Authored | a judgment on one unit of work | the agent, with its basis, when the unit is planned |

**A log never revises a policy.** When a floor is under-spent over an iteration of the cycle named by the field `per` of its bucket, the shortfall is a deviation. The planning of the cycle that commits the endeavors, the season planning by default, answers the deviation by protecting the floor or by deciding to lower it, and never by an automatic adjustment. Otherwise the logs would ratify the drift that the policy exists to prevent. ^policy-not-from-logs

## Policies

All values are defaults without a source, unless a reference is named. The agent settings override any of them in their field `parameters`, as the decision on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md) states. A profile proposes such overrides. The unit and the admissible values of each parameter are stated in the column *Values*. A default written as two bounds is an interval: a plan should keep the bounded quantity between them, and a departure is a deviation. ^parameter-table

| Parameter | Default | Values | Used in |
| --- | --- | --- | --- |
| `discretion_min` | 1/3 | a fraction of the weekly capacity, between 0 and 1 | [conditions](problem-class.md#^discretion) |
| `mode`, `bound`, `amount` and `per` of each bucket | none: the agent settings state them | `share` or `reserve`; `at_least`, `exact` or `at_most`; a fraction for a share and a duration for a reserve; the key of a declared [cycle](../objects/cycle.md#^cycle), such as `day`, `week` or `round`, `week` when absent | [bucket](../objects/bucket.md) |
| reserve of the overhead | `PT1H25M` per week, bounded `at_most` | a duration per week | [overhead](core-and-options.md#^overhead) |
| `active_max` of a bucket of the outer side | none: the field is optional, and the agent settings state it | the number of the [endeavors](../objects/milestone.md#^endeavor) of the bucket, one-shot deliverables or endeavor records, that may be active at once; the standing outputs take no place; a derived deliverable shares the place of its source while its source is active; besides the planning of the cycle that commits the endeavors, the planning of the cycle that allocates on the outer side, the round by default, may change it | [commitment of endeavors](../processes/plannings.md#^endeavor-commitment), [cap](../objects/bucket.md#^cap) |
| `stall_iterations` | 2 | an integer of at least 1, in iterations of the cycle that commits the work packages, the round by default; an endeavor whose roadmap reaches no milestone over that many iterations, and that waits on no party, is listed for a decision and is not dropped by rule | [signal of a stalled roadmap](../objects/milestone.md#^stall-signal) |
| period of the round | 4 to 6 weeks | an interval of weeks, stated in the declaration of the round, whose last week is the cool-down by default | [round](../objects/cycle.md#^round) |
| `block_length` | 0.5 | a fraction of a working day; when the minimum block of the [availability](../objects/availability.md) is shorter, slots replace the blocks | [block](../objects/cycle.md#^block) |
| `daily_marks` | 3 | an integer of at least 1 | [commitment states](../objects/commitment-state.md) |
| `orphan_iterations` | 2 | an integer of at least 1, in iterations of the cycle that commits the work packages, the round by default | [orphan rule](../objects/work-hierarchy.md#^orphan-rule) |
| `recurrence_threshold` | 3 | an integer of at least 1 | [recurrence of requests](../processes/reactive-work.md) |
| `drop_overruns` | 2 | an integer of at least 1 | [drop by default](../processes/uncertainty-control.md#^drop-default) |
| `variance_threshold` | 0.7 | a positive dispersion $\hat\sigma$ of the logarithm of the ratios | [classes of predictability](../objects/appetite.md#^predictability-classes) |
| `calibration_quantile` | 0.8 | a probability above 0.5 | [calibration](../processes/uncertainty-control.md#^calibration), [buffer](../objects/deadline.md#^buffer) |
| `window_quantile` | 0.9 | a probability above 0.5 | [request windows](../processes/reactive-work.md#^reserve) |
| `prior_margin` | `routine` 2, `exploratory` 3 | a ratio of at least 1 per class of predictability, used as the quantile ratio before calibration | [calibration](../processes/uncertainty-control.md#^calibration) |
| `calibration_min_samples` | 8 | an integer of at least 1, in entries per class | [calibration](../processes/uncertainty-control.md#^calibration) |
| `latency_min_samples` | 5 | an integer of at least 1, in responses per party | [latency](../objects/external-party.md#^latency) |
| duration of each planning | season planning 120 min, round planning 60 min, week planning 45 min, day planning 5 min | a duration, stated in the declaration of each cycle | [declaration of a cycle](../objects/cycle.md#^declaration) |
| `allocation_tolerance` | 0.02 | a fraction of the plannable time, by which the hours of a bucket bounded `exact` may depart from its amount | [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md) |
| `bootstrap_appetite` | 4 h | a duration | [bootstrap](../../procedures/bootstrap.md) |

The decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) retires the parameters `cycle_length` and `ritual_durations`, since the declaration of each cycle states its period and the duration of its planning. The same decision renames `stall_cycles` and `orphan_cycles` to `stall_iterations` and `orphan_iterations`. That decision leaves open the names of the fields of a declaration.

The decision on [allocation by target output and direction](../../adr/allocation-by-target-output-and-direction.md) retires the global cap `active_deliverables_max`, whose default was 3. Each bucket of the outer side may state its own cap, `active_max`, with no default. The same decision gives the floor on maintaining work no default amount: each profile proposes its own value. The same decision sizes the reserve for repairs from the logged load of the repairs, and states no default amount for it.

The decision on [decisions and events](../../adr/decisions-and-events.md) renames `stop_overruns` to `drop_overruns`. The verb drop replaces stop, cancel, refuse and decline.

An optional limit bounds the deliveries of members that await an evaluation, as the decision on [members and delegation](../../adr/members-and-delegation.md) admits. The decision states no default for the limit, and leaves its effect open.

## Estimates

| Estimate | Computed from | Used in |
| --- | --- | --- |
| median ratio $r_{50}$, quantile ratio $r_q$ and $\hat\sigma$, per class of calibration: the type of output and the class of predictability | decision entries, with censoring | [calibration](../processes/uncertainty-control.md#^calibration) |
| latency of each party | the date `sent_on` of each request and the date `received_on` of its wait | [latency](../objects/external-party.md#^latency) |
| reactive load per request window | request entries | [request windows](../processes/reactive-work.md#^reserve) |
| weekly capacity, as a distribution | clock entries | [availability](../objects/availability.md) |

## Authored quantities

The following quantities are authored judgments, stated with their basis:

- the budget of a work package, recorded as the raw estimate of the agent and corrected by the median ratio only when a rule reads it, and the appetite;
- the value $V$, the cost of delay $\gamma$ and the worth per hour $\kappa$;
- the rank of a work package;
- the level of risk of a task.

No log revises these judgments, although a log can reveal a misjudged quantity.
