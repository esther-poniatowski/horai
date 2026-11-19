---
tags:
  - theory
index: "[Foundations](docs/kernel/foundations/_index.md)"
aliases:
  - Core and options
  - Minimal core
  - Overhead of the method
---
# Core and options

> [!QUESTION] Goal: which part of the method is always installed, which parts are turned on by a profile, and what does each part cost in attention?

The method risks becoming the sink that it corrects: a planning system that absorbs the time owed to the work. It is therefore installed as a minimal core, and each further part is an option with a stated cost, as the tenth [commitment](commitments.md#^c-core) requires.

## Core

The core holds what is needed to answer the control questions of classification, allocation, placement, commitment, ordering and termination for an agent with no modulator. ^core

| Element | Objects and rules |
| --- | --- |
| Separation of inventory and commitment | the states `backlog`, `round` and `week` by default, with a hidden backlog |
| Classification | the roles with their aims, the output class of each final output, and the activity and the task class of each task |
| Allocation by bucket | the shares of the outer side, the floors and ceilings of the inner side, and the reserves of the overhead and of the work without a final output |
| Placement | the appointments and the reserves of their preparations, removed from the plannable time, and the blocks |
| Results | work packages with their outputs and optional acceptance criteria, explorations with their questions, and question tasks |
| Termination | appetites for exploratory work, estimates for routine work, the time box of a question task, a checkpoint at any consumed budget, and the stop by default |
| Waits | the waits of each store of actions, with their expected responses and their dates; the requests that open them |
| Observation | the clock entries on tasks, from which the time spent is computed, the decision entries, and the deviation entries |
| Plannings | the season planning, the round planning, the week planning and the day planning, one for each default [cycle](../objects/cycle.md), each writing one entry in the log of plannings |

The categories that receive a floor remain open, as the decision on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md) states.

## Options

Each option adds objects, fields, a procedure and at most one metric. A profile turns it on when a [modulator](problem-class.md#^modulators) is present, or later, when a decision of the last round lacked the information that the option gives. ^options

| Option | Turned on when | Adds |
| --- | --- | --- |
| Tooling control | the agent builds its means | the [pull rule](../processes/tooling.md#^pull-rule), the tooling register, the [tooling request](../../procedures/tooling-request.md) |
| Graph of work packages | dependencies between work packages matter | the graph, the unblocking key of the selection rule |
| Calibration | a reference class has enough entries | estimates of ratios, the predictability by threshold |
| Reactive work | requests arrive with an expected time of response | the reserve that serves requests, the response modes of the parties, request windows, the [triage](../../procedures/request-triage.md), the request log |
| External parties | the work waits on parties | party records, latencies from the requests and their waits, the [external request](../../procedures/external-request.md) |
| Delegation | the agent hands its own work to members of its team or to parties | the [members](../objects/member.md) of the team, the relation `delegates` of a party, the review of each delegated output, the logged verification |
| Imposed deadlines | dates are fixed from outside | the [feasibility test](../processes/imposed-deadlines.md), buffers |
| Quantified valuation | worths can be stated in a unit | values, costs of delay, the stop by value |
| Availability model | the time is fragmented or variable | the distribution of capacity, slots shorter than a block |
| Modules | one kind of work needs a process of its own | the procedures of the module |

## Overhead

The core costs 85 minutes in a week that holds no planning of a longer cycle, as the sum $45 + 5 \times 5 + 5 \times 3$. The terms are the week planning, five day plannings and the [close of each day](../../procedures/day-planning.md#^close), which assigns the untracked spans of the day to tasks. When a week holds the planning of a cycle longer than the week, the cost of that week adds the duration of that planning. ^overhead

- **Options add their own time.** The feasibility test, the review of waits and the reading of buffers add about 10 to 20 minutes a week each when their option is on. A full configuration, such as the [consultant profile](../../profiles/consultant.md) as an example, reaches about 2.5 hours a week on average. The average spreads the round planning and the season planning over their periods, $60/6 + 120/12 = 20$ minutes a week, over the core of 85 minutes.
- **Work is not overhead.** The triage of a request is reactive work and is charged to the reserve that serves requests. The checkpoint of a work package is charged to the work package.
- **Tooling removes the rest.** The computation of the views, the metrics, the percentiles, the timestamps of requests and the feasibility test is done by `horai`, and not by hand.
- **The overhead is measured.** The plannings are the recurring loose tasks `day-planning`, `week-planning`, `round-planning` and `season-planning` of the [overhead](../../adr/stores-of-actions-and-task-life.md), and the typical week gives the overhead its blocks. The time of the plannings is clocked like any work.
- **The overhead is bounded by a reserve.** The overhead receives a reserve per week, bounded `at_most`, with the amount `PT1H25M` by default, as the decision on [buckets and capacity allocation](../../adr/buckets-and-capacity-allocation.md) states. This default is the cost of the core above, in a week that holds no planning of a longer cycle. A cycle longer than the week reserves the duration of its planning in the week that holds the planning, and that reserve belongs to the overhead, as the [placement](../objects/cycle.md#^placement) of a planning states. When a profile turns on options, the agent may raise the reserve, in its agent settings, by the time added by those options.
- **An overrun of the reserve is a deviation.** When the tasks of the overhead exceed its reserve over an iteration of the cycle that allocates on the outer side, the round by default, an option is turned off or a planning shortened.
