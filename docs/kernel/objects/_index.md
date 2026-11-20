---
tags:
  - index
index: "[Kernel](docs/kernel/_index.md)"
aliases:
  - Objects of a plan
---
# Objects

Defines the objects that a plan states

## Classes of work and the time of the agent

The role, the output and the activity classify the work, and the bucket and the availability state its time.

- [Role and aim](role-and-aim.md): names the missions of the agent and the aims whose criteria judge its deliverables and its assets
- [Output](output.md): classes each output, so that the hours of every task are charged to one target output
- [Activity](activity.md): classes each task by its verb and by its relation to the capacity of the agent
- [Bucket](bucket.md): defines a named amount of the time of the agent and the object that receives it, apart from the rules dividing and placing it
- [Availability](availability.md): states how much time the agent has, how predictably, and in which spans

## Results, their structure and their performers

- [Hierarchy of charging](work-hierarchy.md): places each task under at most one parent, from the role to the task, so that its hours count once at each level
- [Endeavor and milestone](milestone.md): defines the bounded efforts committed by the agent, and the checkable states that lead each one to its end
- [Work package](work-package.md): defines the unit of work that carries a budget within one iteration of the cycle that commits it
- [Dependency](dependency.md): names the outputs and the tasks required by a work package, rather than the tools generating them
- [External party](external-party.md): defines the persons outside the plan on whom the work waits, who wait on it, or to whom the agent delegates
- [Member](member.md): defines the agent runs that work on the tasks of the plan under the control of the user, and how their events reach the user

## Promises, time and value

- [Commitment state](commitment-state.md): separates a recorded task from a task committed for an iteration of a cycle
- [Deadline](deadline.md): defines the dates of a milestone or a task, among them a date that the agent cannot move alone, and the margin that protects it
- [Appetite](appetite.md): fixes the time that a piece of work is worth, according to its predictability
- [Value](value.md): states on which scale the worth of a result is stated, and what a cost of delay measures
- [Cycle](cycle.md): defines the recurring periods at which a plan is redone
