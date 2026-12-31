---
tags:
  - theory
index: "[Processes](docs/kernel/processes/_index.md)"
aliases:
  - Feedback
  - Metrics of the method
  - Weekly report
---
# Feedback

> [!QUESTION] Goal: from which observations are the estimates of the method revised and its policies questioned, without creating metrics that can be gamed?

## Metrics

The week planning reads three core metrics, computed from the [log records](../../specification/log-record.md). ^core-metrics

1. **Hours per bucket**, each compared with its amount according to its bound, as the [form of a bucket](capacity-allocation.md#^bucket-form) states. The time of verification of a delegated output, reported apart, is the time of the [sessions](../../specification/log-record.md#^session) of the user on the delegated task that start on or after the day of the delivery or the response, which its wait records in `received_on`. That time counts as *evaluating*, as the decision on [members and delegation](../../adr/members-and-delegation.md) states. ^verification-time
2. **Ratio of time consumed to budget**, by [class of calibration](uncertainty-control.md#^calibration), with its median and its quantile.
3. **Overhead of the method**, the hours of the tasks of the overhead over the week, against the reserve of the overhead.

The week planning also reports the hours of each [workstream](../objects/activity.md#^workstream) as a view, as the decision on [workstreams and effect](../../adr/workstreams-and-effect.md) states.

The values of the [indicators](../objects/role-and-aim.md#^indicator) of the standing outputs, the endeavors and the aims are stated by the agent, and not computed from the log records. The agent records each value in the [log of indicators](../../specification/log-record.md#^indicator-entry), `log/indicators/<year>.yml`, and `horai` computes none. When an indicator of a standing output states a level, it belongs to the standard of that output. An indicator with a level may also serve as an acceptance criterion or as a [threshold](../objects/role-and-aim.md#^threshold). An indicator without a level is only reported at the review, as the decision on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md) states.

Each option that the settings turn on adds one metric. ^extension-metrics

| Option | Metric |
| --- | --- |
| Reactive work | the load per request window against its length, and the fraction of requests served within the time of response of their response mode |
| External parties | the latency of each party, with its median and its quantile |
| Imposed deadlines | the buffer consumed of each deadline against its work done |

## Two kinds of revision

The observations are used differently according to the [kind of parameter](../foundations/parameters.md#^parameter-kinds) that they concern. ^two-revisions

- **Estimates are revised without a decision.** The ratios, the latencies, the reactive load and the availability are recomputed from the logs at each iteration of the cycle that commits the work packages, the round by default.
- **A deviation from a policy is recorded as a deviation entry.** A **deviation** is a departure of the recorded work from a policy, such as a missed threshold of an aim. The entry is listed for the planning of the cycle that commits endeavors, the season planning by default. It is never corrected by changing the policy to match the logs: an under-spent floor calls for its protection, or for a recorded decision to lower it. A deviation calls for no additional effort either.

## Weekly report

Each week, a report is computed from the decision entries and the completed tasks of the week. For each active deliverable, it states what was decided, with the rationale of each decision, and what was completed. The report serves the agent, and any reader to whom the agent shows it, such as a party to whom the agent is accountable; it can be restricted to the deliverables for which the agent is accountable to one party. ^weekly-report

The report replaces a written evidence note, which the [ratified ontology](../../adr/ratified-ontology.md) judged redundant with the decision entries. A week without a decision shows only its completed tasks.

## Limits

- **Perceived speed is not evidence.** The speedup attributed to delegation is measured from the logs, since the perception of it is [unreliable](../../references/ai-delegation.md).
- **Few instruments.** The method starts with its [minimal core](../foundations/core-and-options.md#^core) and four [views](../../specification/views.md). An instrument is added only when a decision lacked the information that it would give.
