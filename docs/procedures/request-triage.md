---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Request triage
---
# Request triage

> [!QUESTION] Goal: what is decided at the arrival of an unplanned request?

The triage applies the rules of [reactive work](../kernel/processes/reactive-work.md), and takes place in a request window, or at once for a request whose response mode is `immediate`.

1. **Kind and response mode.** Assign the request one of the kinds declared in the method profile, and read the [response mode](../kernel/processes/reactive-work.md#^response-modes) of that kind. A party may state its own response mode per kind in the file of the parties. A request does not choose its own response mode.
2. **Size.** Judge whether the response fits in a request window.
3. **Decide.** Record exactly one [outcome](../kernel/processes/reactive-work.md#^triage):
   - **Respond**, now for `immediate`, in this or the next request window for `windowed`.
   - **Convert**, when the response exceeds a request window: create a task or a work package with the origin `request`. The new record names its parent as the decision on [stores of actions and the life of a task](../adr/stores-of-actions-and-task-life.md) states. If the requester relies on a date, run the [deadline feasibility](deadline-feasibility.md) before promising it.
   - **Redirect**, and tell the requester to whom.
   - **Decline**, and tell the requester why.
4. **Acknowledge.** For a conversion, tell the requester the date at which the response will come.
5. **Count.** The request entry is logged. When the kind reaches `recurrence_threshold` occurrences, open a [tooling request](tooling-request.md).
