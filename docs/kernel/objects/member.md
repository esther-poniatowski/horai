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

A **member** is an agent run that works only on tasks of the plan and writes its records, under the control of the user, the agent whom the plan serves. An [external party](external-party.md#^party) does neither: a supervisor, a co-author, a delegated student and a computing cluster remain parties. The hours of a member are never allocated, and members have no capacity. The rules are stated in the decision on [members and delegation](../../adr/members-and-delegation.md). Members belong to the option Delegation of the kernel: a plan that does not enable it declares no team file, and the `author` of its tasks is `user` by default. ^member

## Team file

The record `plan/team.yml` declares the members, keyed by their short name, as the [team record](../../specification/team-record.md) documents. Each member states a `name`, an optional `description`, and the times `joined` and `left`, from which its status follows. After a member leaves, it stays declared, so that the tasks that name it stay valid. The identifier `user` is reserved for the user. ^team

## Author, assignee and events

- **Author and assignee.** Each task states its `author`, a member or `user`, and an optional `assignee`: `user`, a member, or none for future work.
- **Proposal.** A member, like the user, may propose a task for a planning by `proposed_for`, as the [proposal](../processes/plannings.md#^proposal) states. Only a planning commits the task.
- **Events.** Each dated event of the life of a task records its time and its actor, as `{at, by}`.
- **Acknowledgement.** The **acknowledgement** of a task is the acceptance, by a planning, that the task must be carried out, whoever its assignee. A planning decides each task of a member: it acknowledges the task, or it refuses the task. A planning acknowledges a task for the user by committing it, and a task for a member without committing time of the user. A task that a member has already performed and closed is acknowledged after the fact. The planning records the time of the acknowledgement in the field `acknowledged` of the task, a timestamp with its offset, empty until the first acknowledgement; a refusal is recorded in the log of plannings. Reading the events of a task decides nothing. A task awaits a decision when a member recorded an event on it after its last decision. The acknowledgement of a task differs from the evaluation of a delegated output. The review of the request of the task states that evaluation. ^acknowledgement
- **Digest.** The day planning reads the **digest**: the events that members recorded since the last day planning. The week planning reads the events of the tasks that await a decision. When the day planning leaves a task of a member undecided, the task waits for a decision, at the week planning at the latest. Every planning may read the events of members to plan the coming iterations, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. ^digest

## Limits of a member

A member carries out tasks without waiting for an acknowledgement. Two limits hold. ^limits

- A member makes no promise for the user: it changes no [commitment](commitment-state.md#^states) and cancels no task of the user.
- When a member writes a task for the user to perform, only a planning commits the task for the user, and that commitment acknowledges the task.

## Delegated task

A task assigned to a member keeps its [request](external-party.md#^waiting), without `party`, and the `follow_up` of the wait that the request names states the expected delivery. A delegated task passes through two states of the work of the user. ^delegated-task

- **Before the delivery,** the sessions of the user on the task count as *delegating*.
- **After the delivery,** they count as *evaluating*, the time of verification that the log records, and the task is completed once the review of the request accepts the output.

The hours of the member do not consume the capacity of the user, and the task stays charged to the final output of its work package. The tasks of members enter the order of the work, and never the allocation of time.

## Open questions

The decision on members leaves open, among other questions:

- whether the actor of the event `created` replaces the field `author`;
- which tasks a member completes, and which tasks it only delivers to the acceptance of the user;
- which events of a member call for a new decision on a task already decided, such as a change of its scope or its closure;
- the time from which the digest of a day planning starts, since the log of plannings dates its entries without a time.
