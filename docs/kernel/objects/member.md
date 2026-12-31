---
tags:
  - definition
index: "[Objects](docs/kernel/objects/_index.md)"
aliases:
  - Member
  - Team file
  - Acknowledgement
  - Digest
  - Delegated task
---
# Member

> [!QUESTION] Goal: how does an agent run to which the user delegates work enter the plan, so that the user sees each event recorded by the run?

A **member** is an agent run that works only on tasks of the plan and writes its records, under the control of the user, the agent whom the plan serves. An [external party](external-party.md#^party) does neither: a supervisor, a co-author, a delegated student and a computing cluster remain parties. The hours of a member are never allocated, and members have no capacity. The rules are stated in the decision on [members and delegation](../../adr/members-and-delegation.md). The option Delegation of the kernel adds the rules of the planning on members. A plan may declare a team file without that option, as the decision on [tracking and planning](../../adr/tracking-and-planning.md) states, and a task without an event `created` has the user as its author. ^member

## Team file

The record `settings/team.yml` declares the members, keyed by their short name, as the [team record](../../specification/team-record.md) documents. Each member states a `name`, an optional `description`, and the times `joined_at` and `left_at`, from which its status follows. After a member leaves, it remains declared, so that the tasks that name it remain valid. The identifier `user` is reserved for the user. ^team

## Author, assignee and events

- **Author and assignee.** `tracking` computes the author and the assignee of a task from its events, and no task states them as fields, by the rule on [performers](../../adr/tracking-and-planning.md#^performers). The author, a member or `user`, is the actor `by` of the event `created`, and the user for a task without that event. The assignee, `user`, a member or a party, is the performer `to` of the last event `delegated`, and the author for a task never delegated.
- **Proposal.** A member, like the user, may propose a task for a planning by `proposed_for`, as the [proposal](../processes/plannings.md#^proposal) states. Only a planning commits the task.
- **Events.** Each task keeps its history in its list [`events`](work-hierarchy.md#^events). Each event names its actor in `by`, the event `delegated` names its performer in `to`, and the event `acknowledged` states its value in `as`.
- **Acknowledgement.** The **acknowledgement** of a task states whether the user has understood a task authored by another than the user, such as a member, as the decision on [decisions and events](../../adr/decisions-and-events.md) states. The acknowledgement is the value `as` of the last event `acknowledged` of the task, and is empty while the task has no such event. The acknowledgement takes one of two values: ^acknowledgement
  - `understood`: the user has understood the task, which can now be decided;
  - `needs_clarification`: the task returns to its author, who reformulates it, specifies it or explains it.

  The acknowledgement no longer states that the task must be carried out. The field `acknowledged`, the time of that former acceptance, is retired, and no task states the acknowledgement as a field.
- **Decision.** A task authored by another than the user can be decided only once it is understood. A planning takes one of the [four decisions](../processes/plannings.md#^four-decisions) on each task that it examines, commit, defer, delegate or drop, whoever its author. Reading the events of a task takes no decision. A task awaits a decision when a member recorded an event on it after its last decision. The decision on a task differs from the evaluation of a delegated output, which the review of the request of the task states.
- **Digest.** The day planning reads the **digest**: the events that members recorded since the last day planning. The week planning reads the events of the tasks that await a decision. When the day planning leaves a task of a member undecided, the task waits for a decision, at the week planning at the latest. Every planning may read the events of members to plan the coming iterations, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. ^digest

## Limits of a member

A member carries out tasks without waiting for a decision. Two limits hold. ^limits

- A member makes no promise for the user: it changes no [commitment](commitment-state.md#^states) and drops no task of the user.
- When a member writes a task for the user to perform, only a planning commits the task for the user, once the user has understood it.

## Delegated task

A task assigned to a member keeps its [request](external-party.md#^waiting), without `party`, and the `follow_up_on` of the wait named in the field `wait` of the request states the expected delivery. A delegated task passes through two states of the work of the user. ^delegated-task

- **Before the delivery,** the sessions of the user on the task count as *delegating*.
- **After the delivery,** they count as *evaluating*, the time of verification that the log records, and the user records the event `completed` of the task once the review of the request accepts the output.

The hours of the member do not consume the capacity of the user, and the task remains charged to the target output of its work package. The tasks of members enter the order of the work, and never the allocation of time.

## Open questions

The decision on members leaves open, among other questions:

- which tasks a member completes, and which tasks it only delivers to the acceptance of the user;
- which events of a member call for a new decision on a task already decided, such as a change of its scope or its closure;
- the time from which the digest of a day planning starts, since the log of plannings dates its entries without a time.
