<a id="rules"></a>

# Rules

<a id="module-horai.rules.budgets"></a>

<a id="budgets"></a>

## Budgets

Time consumed and remaining work of an item.

The remaining work of an item is its budget less the time spent since that budget was set, and zero
once the budget is consumed. The budget was set at the start of the cycle that the item records, or
at the date of its last decision entry that renewed or reduced it. A consumed budget calls for a
checkpoint decision, and the tasks of the item leave the candidates of the selection until then.

An item carried into a new cycle keeps its budget until a decision entry renews or reduces it. The
item counts as carried when time was spent on it before its cycle started, and no such decision is
dated on or after the last of that time. Its budget then counts from its last earlier decision, or
else from the first time spent on it, so that the time of the earlier cycle is not forgotten.

<a id="horai.rules.budgets.BudgetStatus"></a>

### *class* horai.rules.budgets.BudgetStatus(consumed, since, remaining, exhausted, undefined=None, carried=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The time consumed and the remaining work of one item.

<a id="horai.rules.budgets.BudgetStatus.consumed"></a>

#### consumed *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

Time spent on the item and on its tasks, over its whole life.

<a id="horai.rules.budgets.BudgetStatus.since"></a>

#### since *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Date at which the budget in force was set, or None when no date is known.

<a id="horai.rules.budgets.BudgetStatus.remaining"></a>

#### remaining *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Budget less the time spent since since, floored at zero; None without a budget.

<a id="horai.rules.budgets.BudgetStatus.exhausted"></a>

#### exhausted *: [bool](https://docs.python.org/3/builtins/functions.html#bool)*

Whether the budget in force is consumed, which calls for a checkpoint decision.

<a id="horai.rules.budgets.BudgetStatus.undefined"></a>

#### undefined *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

Reason for which the status cannot be computed, such as an excluded cycle.

<a id="horai.rules.budgets.BudgetStatus.carried"></a>

#### carried *: [bool](https://docs.python.org/3/builtins/functions.html#bool)* *= False*

Whether the item was carried into its cycle without a decision entry on its budget.

<a id="horai.rules.budgets.budget_status"></a>

### horai.rules.budgets.budget_status(plan, item, work)

Compute the time consumed and the remaining work of item from the spans of work.

<a id="module-horai.rules.calendar"></a>

<a id="calendar"></a>

## Calendar

The calendar of a date: the typical day of its weekday, changed by the departures of the date.

The typical week states, for each weekday, the blocks and the recurring appointments; a request
window is a block of a stream triggered by arrival. The calendar of dates may change one date: it
replaces its blocks, removes or adds single blocks, cancels or moves a recurring appointment, or
adds an appointment of that date only. A range of absence makes each of its dates unavailable.
Departures are recorded as soon as they are known, for any date.

<a id="horai.rules.calendar.Entry"></a>

### *class* horai.rules.calendar.Entry(start, length, kind, stream=None, appointment=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

One entry of the calendar of a date: a block or an appointment.

<a id="horai.rules.calendar.Entry.start"></a>

#### start *: [time](https://docs.python.org/3/library/datetime.html#datetime.time)*

<a id="horai.rules.calendar.Entry.length"></a>

#### length *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

<a id="horai.rules.calendar.Entry.kind"></a>

#### kind *: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal)['block', 'appointment']*

<a id="horai.rules.calendar.Entry.stream"></a>

#### stream *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.rules.calendar.Entry.appointment"></a>

#### appointment *: [Appointment](domain.md#horai.domain.records.Appointment) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.rules.calendar.CalendarDay"></a>

### *class* horai.rules.calendar.CalendarDay(day, entries=(), unavailable=False, reason=None, spans=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The calendar of one date, in the order of the hours, with its available spans in minutes.

<a id="horai.rules.calendar.CalendarDay.day"></a>

#### day *: [date](https://docs.python.org/3/library/datetime.html#datetime.date)*

<a id="horai.rules.calendar.CalendarDay.entries"></a>

#### entries *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Entry](#horai.rules.calendar.Entry), ...]* *= ()*

<a id="horai.rules.calendar.CalendarDay.unavailable"></a>

#### unavailable *: [bool](https://docs.python.org/3/builtins/functions.html#bool)* *= False*

<a id="horai.rules.calendar.CalendarDay.reason"></a>

#### reason *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.rules.calendar.CalendarDay.spans"></a>

#### spans *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[int](https://docs.python.org/3/builtins/functions.html#int), [int](https://docs.python.org/3/builtins/functions.html#int)], ...]* *= ()*

<a id="horai.rules.calendar.CalendarDay.blocks"></a>

#### blocks()

Return the blocks of the date.

<a id="horai.rules.calendar.absence_on"></a>

### horai.rules.calendar.absence_on(plan, day)

Return the absence that covers day, or None.

<a id="horai.rules.calendar.calendar_day"></a>

### horai.rules.calendar.calendar_day(plan, day)

Return the calendar of day.

### Examples

```pycon
>>> calendar_day(Plan(), date(2026, 11, 16)).entries
()
```

<a id="horai.rules.calendar.week_calendar"></a>

### horai.rules.calendar.week_calendar(plan, starts_on)

Return the calendar of the seven dates of the week that starts on starts_on.

<a id="module-horai.rules.calendar_checks"></a>

<a id="calendar-checks"></a>

## Calendar Checks

The checks of the calendar: the typical week, and the departures recorded for single dates.

The typical week is checked against the allocation of the profile. The current week, which runs
from the last weekly review held, is checked for what exists only in that week: the placement of
its unplaced appointments, and the blocks that hold the preparation of its appointments.

<a id="horai.rules.calendar_checks.dates_path"></a>

### horai.rules.calendar_checks.dates_path(day)

Return the path of the file of the calendar of dates that holds the month of day.

<a id="horai.rules.calendar_checks.appointment_ids"></a>

### horai.rules.calendar_checks.appointment_ids(plan)

Return the identifiers of the appointments: a recurring one once, a dated one as stated.

A recurring appointment held on several weekdays keeps one identifier across them.

<a id="horai.rules.calendar_checks.check_calendar"></a>

### horai.rules.calendar_checks.check_calendar(plan, day)

Run every check of the calendar, as it stands on day.

<a id="horai.rules.calendar_checks.plannable_hours"></a>

### horai.rules.calendar_checks.plannable_hours(plan)

Return the hours of a typical week left to the shares, or None without stated spans.

The available spans, less the mean weekly time of the recurring and the unplaced appointments,
less the reserves per
week and per day. A reserve per event depends on the preparation tasks of a week, and a reserve
per cycle on the length of a cycle, so neither is removed from a typical week.

<a id="horai.rules.calendar_checks.check_allocation"></a>

### horai.rules.calendar_checks.check_allocation(plan)

The blocks of the typical week give each stream the time that its allocation states.

A share is compared with the hours of the stream over the plannable hours, a reserve per week
or per day with the hours of the stream; the reserve of a stream triggered by arrival is held by
its blocks, the request windows. An exact amount is met within allocation_tolerance of the
plannable hours. A reserve per event or per cycle is not compared.

<a id="module-horai.rules.checks"></a>

<a id="checks"></a>

## Checks

The checks across records, which the schemas of single files cannot express.

Each check returns the issues that it finds. A reference to a record excluded as invalid is
reported as excluded rather than missing, since its file exists but could not be read.

<a id="horai.rules.checks.check_identifiers"></a>

### horai.rules.checks.check_identifiers(plan)

An identifier names one record or one task in the whole plan.

<a id="horai.rules.checks.check_profile"></a>

### horai.rules.checks.check_profile(plan)

The events of a reserve name appointments, and the shares fit in the plannable time.

<a id="horai.rules.checks.check_references"></a>

### horai.rules.checks.check_references(plan)

Every reference names an existing record.

<a id="horai.rules.checks.check_marks"></a>

### horai.rules.checks.check_marks(plan)

At most one record bears the non-negotiable mark, and each day bears its permitted marks.

A mark left on a closed item or a completed task is ignored by the selection, and reported.

<a id="horai.rules.checks.check_selection"></a>

### horai.rules.checks.check_selection(plan, day)

A selected item states its budget and, when worth is ordinal, its rank.

An item carried into the cycle needs a decision entry that renews or reduces its budget.

<a id="horai.rules.checks.check_task_life"></a>

### horai.rules.checks.check_task_life(plan)

The dates of a task follow its life, and a loose task serves records that exist.

A task is created, then started, then completed or cancelled; a recurring task may be completed
many times, so only its first start is compared. A started later than the first session of
work on the task is reported, since the clock shows an earlier start.

<a id="horai.rules.checks.check_requests"></a>

### horai.rules.checks.check_requests(plan)

The dates of a request follow its exchange, and a delegated task closes on its review.

A request is sent, then received, then accepted by its review; a task whose review states a
test is completed only once the review accepted the output.

<a id="horai.rules.checks.check_recurrences"></a>

### horai.rules.checks.check_recurrences(plan)

A recurring task names a default rule, a rule of the profile, or a period.

<a id="horai.rules.checks.check_committed_streams"></a>

### horai.rules.checks.check_committed_streams(plan, day)

A stream that holds committed work states how it receives its time.

The committed work is an open item selected for the current cycle, or a task in the state
week; without an allocation, its stream receives no block and no capacity.

<a id="horai.rules.checks.check_reviews"></a>

### horai.rules.checks.check_reviews(plan, day)

The last weekly review is at most seven days old, so that the week of commitment is current.

A week of commitment lasts until the next review, so a missed review leaves the tasks of an old
week committed.

<a id="horai.rules.checks.check_estimates"></a>

### horai.rules.checks.check_estimates(plan)

Three durations estimate a routine item, in increasing order.

Their PERT value is the budget of an item that states none; a stated budget prevails.

<a id="horai.rules.checks.check_clock"></a>

### horai.rules.checks.check_clock(plan)

A stop closes a running span.

<a id="horai.rules.checks.check_plan"></a>

### horai.rules.checks.check_plan(plan, day)

Run every check on the plan, as it stands on day.

<a id="module-horai.rules.selection"></a>

<a id="selection"></a>

## Selection

The selection rule: which task comes next.

The rule is stated in the kernel note on the selection of the next task (anchors
`^non-negotiable-key` and `^selection-rule`). The candidates are the open tasks in the state
`week` of the stream of the current block, which do not wait, whose milestone has no open
dependency and no consumed budget, and whose dependencies are done. The loose tasks of the stream,
which serve no milestone, are candidates as well. While an open item or an open task is marked
non-negotiable, the candidates are its own open tasks, whatever their stream; a mark left on a
closed item or task is ignored, and the check reports it. A task that answers a question is excluded
once the time spent on it reaches its budget, its time box, until the agent renews the budget or
closes the task. A task waits while its request is sent and
its response not received. In a request window, a block of a stream triggered by arrival, the tasks
of other streams whose request is not sent yet are candidates as well,
after the tasks of the stream of the window. Outside the hours of high energy, the tasks of high
complexity, by their own value or by that of their stream, follow all the others.

A loose task that is important and urgent precedes the milestones of its stream, and the other loose
tasks follow them. Among the milestones, the keys apply lexicographically, a question counting as a
milestone:

1. deadline, under the option of imposed deadlines;
2. hand-off to a party, under the option of external parties;
3. unblocking, under the option of the milestone graph;
4. worth: the rank set at the cycle planning.

Within a milestone, and among loose tasks, the quadrant, the importance and the level of risk order
the tasks. The result is a list of tiers: the candidates
that the keys do not separate share a tier, and the choice among them is left to the agent.

<a id="horai.rules.selection.Candidate"></a>

### *class* horai.rules.selection.Candidate(item, task)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A task that may be taken next, with its item, or None for a loose task.

<a id="horai.rules.selection.Candidate.item"></a>

#### item *: [Item](domain.md#horai.domain.records.Item) | [None](https://docs.python.org/3/builtins/constants.html#None)*

<a id="horai.rules.selection.Candidate.task"></a>

#### task *: [Task](domain.md#horai.domain.records.Task)*

<a id="horai.rules.selection.Selection"></a>

### *class* horai.rules.selection.Selection(tiers=<factory>, marked=None, marked_task=None, notes=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The result of the selection rule.

<a id="horai.rules.selection.Selection.tiers"></a>

#### tiers *: [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Candidate](#horai.rules.selection.Candidate)]]*

The candidates, from the first tier to the last; the candidates of one tier are tied.

<a id="horai.rules.selection.Selection.marked"></a>

#### marked *: [Item](domain.md#horai.domain.records.Item) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The item marked non-negotiable, whose tasks are the only candidates, or None.

<a id="horai.rules.selection.Selection.marked_task"></a>

#### marked_task *: [Task](domain.md#horai.domain.records.Task) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.rules.selection.Selection.notes"></a>

#### notes *: [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[str](https://docs.python.org/3/builtins/stdtypes.html#str)]*

Statements of what the rule excluded or could not compute.

<a id="horai.rules.selection.marked"></a>

### horai.rules.selection.marked(plan)

Return the open item marked non-negotiable, or the open marked task with its item.

The item of a loose task is None. A mark on a closed item, or on a completed task or a task of
a closed item, is ignored.

### Examples

```pycon
>>> marked(Plan())
(None, None)
```

<a id="horai.rules.selection.dependency_done"></a>

### horai.rules.selection.dependency_done(plan, target, day)

Whether the milestone, question or task target no longer holds back what depends on it.

An item counts as done once closed. A task counts as done once closed, or, when its request
delegates no review, once the response to its request is received. An unknown target is not
done, and the check reports it.

### Examples

```pycon
>>> dependency_done(Plan(), "unknown", date(2026, 11, 16))
False
```

<a id="horai.rules.selection.quadrant"></a>

### horai.rules.selection.quadrant(task, day)

Return the quadrant of a task within its parent: 0 important and urgent, 1 important,
2 urgent, 3 neither. A task is important at the levels highest and high, and urgent once its
scheduled date is reached.

### Examples

```pycon
>>> task = Task("a", "A", None, importance="high", scheduled=date(2026, 11, 1))
>>> quadrant(task, date(2026, 11, 2))
0
```

<a id="horai.rules.selection.complexity_of"></a>

### horai.rules.selection.complexity_of(plan, item, task)

Return the complexity of a task: its own, or else that of its stream.

<a id="horai.rules.selection.select"></a>

### horai.rules.selection.select(plan, day, stream, work, low_energy=False)

Apply the selection rule on day, for the stream of the current block.

* **Parameters:**
  * **plan** ([*Plan*](domain.md#horai.domain.records.Plan)) – The records of the plan.
  * **day** ([*datetime.date*](https://docs.python.org/3/library/datetime.html#datetime.date)) – The day of the selection, which fixes the current week and cycle.
  * **stream** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *|* *None*) – The stream of the current block; ignored while an item is marked non-negotiable.
  * **work** (*Sequence* *[*[*Span*](#horai.rules.time_spent.Span) *]*) – The spans of work, from which the consumed budgets are computed.
  * **low_energy** ([*bool*](https://docs.python.org/3/builtins/functions.html#bool)) – Whether the selection takes place outside the hours of high energy, which defers the tasks
    of high complexity.
* **Returns:**
  The candidates, in tiers.
* **Return type:**
  [Selection](#horai.rules.selection.Selection)

<a id="module-horai.rules.stages"></a>

<a id="stages"></a>

## Stages

The stages of a deliverable that its phase has reached, and the milestones that hold them.

A type of deliverable lists its stages, each with the phase from which it exists as a milestone;
a deliverable may list its own. The milestone of a stage is named `<deliverable>-<stage>`, and
names the stage in its field `stage`. It takes the predictability of the stage, or else that of
the type. The decision on the stages is recorded in the decision record on request windows and
stages.

<a id="horai.rules.stages.StageMilestone"></a>

### *class* horai.rules.stages.StageMilestone(name, deliverable, stage, predictability, stream)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A stage reached by its deliverable and held by no milestone yet.

<a id="horai.rules.stages.StageMilestone.name"></a>

#### name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The name of the milestone to create, `<deliverable>-<stage>`, which is its identifier.

<a id="horai.rules.stages.StageMilestone.deliverable"></a>

#### deliverable *: [Deliverable](domain.md#horai.domain.records.Deliverable)*

The deliverable of the stage.

<a id="horai.rules.stages.StageMilestone.stage"></a>

#### stage *: [Stage](domain.md#horai.domain.records.Stage)*

The stage.

<a id="horai.rules.stages.StageMilestone.predictability"></a>

#### predictability *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

The predictability of the stage, or else that of the type of the deliverable.

<a id="horai.rules.stages.StageMilestone.stream"></a>

#### stream *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

The stream shared by the other milestones of the deliverable, or None when they share none.

<a id="horai.rules.stages.stage_milestone_id"></a>

### horai.rules.stages.stage_milestone_id(deliverable, stage)

Return the name of the milestone of a stage.

### Examples

```pycon
>>> stage_milestone_id("ctx-geometry", "draft")
'ctx-geometry-draft'
```

<a id="horai.rules.stages.missing_stages"></a>

### horai.rules.stages.missing_stages(plan, deliverable=None)

Return the stages reached by the active deliverables and held by no milestone.

A stage is held by a milestone that names it in stage, or by a record, valid or excluded,
that bears the name of its milestone. With deliverable, only that deliverable is examined.

<a id="horai.rules.stages.check_stages"></a>

### horai.rules.stages.check_stages(plan)

A milestone that names a stage holds a stage of its deliverable, and bears its name.

<a id="module-horai.rules.state"></a>

<a id="state"></a>

## State

The commitment state of a task, computed from its parent and from the week of its commitment.

A week of commitment starts at a weekly review held, as the review log records it, and ends at the
next one. The rule is stated in the kernel note on commitment states (anchor `^state-rule`):

1. a task is in the state `week` when its `committed_week` is the date of the review that
   started the current week, or when it recurs;
2. otherwise, in the state `cycle` when its parent is selected for the current cycle;
3. otherwise, in the state `backlog`, which holds the loose tasks that no review has committed.

A recurring task holds the date of its last completion, and names its rule in recurs: a default
rule, `daily`, `weekly` or `cycle`, a rule named in the profile, or a period such as `P2W`
or `P2C`. A period counts days (D), weeks of commitment (W), months (M) or cycles (C). The task is
open again once that many periods have begun since its last completion: a period begins at each
date, at each weekly review held, on the first of each month, or at the start of each cycle.

<a id="horai.rules.state.current_cycle"></a>

### horai.rules.state.current_cycle(plan, day)

Return the cycle that contains day, or None.

<a id="horai.rules.state.current_week"></a>

### horai.rules.state.current_week(plan, day)

Return the date of the last weekly review held on or before day, or None.

### Examples

```pycon
>>> current_week(Plan(reviews=(date(2026, 11, 9), date(2026, 11, 17))), date(2026, 11, 16))
datetime.date(2026, 11, 9)
```

<a id="horai.rules.state.recurrence_rule"></a>

### horai.rules.state.recurrence_rule(plan, rule)

Return the number and the unit of the periods of a rule, or None for an unknown rule.

### Examples

```pycon
>>> recurrence_rule(Plan(), "cycle"), recurrence_rule(Plan(), "P3M")
((1, 'C'), (3, 'M'))
```

<a id="horai.rules.state.is_open_on"></a>

### horai.rules.state.is_open_on(plan, task, day)

Whether task is open on day; a recurring task reopens after the periods of its rule.

Before any review is held, a week begins on each Monday. A task whose rule is unknown stays
open, and the check reports the rule.

<a id="horai.rules.state.task_state"></a>

### horai.rules.state.task_state(plan, item, task, day)

Return the commitment state of task, held by item, on day.

A loose task and a task of the holding file have no parent, and their item is None; they are
in the backlog until a weekly review commits them.

<a id="module-horai.rules.time_spent"></a>

<a id="time-spent"></a>

## Time Spent

The time spent on each task, computed from the clock entries and stored nowhere.

A `start` opens a span on its task, which the next clock entry closes, whether a `stop` or the
`start` of another task. A span still open at the time of the computation runs until that time.
A span that crosses midnight is split between its days, in the time zone of its start.

<a id="horai.rules.time_spent.Span"></a>

### *class* horai.rules.time_spent.Span(task, start, end, running=False, recalled=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A period of work on one task, or on a parent for work without a task.

<a id="horai.rules.time_spent.Span.task"></a>

#### task *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.rules.time_spent.Span.start"></a>

#### start *: [datetime](https://docs.python.org/3/library/datetime.html#datetime.datetime)*

<a id="horai.rules.time_spent.Span.end"></a>

#### end *: [datetime](https://docs.python.org/3/library/datetime.html#datetime.datetime)*

<a id="horai.rules.time_spent.Span.running"></a>

#### running *: [bool](https://docs.python.org/3/builtins/functions.html#bool)* *= False*

<a id="horai.rules.time_spent.Span.recalled"></a>

#### recalled *: [bool](https://docs.python.org/3/builtins/functions.html#bool)* *= False*

<a id="horai.rules.time_spent.spans"></a>

### horai.rules.time_spent.spans(entries, now=None)

Pair the clock entries into spans of work.

* **Parameters:**
  * **entries** (*Iterable* *[*[*ClockEntry*](domain.md#horai.domain.records.ClockEntry) *]*) – The clock entries, in any order.
  * **now** (*datetime* *|* *None*) – End of a span still open; without it, an open span is left out.
* **Returns:**
  The spans, in order of start.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Span](#horai.rules.time_spent.Span)]

<a id="horai.rules.time_spent.time_by_task_and_day"></a>

### horai.rules.time_spent.time_by_task_and_day(work)

Sum the spans per task and per day.

<a id="horai.rules.time_spent.time_on"></a>

### horai.rules.time_spent.time_on(work, identifiers, since=None, until=None)

Sum the time spent on the tasks or parents in identifiers, from since to until.
