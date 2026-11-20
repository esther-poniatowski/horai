---
tags:
  - decision
status: accepted
created: 2026-11-14
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Bucket
  - Capacity allocation
  - Bound of a bucket
  - Loose tasks
---
# Buckets and capacity allocation

> [!QUESTION] Goal: how does a class of work receive its time, which records hold the tasks that serve no deliverable, and where do the parties and the energy of the agent sit?

The review of the first plan of the author exposed five defects. A share of the plannable week cannot state time whose amount others set, such as requests and the preparation of meetings. The worth of milestones was named by the field that carries it under one scale. Parties were free names, so a typo created a party. A finite group of loose tasks, such as the follow-up of a conference, had no parent. The energy hours, a stable property of the agent, sat in the typical week, which changes with the situation. A later review found that the stream, which received the time, mixed four attributes, as the decision on [roles, outputs and activities](roles-outputs-and-activities.md) states, and that its trigger repeated what the bound of its allocation states.

> [!WARNING] Partly replaced
> The decision on [dates, reviews and recurring tasks](dates-reviews-and-recurring-tasks.md) replaces the state `cycle` of a loose task.
> The decision on [allocation by target output and direction](allocation-by-target-output-and-direction.md) replaces the attachments of the two sides: the outer side attaches to the deliverables of a role or to types of asset, and the inner side to a direction.

## Decision

- **Bucket.** A **bucket** is a named amount of time. A bucket attaches to one of four objects:
  - on the **outer side**, a set of types of [final output](roles-outputs-and-activities.md), deliverable types or types of asset, such as articles and posters without slides, or tools. A task of a work package that names a deliverable or an asset inherits the type of that final output, and a task without a final output falls in the category **without final output**;
  - on the **inner side**, a set of tasks stated by a filter on their [task class](workstreams-and-direction.md), their activity and the type of output that they produce. Examples are maintenance, the activities *surveying* and *watching*, and the tasks that produce figures;
  - the [overhead](stores-of-actions-and-task-life.md);
  - no category, for the reserve that serves requests.
- **Capacity allocation.** The **capacity allocation** follows one mechanism:
  - shares on the buckets of the outer side;
  - floors and ceilings on the buckets of the inner side;
  - reserves, set aside before the shares are divided.

  The buckets of one side are disjoint, so that no hour counts twice on a side, and the check rejects two filters of the inner side that admit a common task. The shares of the outer side cover every category that holds a final output, whereas the buckets of the inner side need not cover every task. The hours of the category without final output are served only by a reserve, calibrated from the logged load as the reserve that serves requests is.
- **Maintenance and capability building.** A floor and a ceiling on a bucket of the inner side state a band, such as maintenance between 10 % and 20 % of the plannable time, as strategic buckets do.
- **Two policies.** The **allocation** policy states how much time each bucket receives, and is checked on the hours logged over the period of the bucket, wherever those hours were spent. The **distribution** policy states where, and in what grain, the time is placed in the blocks of the calendar. The two policies are independent: a bucket of maintenance bounded at 20 % may be served in one long block or in many short ones, and its hours count in the same way. The rules of the distribution policy follow.
- **Blocks by default.** Each block is labelled with one bucket of the outer side or with the overhead, or is general. A block lasts a half-day or a day. A block that carries a floor of the outer side is fixed.
- **Cover of a bucket.** The cover of a bucket is the hours logged for it in the period, plus the hours of its own dedicated blocks still ahead in the period, divided by its amount.
- **Selection inside a block.** In a block that serves several buckets:
  1. the buckets that have reached their ceiling are skipped;
  2. the tasks of a floor of the inner side whose cover is below 1 are offered first;
  3. otherwise, the bucket of the outer side with the lowest cover is served;
  4. the rank orders the tasks within that bucket;
  5. a started task runs to the end of its session.

  *Example.* A week gives 14 hours to articles and 4 to tools. Articles have logged 4 hours and hold two dedicated blocks of 4 hours ahead; tools have logged 3 hours and hold none. The cover of articles is (4 + 8) / 14 = 0.86, and that of tools 3 / 4 = 0.75, so a general block serves tools first, and the week ends at 14 and 4 hours. When no dedicated block remains ahead, the cover reduces to the share of the amount already logged.
- **Fallback.** Once the bucket of a dedicated block has logged its amount for the period, the rest of the block serves the bucket with the lowest cover among the buckets whose logged hours are still below their amounts.
- **Within a bucket.** During the hours of high energy, the complexity of a task orders the tasks within the bucket chosen by the cover, and does not override the cover. Between tasks of equal rank, the task of the work package served last in the block comes first, so that the agent switches less.
- **Floors of the inner side.** A floor of the inner side is protected by step 2 of the selection and by the check of the week planning; a block fixed for it is an option.
- **Pooled blocks of the inner side.** A block may serve one bucket of the inner side across the types of final output, such as one block of maintenance. Such blocks are an option, and their committed tasks count against the dedicated blocks of their types of final output.
- **Tolerance.** The parameter `allocation_tolerance` is the fraction of the plannable time by which the hours of a bucket bounded `exact` may depart from its amount. A week cannot hold whole sessions within that tolerance. The bounds below hold in the pooled blocks of a period, when every bucket keeps admitted tasks and none enters the pooled blocks above its amount. Let n be the number of buckets compared, M the longest session, A the amount of a bucket and ΣA the sum of the amounts.
  - A bucket ends at most M above its amount, unless its dedicated blocks alone exceed the amount.
  - A bucket ends at most (n − 1) · M · A / ΣA below its amount. A bucket of 70 % among three may thus end 1.4 sessions short.

  The surplus or the shortfall of a week is carried over to the next week, and a bucket bounded `exact` is checked over an iteration of the cycle that allocates on the outer side, the round by default.
- **Form of a bucket.** A bucket states four properties:
  - `mode`: `share`, a fraction of the plannable time, or `reserve`, a duration;
  - `bound`: `at_least`, `exact` or `at_most`;
  - `amount`: a fraction for a share, a duration for a reserve;
  - `per`: the key of a declared cycle, such as `day`, `week` or `round`, `week` when absent.

  The plannable time of a week is the available time, less the appointments, less the reserves. The shares divide that remainder. A reserve is any amount stated as a duration, whatever the category or the [overhead](stores-of-actions-and-task-life.md) that it serves. A reserve may be placed in a cool-down, the span at the end of the period of a cycle, as the decision on [cycles, horizons and operations](cycles-horizons-and-operations.md) states. The reserve that serves requests is a prior, which the logged load replaces. The check rejects an incoherent combination, such as a share stated as a duration.
- **Bound.** The bound has one meaning in every rule that reads it.
  - `at_least` is a floor: its amount holds against unrecorded departures, such as an overrun, and against every recorded adjustment until the last one.
  - `exact` fixes an amount: its amount holds against unrecorded departures, and yields to a recorded adjustment.
  - `at_most` is a ceiling: it bounds the hours of its bucket, and yields to a recorded adjustment.
- **Properties of a bucket.** The field `triggered_by` is retired. A bucket states no further property: the request windows, the protection of an amount and the borrowing under a deadline follow from its attachment and its bound.
- **Request windows.** The reserve that serves requests is placed in request windows between blocks, as the seventh commitment states.
- **Fixed hour of a block.** A block of the typical week may state `fixed`: it then keeps its hour when a week departs from the typical week, and a dated appointment that overlaps it is reported.
- **Room on a dated week.** On each dated week, the planned blocks leave room, jointly for the buckets of each side, for the amounts of the buckets bounded `at_least` or `exact`; a shortfall is reported, unless a recorded adjustment suspends a bucket. A general block of 3 hours does not give room to two buckets that each lack 2 hours.
- **Borrowing under a deadline.** An imposed deadline may take time, as a recorded adjustment, from a bucket bounded `exact` or `at_most` at the second adjustment, and from a bucket bounded `at_least` only at the last. A deadline never takes the time of the reserve that serves requests or of the overhead.
- **Preparation of an appointment.** An appointment may state the type of the deliverable expected for it, such as slides or a report, and the duration of its preparation, independent of the length of the appointment.
  - The charge and the reserve of a preparation follow the decision on the [fit of work to capacity](fit-of-work-to-capacity.md).
  - The week planning fills the duration of preparation by default from the allocation, and the agent may adjust it; the check reports a duration that departs from the default.
- **Worth.** The settings state `worth: {scale}`, where `scale` is `ordinal` or `cardinal`. A cardinal worth also states its `unit` and its `worth_per_hour`. Under an ordinal worth, the field `rank` of an item carries the order.
- **Parties.** A file `parties.yml` declares each party with an identifier and a name. A field `party` or `accountable_to` names a declared party by its identifier, or an occasional party by a mapping `{name: ...}`. An undeclared identifier is an error.
- **Loose tasks.** A loose task names its parent as the decision on [stores of actions and the life of a task](stores-of-actions-and-task-life.md) states. A folder keeps its loose tasks in its store of actions, beside the files that they touch. Captured work without a parent stays in the inbox until the week planning, as the decision on the [ratified ontology](ratified-ontology.md) states.
- **Finite work outside a deliverable.** A work package that names no parent, such as the follow-up of a conference, closes by its acceptance criteria, or by the closure of its tasks when it states none.
- **Order of loose tasks.** Within a block, a loose task that is important and urgent precedes the work packages of the block. The other loose tasks follow the ranked work packages, in the order of their quadrant and of their importance.
- **Planning.** The planning rituals are tasks of the overhead, whose reserve per week, at most `PT1H25M` by default, replaces the parameter `overhead_budget`. A cycle longer than the week reserves the duration of its planning in the week that holds the planning. That reserve belongs to the overhead, as the decision on [cycles, horizons and operations](cycles-horizons-and-operations.md) states. The typical week gives the overhead its blocks.
- **Energy.** The settings state the hours of high energy, `energy: {high}`, for every day or per weekday. The complexity of a block is computed from the complexity of its committed tasks, weighted by their budgets. The distribution policy places the blocks of high complexity in the hours of high energy, and within any block, the selection offers the tasks of high complexity first during those hours.

## Constraints that decide the formats

- **A share fits only time that the agent divides.** Time whose amount a party sets, or that one event calls for, is a duration.
- **How much and when are separate questions.** Planning in operations separates aggregate planning, which sets the capacity of each class of work, from scheduling, which places the work in time. A lower bound without a place in the calendar may still lose its time when the work is chosen, as the decision on [day theming](day-theming.md) argues for the floors, so the distribution policy states how each bucket is protected.
- **A property is stated once.** A property that follows from the attachment or the bound of a bucket is not stated beside them.
- **Energy is a property of the agent, not of the typical week.** The place of the energy among the settings remains open, as the decision on [settings, profiles and records](settings-and-profiles.md) states.

## Options weighed

- **A share or a duration for each bound.** Rejected: a share then has no defined base once hours are reserved; the order of computation fixes it.
- **`ordering` as the name of the worth.** Rejected: under the cardinal scale, the amounts also decide the checkpoints, which the name hides.
- **A stream as the unit of allocation, with a trigger.** Rejected: the stream mixed four attributes, and no reference allocates capacity without a rule of classification.
- **Buckets bound to the blocks that bear their label.** Rejected by the author: the time of a bucket may be placed in bulk or in fragments, and in blocks of another label, without changing the amount that it receives.
- **Two procedures of allocation, switched by the agent.** One procedure set the shares on the lines of work and labelled the blocks by line. The other set the shares on the kinds of act, labelled the blocks by act, and fitted the budgets of a cycle only in total. Rejected for the single mechanism of two sides: the two procedures differ in the scope of the rank, the rule of predecessors and the fit of the cycle, no reference offers such a switch, and the two sides express both procedures.
- **Shares on the activity side.** Rejected: a work package has one budget and one parent, so the budgets of a cycle add up per type of final output. Moreover, the methods that set budgets read the end of the work rather than the act.
- **The categories of the task class as sets of activities.** Rejected: fixing the script of an article is production, and fixing a library is maintenance.
- **A bucket on an intermediate type on the outer side.** Rejected: the figures of an article count under the articles, so a bucket on figures belongs to the inner side.
- **The own output of a loose task without a parent as its final output.** Rejected: an outer bucket on messages would count only the loose messages, and every type that a loose task may produce would become a category of the outer side.
- **Shares on aims beside the budgets and the cap on active deliverables.** Rejected: such shares divide the same hours a third time, and are checked only after the hours are spent.
- **The trigger as a preset of the properties of a bucket.** Rejected by the author for explicit properties.
- **Stated properties of a bucket: held by request windows, fixed in position, borrowable under a deadline.** Rejected: each property repeats the attachment or the bound, and admits contradictory records, such as a floor that a deadline may borrow. The references attach a fixed hour to a placement of time, as Graham, Newport and the SRE book do, and protect an allocation by a policy of the method, as Kanban, Shape Up and Cooper do.
- **The bound `exact` as a minimum in every rule.** Rejected: the references revise an allocation of a fixed amount by a recorded decision, as SAFe at each boundary of a program increment and Cooper by a decision of management do, whereas a floor yields only last.
- **A new kind of record for finite loose work.** Rejected: a work package without a deliverable holds it with no new kind.
- **Loose tasks always after the work packages.** Rejected: an urgent and important loose task would need the non-negotiable mark to pass.

## Consequences

- This decision, amended in place, replaces the allocation of a stream by the capacity allocation over buckets, the stream of a loose task, and the stream of planning by the overhead. It replaces points of other decisions, each naming it in a callout, among them:
  - the weekly share of preparation and the field `default_budget` of the decision on [appointments and stages](appointments-and-stages.md);
  - the energy in the typical week of the decision on the [typical week and the types of deliverable](typical-week-and-deliverable-types.md);
  - the names `worth: {by}`, `permanent-area` and the forms of allocation of the decision on [explicit names](explicit-names.md);
  - the standing parent of a folder of the decision on [distributed records](distributed-records.md).
- The schemas of the agent settings, the work package, the typical week and the parties follow.
- The decision on the [fit of work to capacity](fit-of-work-to-capacity.md) settles the fit of a round per bucket, the class of calibration and the reserve of a preparation, and the decision on [cumulative feasibility](cumulative-feasibility.md) settles the feasibility of deadlines per bucket.
- The decision on [cycles, horizons and operations](cycles-horizons-and-operations.md) amends this decision in place: the field `per` takes the key of a declared cycle, whose iteration bounds the amount, and a reserve may be placed in a cool-down.
- Three questions remain open:
  - the categories that receive a lower bound, and the check of the settings that replaces the minimums on knowledge and competence;
  - the stream of an appointment and the overrun, restated on buckets;
  - the amendments of the distribution policy proposed by the assessment of the buckets of the inner side:
    - the precedence of the floors of the inner side in step 2;
    - the cover limited to the committed hours of a bucket;
    - the count of the hours served from a reserve;
    - the length of a block;
    - one order of the keys within a bucket;
    - the cap of the carry-over;
    - a check of room across the two sides.
