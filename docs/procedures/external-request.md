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

The procedure applies the rules of [external coordination](../kernel/processes/external-coordination.md). The same steps serve a delegation and a hand-off that awaits an acceptance or a review. A delegation goes either to a person outside the plan, through the relation `delegates`, or to a [member](../kernel/objects/member.md).

1. **Content.** State what is asked, in a form that the party can answer without a further exchange: the artifact expected, its form, and the date at which it is needed. For a delegation, state the test of acceptance.
2. **Expected date.** For a party, read its latency at `calibration_quantile`. Below `latency_min_samples` responses, ask the party for a date, or judge one, and mark it as authored. For a member, state the expected delivery. The class of calibration of delegated tasks remains open in the decision on [members and delegation](../adr/members-and-delegation.md).
3. **Latest date.** Under a deadline, compute the latest date of the request and of the response, as the [three acts](../kernel/processes/external-coordination.md#^three-acts) state.
4. **Fallback.** Under a deadline, or for the work package of largest successor work, state the fallback.
5. **Send.** Send the request as soon as its content is stated, in the next request window if need be.
6. **Mark.** Record the exchange in the field `coordination.request` of the task that sends it: the party, declared or [occasional](../kernel/objects/external-party.md#^party), the expected return `expects`, the date `sent`, the `follow_up` and, from step 4, the `fallback`. For a delegation, add the `review` with the test of the output. A request to a member omits the `party`, and its `follow_up` states the expected delivery, as the decision on [members and delegation](../adr/members-and-delegation.md) states. Each task that needs the response names the sending task in its `depends_on`.
7. **Close.** At the response, record its date in `received`, and create the tasks of revision if work was done on an assumption. For a delegation, review the output against its test in the same task, whose time after the response counts as verification, record the date `accepted`, and complete the task.
