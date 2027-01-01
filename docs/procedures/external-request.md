---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - External request
  - Handoff
  - Delegation brief
---
# External request

> [!QUESTION] Goal: how is a request to an external party or to a member stated, so that the wait is visible and bounded?

The procedure applies the rules of [external coordination](../kernel/processes/external-coordination.md). The same steps serve a delegation and a hand-off that awaits an acceptance or a review. A delegation is addressed either to a person outside the plan, through the relation `delegates`, or to a [member](../kernel/objects/member.md).

1. **Content.** State what is asked, in a form that the party can answer without a further exchange: the artifact expected, its form, and the date at which it is needed. For a delegation, state the test of acceptance.
2. **Expected date.** For a party, read its latency at `calibration_quantile`. Below `latency_min_samples` responses, ask the party for a date, or judge one, and mark it as authored. For a member, state the expected delivery. The class of calibration of delegated tasks remains open in the decision on [members and delegation](../adr/members-and-delegation.md).
3. **Latest date.** Under a deadline, compute the latest date of the request and of the response, as the [three acts](../kernel/processes/external-coordination.md#^three-acts) state.
4. **Fallback.** Under a deadline, or for the work package of largest successor work, state the fallback.
5. **Send.** Send the request as soon as its content is stated, in the next request window if need be.
6. **Mark.** Open the [wait](../adr/wait-records.md) of the exchange, under `waits` in a store of actions. The wait states the expected return `expects` and the date of its `follow_up_on`.
   - Record the request in the field `coordination.request` of the sending task. The request names its wait by a logical target in its field `wait`, and states the party, declared or [occasional](../kernel/objects/external-party.md#^party), the date `sent_on` and, from step 4, the date `fallback_by`. For a delegation, add the `review` with the test of the output.
   - A request to a member omits the `party`, and the `follow_up_on` of its wait states the expected delivery, as the decision on [members and delegation](../adr/members-and-delegation.md) states.
   - Make each task that needs the response depend on the wait, by `depends_on: [{'on': {id: <identifier of the wait>}}]`.
7. **Close.** At the response, record its date in the field `received_on` of the wait, and create the tasks of revision if work was done on an assumption. For a delegation, review the output against its test in the same task, whose time after the response counts as verification, record the date `accepted_on`, and complete the task.

> [!NOTE]
> An awaited event requested by no task, such as the release of a dataset by others, is recorded as a wait that no request opens. Such a wait states its `party`. A wait counts as done for the tasks that depend on it once it records `received_on`, and the sending task once it is completed or dropped, by the rule on the [completion of a wait](../adr/tracking-and-planning.md#^wait-done).
