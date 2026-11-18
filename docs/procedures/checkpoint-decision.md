---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Checkpoint decision
---
# Checkpoint decision

> [!QUESTION] Goal: what is decided when the budget of a piece of work is consumed?

The decision applies the rules of [uncertainty control](../kernel/processes/uncertainty-control.md).

1. **State.** Write in two sentences what was obtained and what remains unknown.
2. **Count.** Read the number of earlier overruns of the same work package.
3. **Value.** Under a cardinal worth, compute $G(\Delta)$ for the renewals considered, as the [stop by value](../kernel/processes/uncertainty-control.md#^stop-by-value) states.
4. **Decide.** Record exactly one outcome:
   - **Stop.** The work package is closed as not obtained, and what was ruled out is stated in the rationale of the decision entry. This is the default at the overrun `stop_overruns`, and whenever no renewal has $G(\Delta) > 0$, except for a [non-negotiable](../kernel/foundations/commitments.md#^c-non-negotiable) work package, which has no default outcome.
   - **Reduce.** The `output` and its `acceptance_criteria`, or the `question` of an exploration, are narrowed to the scope supported by the evidence, with a budget for the reduced scope.
   - **Renew.** A new budget is given, with a written statement of what has changed since the first budget.
5. **Deadline.** Open the [deadline feasibility](deadline-feasibility.md) at its adjustment of scope when the work package lies under a hard deadline and the outcome is a stop or a reduction. The work package is not closed silently. A renewal under a deadline is admissible only if the feasibility test still passes.
6. **Propagate.** For a stop or a reduction, review the work packages that depended on the stopped or reduced one, the [phase](../kernel/objects/phase.md) of the deliverable, and the parties that await the result.
7. **Log.** Record the decision entry, whose ratio is censored for a stop or a reduction, for the [calibration](../kernel/processes/uncertainty-control.md#^calibration).

> [!WARNING]
> Renewal is the easy outcome. Its rationale must name a fact that was unknown when the first budget was set.
