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
3. **Value.** Under a cardinal worth, compute $G(\Delta)$ for the renewals considered, as the [drop by value](../kernel/processes/uncertainty-control.md#^drop-by-value) states.
4. **Decide.** Record exactly one outcome:
   - **Drop.** The work package is closed as not obtained, by its event `dropped`, and the rationale of the decision entry states the options ruled out. The drop is the default at the overrun `drop_overruns`, and whenever no renewal has $G(\Delta) > 0$, except for a [non-negotiable](../kernel/foundations/commitments.md#^c-non-negotiable) work package, which has no default outcome.
   - **Reduce.** The `output` and its `acceptance_criteria`, or the `question` of a work package that states one, are narrowed to the scope supported by the evidence, with a budget for the reduced scope. The work package records the event `reduced`.
   - **Renew.** A new budget is given, with a written statement of what has changed since the first budget.
5. **Deadline.** Open the [deadline feasibility](deadline-feasibility.md) at its adjustment of scope when the work package lies under a hard deadline and the outcome is a drop or a reduction. The work package is not closed silently. A renewal under a deadline is admissible only if the feasibility test still passes.
6. **Propagate.** For a drop or a reduction, review the work packages depending on it, the [roadmap](../kernel/objects/milestone.md#^roadmap) of the [endeavor](../kernel/objects/milestone.md#^endeavor), and the parties awaiting the result.
7. **Log.** Record the decision entry, whose ratio is censored for a drop or a reduction, for the [calibration](../kernel/processes/uncertainty-control.md#^calibration).

> [!WARNING]
> Renewal is the outcome that changes nothing in the plan. Its rationale must name a fact that was unknown when the first budget was set.
