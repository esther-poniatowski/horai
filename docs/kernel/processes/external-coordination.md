---
tags:
  - theory
index: "[Processes](docs/kernel/processes/_index.md)"
aliases:
  - External coordination
  - Request, follow-up and fallback
  - Hand-off
---
# External coordination

> [!QUESTION] Goal: how does a plan that schedules one agent, the user, account for the persons on whom the work waits, for those who wait on it, and for the delegates of the user?

An [external party](../objects/external-party.md) is never scheduled, by the eighth [commitment](../foundations/commitments.md#^c-own-acts), and neither is a [member](../objects/member.md). Each relation with a party or a member is therefore reduced to acts of the user.

## Outbound: the agent awaits a party

An [external dependency](../objects/dependency.md#^external-dependency) is managed by three acts, all fixed at the moment of the request. ^three-acts

| Act | Content | Date |
| --- | --- | --- |
| Request | what is asked, in a form that the party can answer without a further exchange | no later than the latest date below |
| Follow-up | a reminder, or a check of the state | the expected date of the response, read from the [latency](../objects/external-party.md#^latency), and recorded as the `follow_up_on` of the [wait](../objects/external-party.md#^waiting) |
| Fallback | another supplier, a reduced scope, or work on a stated assumption | the latest date at which the work package can still be met without the party |

- **Hand off first.** The request is made as soon as its content can be stated, and before the work of the agent that could run in parallel, as the [key of the hand-off](task-selection.md#^hand-off-key) states. It may be made in the next request window.
- **Latest date of a request.** For a work package under a deadline $D$, the request is sent no later than a latest date. That date is $D$, minus the remaining work of the user after the artifact arrives, minus the latency of the party at `calibration_quantile`.
- **A fallback is required under a deadline,** and for a work package with the largest successor work of its deliverable.
- **Work on an assumption is marked.** A result produced on an assumed response is revised when the response arrives, and the revision is a [lateral entry](plannings.md#^lateral-entries).

## Delegation

A *delegation* is the relation in which the user assigns work to a member and keeps the accountability for it, as the decision on [members and delegation](../../adr/members-and-delegation.md) states. The relation `delegates` of a party keeps its name for the work handed to persons outside the plan, such as a delegated student. Either way, the delegated task keeps one request, and adds two acts to the three above. ^delegation-acts

- **Brief.** The brief states the output expected and the test by which the user will accept it, so that the review is a check against a stated test. A request addressed to a member omits `party`, and the `follow_up_on` of the wait named in its field `wait` states the expected delivery.
- **Review.** The review of the output belongs to the delegated task. The time of the user on the delegated task after the delivery or the response counts as *evaluating*, the time of [verification](feedback.md#^verification-time). The user records the event `completed` of a delegated task only once the review accepts the output. Two questions remain open. The first is which tasks a member completes itself, and which it only delivers to the acceptance of the user. The second is whether the rounds of a request are kept as a list when a check rejects an output.
- **Hours of a member.** The hours of a member do not consume the capacity of the user, and the charge to the target output of the work package is unchanged. A question that blocks a member is answered in the conversation of the member. Otherwise, it is recorded as a question task assigned to the user, on which the task of the member depends.

## Inbound: a party awaits the agent

- **A hand-off has an acceptance.** A result that a party consumes is completed when the party accepts it. The acceptance by that party is one of the acceptance criteria of a deliverable handed to it, as the decision on [aims and targets](../../adr/aims-and-targets.md) states. The hand-off states the part delivered, the part remaining and the return expected.
- **A review is a loop with a latency.** A result that a party reviews passes three [milestones](../objects/milestone.md#^milestone): the submission, reached by the agent; the decision, reached by the party; and the revision, reached by the agent. A wait is open between the submission and the decision, and is planned as an external dependency. The decision fixes the scope of the revision, so the work packages of the revision are created after the decision.
- **A promise to a party is tested before it is made,** as the rule on [promised dates](../objects/deadline.md#^promised-date) states.

## Synchronization

The recurring meetings with each [party to whom the agent is accountable](../objects/external-party.md) are appointments, whose preparation has its own reserve, as the [allocation of capacity](capacity-allocation.md#^preparation) states. The meetings with a single such party bound the rounds, as the [planning process](plannings.md) states. Between two meetings, the questions for that party are batched, unless one of them hands off to a party under a deadline.

The steps are given in the [procedure for an external request](../../procedures/external-request.md).
