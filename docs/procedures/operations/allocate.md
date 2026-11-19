---
tags:
  - procedure
index: "[Operations](docs/procedures/operations/_index.md)"
aliases:
  - Allocate
  - Operation allocate
---
# Allocate

> [!QUESTION] Goal: how is the work committed by a planning fitted to the amounts of the buckets, on the outer side and on the inner side?

The operation **allocate** fits the work to the amounts of the [buckets](../../kernel/objects/bucket.md#^bucket), as the [allocation of capacity](../../kernel/processes/capacity-allocation.md) states. ^allocate

## Cycles

Two default declarations list *allocate* among the operations of their planning, each on one [side](../../kernel/objects/bucket.md#^sides) of the buckets, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states:

- the round allocates on the outer side: its planning fits the budgets of the selected work packages to the amount of each bucket of the outer side;
- the week allocates on the inner side: its planning commits tasks to meet the floors of the inner side, within the amount of each bucket of the outer side.

A rule names these cycles by their declaration, "the cycle that allocates on the outer side" and "the cycle that allocates on the inner side". The rules of both variants are stated in the decision on the [fit of work to capacity](../../adr/fit-of-work-to-capacity.md).

## Records

- **Read:**
  - the buckets, in the [agent settings](../../specification/agent-settings-record.md);
  - the iteration of the cycle and its cool-down, in the [calendar record](../../specification/calendar-record.md);
  - the budget, the predictability and the rank of each work package, in the [level records](../../specification/level-records.md);
  - the tasks of the stores of actions, with their class, their activity and the type of their output.
- **Written:**
  - the work packages split by the fit, in their store of actions;
  - the work packages and the tasks committed, in the entry of the planning in the log of plannings.

## Steps on the outer side

1. **Amounts.** From the calendar record, the user computes the amount of each bucket on types of deliverable on an iteration of the cycle. The [cool-down](../../kernel/objects/cycle.md#^cool-down) of the cycle, when it holds one, is subtracted. The capacity of the cool-down serves the work on debt. Every work package under a budget may draw on the cool-down when it overruns, whereas an exploration never does.
2. **Sums.** For each bucket of the outer side, the user sums the budgets of its selected work packages, and compares the sum with the amount of the bucket. Each budget is read corrected once by the current median ratio of its [class of calibration](../../kernel/processes/uncertainty-control.md#^calibration).
3. **Excess.** When the sum exceeds the amount, the user removes the work packages of lowest rank within the bucket until the sum fits, never a [non-negotiable](../../kernel/foundations/commitments.md#^c-non-negotiable) work package. The user splits a work package larger than the amount.
4. **Shortfall.** When the sum falls short of the amount, the user reports the shortfall. Then further work packages of that bucket may be selected. The spare time is not moved to another bucket.
5. **Floors on assets.** On the inner side, the user checks only that the budgets of the work packages that name an asset reach the sum of the floors on maintenance and on capability building.

The fit of the work packages without a final output and of the overhead against their reserves remains open in the decision on the fit of work to capacity.

## Steps on the inner side

1. **Amounts of the outer side.** The user commits tasks within the amount of each bucket of the outer side.
2. **Floors.** The user commits tasks to meet the floors of the inner side, and reports each floor left short.
