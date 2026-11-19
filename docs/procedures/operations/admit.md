---
tags:
  - procedure
index: "[Operations](docs/procedures/operations/_index.md)"
aliases:
  - Admit
  - Operation admit
---
# Admit

> [!QUESTION] Goal: which deliverables become active at a planning whose cycle declares the operation, so that the plan stays small enough for the other rules to work?

The operation **admit** admits deliverables under the cap `active_deliverables_max` and the [feasibility test](../../kernel/processes/imposed-deadlines.md#^feasibility-test), by the rule of [admission](../../kernel/processes/plannings.md#^admission). ^admit

## Cycles

The default declaration of the season alone lists *admit* among the operations of its planning, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. An admission does not expire at the next planning of that cycle: it holds until the deliverable is stopped or done, as the decision on [plannings across cycles](../../adr/plannings-across-cycles.md) states.

## Records

- **Read:**
  - the deliverables awaiting admission and their deadlines, in the [level records](../../specification/level-records.md);
  - the ideas marked ready, in the [ideas file](../../specification/capture-record.md);
  - the `admission` criteria of each aim, in the [agent settings](../../specification/agent-settings-record.md);
  - the cap `active_deliverables_max`, a [policy](../../kernel/foundations/parameters.md#^parameter-table).
- **Written:**
  - the `status`, the `phase` and the deadlines of each admitted deliverable, on its level record;
  - the choice of the agent, in the entry of the planning in the log of plannings.

## Steps

1. **Candidates.** The user takes the deliverables among the candidates of the third step of the [common policy](../../kernel/processes/plannings.md#^common-policy). At the season, these are the deliverables awaiting admission and the ideas marked ready to become deliverables.
2. **Places.** The user counts the places free under `active_deliverables_max`. A deliverable derived from another, such as the talk of an article, shares the place of its source.
3. **Criteria.** The user checks each candidate against the [admission criteria](../../kernel/objects/role-and-aim.md#^admission-criteria) of its aim, when the aim states them:
   - a criterion of readiness, in `ready_when`, names a recorded fact that must hold, such as an accepted abstract for a talk;
   - the criterion of fit, `active_during`, names the period within which the deliverable may be active.

   The form of a criterion of readiness remains open in the decision on [aims and targets](../../adr/aims-and-targets.md).
4. **Feasibility.** The user runs the [deadline feasibility](../deadline-feasibility.md) with every deadline of each candidate. When the test fails for a candidate, the candidate is not admitted. When the option of imposed deadlines is off, no deadline is tested.
5. **Order.** When the candidates that pass outnumber the free places, the user admits them in a fixed order, as the decision on aims and targets states. First come the candidates of a bucket of the outer side that holds no active work. Next come the candidates with the earliest deadline. Last comes the choice of the agent, recorded in the log entry of the planning. No record names the field that holds that choice.
6. **Admission.** The user gives each admitted deliverable its phase and its deadlines. The `status` of the deliverable records its admission.
