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

The core rests on `tracking`, the part of the software that records the work and the time, as the decision on [tracking and planning](../../adr/tracking-and-planning.md) states. An agent may use `tracking` before it adopts the core. `tracking` also holds the deliverables, the assets and the endeavor records. Therefore, such an agent can name the parent of each task, and read the time spent per output.

| Element | Objects and rules |
| --- | --- |
| Separation of inventory and commitment | the states `backlog`, `round` and `week` by default, with a hidden backlog |
| Classification | the roles, with the types of deliverable that each role delivers and the types of asset that serve it, the optional aims on these types, the output class of each target output, and the activity, the effect and the workstream of each task |
| Allocation by bucket | the shares of the outer side on the deliverables of each role and on the types of asset, the floors and ceilings of the inner side on each effect, and the reserves of the overhead, of the urgent repairs and of the work without a target output |
| Placement | the appointments and the reserves of their preparations, removed from the plannable time, and the blocks |
| Results | the roadmaps of milestones of the [endeavors](../objects/milestone.md#^endeavor), one-shot deliverables and endeavor records, work packages for the next milestone, each with its output or its question and optional acceptance criteria, and question tasks |
| Termination | appetites for exploratory work, estimates for routine work, the time box of a question task, a checkpoint at any consumed budget, and the drop by default |
| Waits | the waits of each store of actions, with their expected responses and their dates; the requests that open them |
| Observation | the clock entries on tasks, from which the time spent is computed, the decision entries, and the deviation entries |
| Plannings | the season planning, the round planning, the week planning and the day planning, one for each default [cycle](../objects/cycle.md), each writing one entry in the log of plannings |

The floors of the inner side bound an effect, as the decision on [allocation by target output and effect](../../adr/allocation-by-target-output-and-effect.md) states. The floor on maintaining work has no default amount, since a floor suits only planned demand that exists, and each profile proposes its own value. The band of the inner side bounds the planned maintaining work, deferred fixes included. The urgent repairs draw on the reserve for repairs. That reserve belongs to the core, since every plan holds outputs that can fail.

## Options

Each option adds objects, fields, a procedure and at most one metric. A record may state a field of [`tracking`](../../adr/tracking-and-planning.md#^owners) without the option that reads it. The agent settings list the options turned on in their field `enabled_mechanisms`, as the decision on [aims, criteria and thresholds](../../adr/aims-criteria-and-thresholds.md) states. The agent turns an option on when a [modulator](problem-class.md#^modulators) is present, or later, when a decision of the last round lacked the information that the option gives. ^options

| Option | Turned on when | Adds |
| --- | --- | --- |
| Tooling control | the agent builds its means | the [pull rule](../processes/tooling.md#^pull-rule), the tooling register, the [tooling request](../../procedures/tooling-request.md) |
| Graph of work packages | dependencies between work packages matter | the graph, the unblocking key of the selection rule |
| Calibration | a reference class has enough entries | estimates of ratios, the predictability assigned by the dispersion of the ratios, against `variance_threshold` |
| Reactive work | requests arrive with an expected time of response | the reserve that serves requests, the response modes of the parties, request windows, the [triage](../../procedures/request-triage.md), the request log |
| External parties | the work waits on parties | party records, latencies from the requests and their waits, the [external request](../../procedures/external-request.md) |
| Delegation | the agent hands its own work to members of its team or to parties | the [members](../objects/member.md) of the team, the relation `delegates` of a party, the review of each delegated output, the logged verification |
| Imposed deadlines | dates are fixed from outside | the [feasibility test](../processes/imposed-deadlines.md), run by the operation *assess* at every planning that declares it, over its horizon, and buffers |
| Quantified valuation | worths can be stated in a unit | values, costs of delay, the drop by value |
| Availability model | the time is fragmented or variable | the distribution of capacity, slots shorter than a block |
| Modules | one kind of work needs a process of its own | the procedures of the module |

## Overhead

The core costs 85 minutes in a week that holds no planning of a longer cycle, as the sum $45 + 5 \times 5 + 5 \times 3$. The terms are the week planning, five day plannings and the [close of each day](../../procedures/day-planning.md#^close), which assigns the untracked spans of the day to tasks. When a week holds the planning of a cycle longer than the week, the cost of that week adds the duration of that planning. ^overhead

- **Options add their own time.** The feasibility test, the review of waits and the reading of buffers add about 10 to 20 minutes a week each when their option is on. A full configuration, such as the [consultant profile](../../profiles/consultant.md) as an example, reaches about 2.5 hours a week on average. The average spreads the round planning and the season planning over their periods, $60/6 + 120/12 = 20$ minutes a week, over the core of 85 minutes.
- **Work is not overhead.** The triage of a request is reactive work and is charged to the reserve that serves requests. The checkpoint of a work package is charged to the work package.
- **Tooling removes the rest.** The computation of the views, the metrics, the percentiles, the timestamps of requests and the feasibility test is done by `horai`, and not by the agent.
- **The overhead is measured.** The plannings are the recurring loose tasks `day-planning`, `week-planning`, `round-planning` and `season-planning` of the [overhead](../../adr/stores-of-actions-and-task-life.md), and the typical week gives the overhead its blocks. The time of the plannings is clocked like any work.
- **The overhead is bounded by a reserve.** The overhead receives the [reserve of the plannings](../processes/capacity-allocation.md#^planning-reserve). The default amount of that reserve is the cost of the core above, in a week that holds no planning of a longer cycle. When a profile turns on options, the agent may raise the reserve, in its agent settings, by the time added by those options.
- **An overrun of the reserve is a deviation.** When the tasks of the overhead exceed its reserve over an iteration of the cycle that allocates on the outer side, the round by default, an option is turned off or a planning shortened.
