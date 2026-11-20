---
tags:
  - decision
status: accepted
created: 2026-11-18
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Wait record
  - Wait
---
# Wait records

> [!QUESTION] Goal: how is an awaited response or event recorded, so that any number of tasks depend on it and no task restates it?

The decision on [keyed records, groups of fields and requests](keyed-records-groups-and-requests.md) held a wait in the request of the task that opened the exchange. However, the decision on [parties, derived deliverables and the lifetimes of the profile](parties-and-derived-deliverables.md) states that a wait keeps its own record. To wait for the response, a task depended on the task that sent the request. An event that no task requested, such as a dataset that others will release, had no record.

## Decision

- **Wait.** A wait is a keyed record of a store of actions, under the mapping `waits`, beside the tasks of that store. A wait states what it `expects`, the date of its follow-up in `follow_up_on`, and the date of the response in `received_on`.
- **Opening.** A wait is opened by the request of a task, or by no task, for an event that the agent did not request.
- **Request.** The request of a task names its wait, and keeps `party`, `sent_on`, `fallback_by` and `review`. A request addressed to a member names its wait in the same way.
- **Dependents.** A task that needs the response states `depends_on: {on: <key of the wait>}`.

## Constraints that decide the design

- **A task refers to a wait and does not restate it.** Several tasks may need one response, and each of them would otherwise restate the expected response and the date of its follow-up.
- **An awaited event may have no sending task.** A response that no task requested still blocks the tasks that need it.

## Options weighed

- **The wait inside the request of the sending task.** Rejected by the author: the agent would have to create a task only to hold the wait of an event that no task opened.
- **A task that receives the event, with a request that states no `sent_on` date.** Rejected by the author in favour of a record of the wait itself.
- **All the waits of a plan in one file.** Rejected: the waits would sit apart from the tasks that depend on them.

## Consequences

- This decision amends in place the decision on [members and delegation](members-and-delegation.md), whose delegated task states its expected delivery on its wait.
- This decision also replaces the fields `expects`, `follow_up` and `received` of the request of the decision on [keyed records, groups of fields and requests](keyed-records-groups-and-requests.md). That decision names it in a callout.
- The schema of the store of actions gains the mapping `waits`, and the kernel note on the external party and the task record follow.
- A wait that no request opens states its `party`, as the [explicit names](explicit-names.md) fix.
- The decision on [dates and urgency](dates-and-urgency.md) amends this decision in place: `follow_up` becomes `follow_up_on`, `sent` becomes `sent_on`, `received` becomes `received_on`, and `fallback` becomes `fallback_by`.
- Three questions remain open:
  - when a wait counts as completed for the tasks that depend on it;
  - whether the sending task still counts as completed for its dependents once the response is received;
  - which planning lists a wait whose `follow_up_on` has passed.
