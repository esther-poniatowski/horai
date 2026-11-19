---
tags:
  - decision
status: accepted
created: 2026-11-17
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Member
  - Team file
  - Acknowledgement
  - Delegation to agents
---
# Members and delegation

> [!QUESTION] Goal: how do the agents to which the user delegates work enter a plan, so that the user sees each task that these agents add or close, and the order of the work holds across the user and the agents?

The user, the agent whom the plan serves, delegates tasks to AI agents. These agents close tasks and record new ones. In the pilot workspace, 252 of the 352 commits that changed a task list since May 2026 carry an AI co-author; these commits added 1160 open lines of task lists and removed 1096. The observations of the author describe three failures:

- **Unannounced events.** An agent adds or closes a task without the knowledge of the user.
- **Omitted events.** An agent finishes the work but never closes the task, and a missing closure records nothing.
- **Misplaced tasks.** An agent records in the shared store tasks of its own run, of a parallel run or of future work.

The kernel counted an automated agent to which work is handed as an [external party](../kernel/objects/external-party.md), whose acts a plan never states.

## Decision

- **Member.** A member is an agent run that works only on tasks of the plan and writes its records, under the control of the user. A party does neither: a supervisor, a co-author, a delegated student and a computing cluster remain parties. The hours of a member are never allocated.
- **Team file.** The record `plan/team.yml` declares the members, keyed by their short name. Each member states a `name`, an optional `description`, and the times `joined` and `left`; its status follows from these times. A member that has left stays declared, so that the tasks that name it stay valid. The identifier `user` is reserved for the user. The team file accumulates, apart from the stable file of the parties.
- **Option.** Members belong to the option Delegation of the kernel: a plan that does not enable it declares no team file, and the `author` of its tasks is `user` by default.
- **Author and assignee.** Each task states its `author`, a member or `user`, and an optional `assignee`: `user`, a member, or none for future work.
- **Events.** Each dated event of the life of a task records its time and its actor, as `{at, by}`. The events of a member hold a timestamp with its offset, in the form of ISO 8601, as the clock log does; the events of the user hold a date or a timestamp.
- **Acknowledgement.** To **acknowledge** a task is to accept that the task must be carried out, whoever its assignee. A planning decides each task of a member: it acknowledges the task, or it refuses the task.
  - A task states `acknowledged`, a timestamp with its offset at which a planning last acknowledged the task, empty until the first acknowledgement. A refusal is recorded in the entry of the planning in the log of plannings.
  - A planning acknowledges a task for the user when it commits the task. A planning acknowledges a task for a member without committing time of the user, since the tasks of members never enter the allocation of time. A task that a member has already performed and closed is acknowledged after the fact.
  - Reading the events decides nothing. A task needs a decision when a member recorded an event on it after its last decision.
  - The acknowledgement of a record differs from the evaluation of a delegated output, which the review of its request states.
- **No gate.** A member carries out tasks without waiting for an acknowledgement, and filters the tasks by their assignee, whereas the user filters them by acknowledgement. Two limits hold:
  - a member makes no promise for the user: it changes no commitment and cancels no task of the user;
  - a task that a member writes for the user to perform is committed for the user only by a planning, which acknowledges the task when it commits it.
- **Digest.** The day planning reads a digest of the events recorded by members since the last day planning, and the week planning reads the events of the tasks that await a decision. Every planning may read the events of members to plan the coming iterations, as the decision on [cycles, horizons and operations](cycles-horizons-and-operations.md) states.
- **Urgent tasks.** A task recorded after the weekly commitment, by the user or by a member, enters the week at the day planning when it passes a test of importance, of date or dependency, and of room. The test defines the eighth [lateral entry](../kernel/processes/plannings.md#^lateral-entries).
  - The day planning lists first the candidates: the tasks proposed for the day, as the decision on [plannings across cycles](plannings-across-cycles.md) states.
  - Admitting a candidate acknowledges it, and refusing it decides it. The other tasks of members wait for a decision of a planning, at the week planning at the latest.
  - Urgency is read on recorded facts. A member signals it by the importance of a task and by `proposed_for`, not by a label.
  - The log entry of the day planning lists the admitted tasks, and the season planning counts them.
- **Delegated task.** A task assigned to a member keeps its request, without `party`, and the `follow_up` of its wait states the expected delivery, as the decision on [wait records](wait-records.md) states.
  - The sessions of the user on the task count as *delegating* before the delivery, and as *evaluating* after it; the time of *evaluating* is the time of verification that the log records.
  - The hours of the member do not consume the capacity of the user, and the charge to the final output of the work package is unchanged.
  - A question that blocks a member is answered in the conversation of the member, or recorded as a question task assigned to the user, on which the task of the member depends.
- **Order of the work.** The selection computes the readiness of every task and the waits on members. The key "Hand-off", formerly "Hand-off to a party", also offers first the acts of the user that make a task of a member ready. Members have no capacity. An optional limit bounds the deliveries awaiting an evaluation.
- **Tasks of a run.** Deferred work, and work that another performer must do, enters the store when it is recorded. The other tasks of a run stay in the task tool of the harness or in one scratch file of the run. Before ending, the run completes, drops or records each of them, and deletes the file.
- **Names.** A *hand-off* is the moment at which work passes to another performer, a party or a member. A *delegation* is the relation in which the user assigns work to a member and keeps the accountability for it. The relation `delegates` of a party keeps its name for the work handed to persons outside the plan, such as a delegated student.

## Constraints that decide the design

- **A party is external.** A party works outside the plan, and the file of the parties stays stable, whereas members change with each run.
- **One attention is allocated.** The method divides the time of the user, and the hours of an agent run do not consume it.
- **Dependencies cross the performers.** A task of a member may wait on an act of the user, and the reverse, so the order of the work reads both.
- **A missing closure records nothing.** Only a rule applied before a run ends can catch a task that the run finished without closing.
- **No feature may rely on the history of a version-control system,** as the [constraints of the software](software-constraints.md) state.
- **Oversight must not stop autonomous work.** The references bound the acts of an AI agent by a power to review and to reverse, and require an approval only before the acts that commit others.

## Options weighed

- **Agents as parties of the relation `delegates`.** Rejected by the author: parties are external, whereas members are internal collaborators under the control of the user, acting as a team.
- **Removing a member when its run ends.** Rejected: the tasks that name it would name an undeclared identifier.
- **"Collaborators", "sessions" or "agents" as the name of the file.** Rejected: co-authors are collaborators and parties, a session names a session of work in the clock log, and the user is an agent too.
- **A field `role` for a member.** Rejected: a role is a mission evaluated by a party through deliverables.
- **A stored mark "unreviewed".** Rejected by the author: the times of the events and of the acknowledgement decide it.
- **The name `reviewed_on`.** Rejected: the field holds a time, and "review" names the check of an output and the review of a period.
- **The acknowledgement as a gate on the tasks of members.** Rejected by the author: it would stop autonomous runs, and bury the user under minor tasks.
- **The acknowledgement before the test of urgency.** Rejected by the author: an urgent task would be diluted among many tasks to acknowledge.
- **Three tasks per delegation: the task of the member, a task of delegating and a task of evaluating.** Rejected: the decision on [keyed records, groups of fields and requests](keyed-records-groups-and-requests.md) rejects a hand-off and its wait on two tasks, and the records of a delegation would triple.
- **A blocking question of a member as a request.** Rejected: a request comes from a party, and the question belongs to the delegated task.
- **Two mechanisms of urgency, for the user and for the members.** Rejected: the test reads the same facts on both.
- **Members scheduled with a capacity.** Rejected: such a schedule wins only when members are scarce and slow, and deadlines fall on chains of tasks of members.
- **The tasks of a run in a handoff file, or in a section of the store per run.** Rejected: both reproduce the accumulation of misplaced tasks observed in the pilot.

## Consequences

- This decision amends in place:
  - constraint 4 of the [constraints of the software](software-constraints.md);
  - the [extensions of the kernel](kernel-extensions.md);
  - the request of the decision on [keyed records, groups of fields and requests](keyed-records-groups-and-requests.md);
  - the [explicit names](explicit-names.md);
  - the [vocabulary of activities](activity-vocabulary.md), which gains *delegating*;
  - the kernel notes on the [external party](../kernel/objects/external-party.md), the [commitments](../kernel/foundations/commitments.md) and the [class of problems](../kernel/foundations/problem-class.md);
  - the [research profile](../profiles/research.md).
- The decision on [cycles, horizons and operations](cycles-horizons-and-operations.md) amends this decision in place: every planning may read the events of members.
- Eight notes remain to be restated with the kernel on the new objects:
  - the notes on task selection, the plannings, the views, the log, the file layout and the task record;
  - the procedures of the day planning and of the week planning.
- The author replaced the watermark `acknowledged` of the entry of a day planning by a decision of a planning on each task of a member, so that the acknowledgement follows a decision and not a reading. The author defined the acknowledgement of a task as the acceptance that the task must be carried out, whoever its assignee.
- Thirteen questions remain open:
  - whether the actor of the event `created` replaces the field `author`;
  - a claim of a task by its assignee, after a fresh read of the store;
  - which tasks a member completes, and which it only delivers to the acceptance of the user;
  - a check that reports the open tasks assigned to a member that has left;
  - the rounds of a request, kept as a list when a check rejects an output;
  - buckets of the inner side that read the activity of the hours rather than of the task;
  - the class of calibration of the delegated tasks;
  - a generic note of rules for agents, shipped with `horai` and linked by each project, with a fresh read before every write;
  - concurrent writes by parallel members to one store;
  - whether the orphan rule spares a task assigned to a member, or waiting on one;
  - the effect of the limit on the deliveries awaiting an evaluation;
  - which events of a member call for a new decision on a task already decided, such as a change of its scope or its closure;
  - the time from which the digest of a day planning starts, since the log of plannings dates its entries without a time.
