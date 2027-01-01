---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - External party
  - Party to whom the agent is accountable
  - Waiting condition
  - Relations with external parties
  - Delegation
---
# External party

> [!QUESTION] Goal: how do the persons outside the agent enter a plan, given that the plan schedules the agent alone?

An **external party** is a person, an organization or an automated system, other than the agent, whose action the work awaits, who awaits a result of the work, or to whom the agent hands part of its own work. A party works outside the plan. An AI agent run that works on the tasks of the plan, under the control of the agent whom the plan serves, is not a party but a [member](member.md). A party is never scheduled: a plan states only the acts of the agent toward it. ^party

A party is declared once in the file of the parties, `settings/parties.yml`, with an identifier and a name. The declaration may also state the relations of the party and its response mode for each kind of request. A record names a declared party by its identifier, in a field such as `party` or `accountable_to`, and names an occasional party by a mapping `{name: ...}`. An identifier that no declaration bears is an error, so that a misspelled name does not create a party.

## Relations

A party bears one or several relations to the work. ^relations

| Relation | The party | Acts of the agent | Object concerned |
| --- | --- | --- | --- |
| `supplies` | provides an output needed by a work package | request, follow-up | [external dependency](dependency.md#^external-dependency) |
| `delegates` | performs a part of the work of the agent, on its instruction | brief, follow-up, review of the output | an external dependency whose output the agent verifies |
| `consumes` | receives a result | handoff | [definition of done](work-package.md#^definition-of-done) by acceptance |
| `reviews` | judges or approves a result before it counts | submission, revision | a work package of review |
| `imposes` | fixes a date or a requirement | negotiation | [deadline](deadline.md) |
| `requests` | sends unplanned demands | triage, response | the [reserve that serves requests](bucket.md#^reserves), within the response mode of the party |

- **Delegation differs from supply by its verification.** The output of a delegated task is the agent's responsibility, so its review is a task of the agent, and its time is [logged apart](../processes/feedback.md#^verification-time). The relation `delegates` keeps its name for the work handed to persons outside the plan.
- **Direction is outside the kernel.** Allocating the work of a team is a different problem, as the [boundaries of the class](../foundations/problem-class.md) state.

## Party to whom the agent is accountable

The **party to whom the agent is accountable** for a deliverable is the party that the field `accountable_to` of the deliverable names: it usually reviews, imposes, and fixes dates of synchronization. Each deliverable names at most one such party, and the agent may be accountable to several parties across its deliverables. ^accountable-party

- **With one party to whom the agent is accountable,** the dates of synchronization of that party bound the [round](cycle.md#^round).
- **With several such parties,** the round follows the cadence of the agent, and the meetings of each party enter the plan as appointments. The [weekly report](../processes/feedback.md#^weekly-report) can be restricted to the deliverables for which the agent is accountable to one party.

## Waiting

A task or a work package is **waiting** when its next act belongs to a party. The awaited response or event is recorded once, as a **wait**, as the decision on [wait records](../../adr/wait-records.md) states. Any number of tasks then depend on the wait, and no task restates it. ^waiting

- **Wait.** A wait is a keyed record of a store of actions, under the mapping `waits`, beside the tasks of that store. A wait states the response that it `expects`, the date of its `follow_up_on`, and the date of the response in `received_on`.
- **Opening.** A wait is opened by the request of a task, or by no task, for an event that the agent did not request, such as a dataset that others will release. A wait that no request opens states its `party`.
- **Request.** The task that sends a request records the exchange in its field `coordination.request`. The request names its wait by a logical target in its field `wait`, and states the `party`, the date `sent_on`, the date `fallback_by` and the `review`. The sending task waits from the date sent to the date at which its wait records the response as received.
- **Dependents.** Each task that needs the response states `depends_on: [{'on': {id: <identifier of the wait>}}]`. Under the option of external parties, the latency of the party computes the expected date of the response.
- **The wait attaches to the tasks that need the output.** These tasks leave the candidates of the selection until the response arrives. The other tasks of the same work package remain candidates. A work package is shown as waiting when it holds an open waiting task and each of its open tasks awaits a response, by the rule on the [waiting](../../adr/tracking-and-planning.md#^waiting). An open task awaits a response directly, or through a wait or a task on which it depends.
- **The follow-up is an act of the agent.** Its date, the `follow_up_on` of the wait, is set at the moment of the request, and the follow-up appears in the week in which that date falls.
- **Waiting is a condition, not a commitment state.** A task keeps its [commitment state](commitment-state.md) while it waits.
- **Completion of a wait.** A wait counts as done for the tasks that depend on it once it records `received_on`, and the sending task counts as done for its dependents once it is completed or dropped, by the rule on the [completion of a wait](../../adr/tracking-and-planning.md#^wait-done).
- **Open question.** The decision on wait records leaves one question open: which planning lists a wait whose `follow_up_on` date has passed.

## Latency

The **latency** of a party is the time between a request and its response. It is logged per party, and its median and its quantile `calibration_quantile` set the expected dates, as for the [calibration](../processes/uncertainty-control.md#^calibration) of budgets. ^latency

- **Cold start.** Below `latency_min_samples` responses, the expected date is the one that the party states, or the one that the agent judges, and it is marked as authored.
- **Paths are conservative.** Summing the quantiles of the latencies along a path overstates the quantile of the path. The overstatement is accepted, since a late external dependency costs more than an early request.
