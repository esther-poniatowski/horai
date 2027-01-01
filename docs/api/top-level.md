<a id="top-level"></a>

# Top-level

Package entry point and modules outside any subpackage.

<a id="horai"></a>

## horai

<a id="horai.info"></a>

### horai.info()

Format diagnostic information on package and platform.

<a id="module-horai.cli"></a>

<a id="command-line"></a>

## Command Line

Command-line interface of horai.

<a id="commands"></a>

### Commands

check : Validate the files of a plan and the references between its records.
list : List the open tasks of a plan under a filter.
capture : Append an entry to the inbox.
start : Mark the start of work on a task, or on a work package for work without a task.
stop : Mark the stop of work.
complete, drop, release, retire, pause, resume, acknowledge, delegate : Append one event.
report time : Report the time spent over a period.
info : Print diagnostic information.

This module holds the application, the options and the helpers that the commands share, the
commands check and info, and the option –version. The modules marks, events, capture
and reports hold the other commands, and register them on the application when this module
imports them, at its end.

The options `--root` and `--config` and the exit statuses follow the conventions of the command
line of the workspace: 0 on success, 1 when check finds an error, 2 for a wrong command line or
configuration, and for a write that a writer refuses.

Every command that reads a point in time takes its day from `--date` and its moment from
`--at`. A command that computes takes, without `--at`, the end of the day or the current moment
when that end is later; a command that records a mark or an event takes, without `--at`, the
current moment, and refuses `--date` alone.

<a id="module-horai.cli.marks"></a>

<a id="marks"></a>

### Marks

The commands start and stop, which mark the start and the stop of work in the clock log.

start names a task, or a work package for work without a task. When that record has no event
started, the command first appends started, with the day and the moment of the mark, to the
record; a later start writes the clock entry alone. A recurring task that its rule opened again
first receives the event reopened, dated on the day on which the rule opened it. The events are
written before the clock entry, so a refused entry leaves the events written, and the message says
so.

<a id="horai.cli.marks.cli_start"></a>

### horai.cli.marks.cli_start(task=<typer.models.ArgumentInfo object>, day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Mark the start of work on a task, or on a work package; the task under way stops.

<a id="horai.cli.marks.cli_stop"></a>

### horai.cli.marks.cli_stop(day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Mark the stop of work on the task under way.

<a id="module-horai.cli.events"></a>

<a id="events"></a>

### Events

The eight commands that append one event to a record: complete, drop, release, retire,
pause, resume, acknowledge and delegate.

Each command is named by the verb of its event, and appends {event, on} with the day, and at
only when –at is given; no event states by, since an event without by has the user as its
actor. The record named by the key of the command is its output, so the command writes it without a
confirmation. One function, record_event, carries every command, and the table APPLIES states
the records to which each command applies:

- complete and drop apply to a task, a work package, a one-shot deliverable and an endeavor
  record, and refuse a standing output;
- release and retire apply to a standing output, a standing deliverable or an asset;
- pause and resume apply to every record that can be paused;
- acknowledge and delegate apply to a task.

A command refuses any other record with the names of the commands that apply to it. drop requires
a reason on a work package and on a record of output, and accepts one on a task; retire requires
a reason; acknowledge requires the acknowledgement, and delegate the performer. complete
refuses a task whose review has not accepted its output. A command refuses a record that is
completed, dropped or retired, except resume, which the schemas admit after every event. A
recurring task that its rule opened again first receives the event reopened, dated on the day on
which the rule opened it.

<a id="horai.cli.events.Kind"></a>

### *class* horai.cli.events.Kind

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

The kind of a record that receives events, by the events that its schema admits.

<a id="horai.cli.events.Kind.TASK"></a>

#### TASK *= 'task'*

<a id="horai.cli.events.Kind.WORK_PACKAGE"></a>

#### WORK_PACKAGE *= 'work package'*

<a id="horai.cli.events.Kind.ONE_SHOT_DELIVERABLE"></a>

#### ONE_SHOT_DELIVERABLE *= 'one-shot deliverable'*

<a id="horai.cli.events.Kind.STANDING_DELIVERABLE"></a>

#### STANDING_DELIVERABLE *= 'standing deliverable'*

<a id="horai.cli.events.Kind.ASSET"></a>

#### ASSET *= 'asset'*

<a id="horai.cli.events.Kind.ENDEAVOR"></a>

#### ENDEAVOR *= 'endeavor record'*

<a id="horai.cli.events.kind_of"></a>

### horai.cli.events.kind_of(named)

Return the kind of a record of the plan, or None for a record that receives no event of a
command: a wait, a task of the archive, which keeps its tasks unchanged, and an intermediate
output, which has no record.

<a id="horai.cli.events.APPLIES"></a>

### horai.cli.events.APPLIES *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[EventName](tracking.md#horai.tracking.records.events.EventName), [frozenset](https://docs.python.org/3/builtins/stdtypes.html#frozenset)[[Kind](#horai.cli.events.Kind)]]* *= mappingproxy({<EventName.COMPLETED: 'completed'>: frozenset({<Kind.ENDEAVOR: 'endeavor record'>, <Kind.TASK: 'task'>, <Kind.ONE_SHOT_DELIVERABLE: 'one-shot deliverable'>, <Kind.WORK_PACKAGE: 'work package'>}), <EventName.DROPPED: 'dropped'>: frozenset({<Kind.ENDEAVOR: 'endeavor record'>, <Kind.TASK: 'task'>, <Kind.ONE_SHOT_DELIVERABLE: 'one-shot deliverable'>, <Kind.WORK_PACKAGE: 'work package'>}), <EventName.RELEASED: 'released'>: frozenset({<Kind.ASSET: 'asset'>, <Kind.STANDING_DELIVERABLE: 'standing deliverable'>}), <EventName.RETIRED: 'retired'>: frozenset({<Kind.ASSET: 'asset'>, <Kind.STANDING_DELIVERABLE: 'standing deliverable'>}), <EventName.PAUSED: 'paused'>: frozenset({<Kind.ENDEAVOR: 'endeavor record'>, <Kind.TASK: 'task'>, <Kind.ASSET: 'asset'>, <Kind.ONE_SHOT_DELIVERABLE: 'one-shot deliverable'>, <Kind.WORK_PACKAGE: 'work package'>, <Kind.STANDING_DELIVERABLE: 'standing deliverable'>}), <EventName.RESUMED: 'resumed'>: frozenset({<Kind.ENDEAVOR: 'endeavor record'>, <Kind.TASK: 'task'>, <Kind.ASSET: 'asset'>, <Kind.ONE_SHOT_DELIVERABLE: 'one-shot deliverable'>, <Kind.WORK_PACKAGE: 'work package'>, <Kind.STANDING_DELIVERABLE: 'standing deliverable'>}), <EventName.ACKNOWLEDGED: 'acknowledged'>: frozenset({<Kind.TASK: 'task'>}), <EventName.DELEGATED: 'delegated'>: frozenset({<Kind.TASK: 'task'>})})*

The kinds of record to which the command of each event applies.

<a id="horai.cli.events.COMMANDS"></a>

### horai.cli.events.COMMANDS *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[EventName](tracking.md#horai.tracking.records.events.EventName), [str](https://docs.python.org/3/builtins/stdtypes.html#str)]* *= mappingproxy({<EventName.COMPLETED: 'completed'>: 'complete', <EventName.DROPPED: 'dropped'>: 'drop', <EventName.RELEASED: 'released'>: 'release', <EventName.RETIRED: 'retired'>: 'retire', <EventName.PAUSED: 'paused'>: 'pause', <EventName.RESUMED: 'resumed'>: 'resume', <EventName.ACKNOWLEDGED: 'acknowledged'>: 'acknowledge', <EventName.DELEGATED: 'delegated'>: 'delegate'})*

The command of each event, named by its verb.

<a id="horai.cli.events.REASON_REQUIRED"></a>

### horai.cli.events.REASON_REQUIRED *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[EventName](tracking.md#horai.tracking.records.events.EventName), [frozenset](https://docs.python.org/3/builtins/stdtypes.html#frozenset)[[Kind](#horai.cli.events.Kind)]]* *= mappingproxy({<EventName.DROPPED: 'dropped'>: frozenset({<Kind.ENDEAVOR: 'endeavor record'>, <Kind.ONE_SHOT_DELIVERABLE: 'one-shot deliverable'>, <Kind.WORK_PACKAGE: 'work package'>}), <EventName.RETIRED: 'retired'>: frozenset({<Kind.ASSET: 'asset'>, <Kind.STANDING_DELIVERABLE: 'standing deliverable'>})})*

The kinds of record on which an event requires its reason, as their schemas state.

<a id="horai.cli.events.ENDED"></a>

### horai.cli.events.ENDED *= frozenset({EventName.COMPLETED, EventName.DROPPED, EventName.RETIRED})*

The statuses of a record on which a command writes no event, except resumed.

<a id="horai.cli.events.Written"></a>

### *class* horai.cli.events.Written(event, key, relative)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

An event that a command has written, as the command prints it.

<a id="horai.cli.events.Written.event"></a>

#### event *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The name of the event.

<a id="horai.cli.events.Written.key"></a>

#### key *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The key of the record.

<a id="horai.cli.events.Written.relative"></a>

#### relative *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The file of the record, relative to the root of the plan.

<a id="horai.cli.events.Written.suffixed"></a>

#### *static* suffixed(message, written)

Return the message of a refusal, followed by the events already written, if any.

### Examples

```pycon
>>> Written.suffixed("refused", [Written("started", "t", "plan/TODO.yml")])
'refused; already written: started t (plan/TODO.yml)'
```

<a id="horai.cli.events.write_event"></a>

### horai.cli.events.write_event(record, event, written)

Append event to the record, print the line of the write, and add it to written.

* **Raises:**
  **typer.Exit** – With status 2, when the writer refuses the write; the message names the events already
      written.

<a id="horai.cli.events.write_reopening"></a>

### horai.cli.events.write_reopening(record, day, written)

Append reopened to a recurring task of a store that its rule opened again by day, dated
on the day on which the rule opened it; write nothing for any other record.

<a id="horai.cli.events.EventFields"></a>

### *class* horai.cli.events.EventFields(reason=None, acknowledgement=None, performer=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The fields of an event that the options of a command give, beside its day and moment.

<a id="horai.cli.events.EventFields.reason"></a>

#### reason *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The justification, –reason.

<a id="horai.cli.events.EventFields.acknowledgement"></a>

#### acknowledgement *: [Acknowledgement](tracking.md#horai.tracking.records.events.Acknowledgement) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The acknowledgement of acknowledge, –as.

<a id="horai.cli.events.EventFields.performer"></a>

#### performer *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The key of the performer of delegate, –to.

<a id="horai.cli.events.record_event"></a>

### horai.cli.events.record_event(event, key, fields, day_text, at_text, root, config)

Append event to the record named key, the one function that carries the eight commands.

* **Raises:**
  **typer.Exit** – With status 2, for a wrong day or moment, a key that names no record or an excluded one, a
      record to which the command does not apply, a missing reason, a record that is completed,
      dropped or retired, a task whose review has not accepted its output, a performer that
      names no member and no party, and a write that the writer refuses.

<a id="horai.cli.events.cli_complete"></a>

### horai.cli.events.cli_complete(key=<typer.models.ArgumentInfo object>, day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Record the completion of a task, a work package, a one-shot deliverable or an endeavor.

<a id="horai.cli.events.cli_drop"></a>

### horai.cli.events.cli_drop(key=<typer.models.ArgumentInfo object>, reason=<typer.models.OptionInfo object>, day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Record that a task, a work package, a one-shot deliverable or an endeavor is dropped.

<a id="horai.cli.events.cli_release"></a>

### horai.cli.events.cli_release(key=<typer.models.ArgumentInfo object>, day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Record the release of a standing output, a standing deliverable or an asset.

<a id="horai.cli.events.cli_retire"></a>

### horai.cli.events.cli_retire(key=<typer.models.ArgumentInfo object>, reason=<typer.models.OptionInfo object>, day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Record the end of service of a standing output, a standing deliverable or an asset.

<a id="horai.cli.events.cli_pause"></a>

### horai.cli.events.cli_pause(key=<typer.models.ArgumentInfo object>, day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Set a task, a work package, an endeavor or a standing output aside until it is resumed.

<a id="horai.cli.events.cli_resume"></a>

### horai.cli.events.cli_resume(key=<typer.models.ArgumentInfo object>, day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

End the pause of a record, which returns to its work or to its maintenance.

<a id="horai.cli.events.cli_acknowledge"></a>

### horai.cli.events.cli_acknowledge(key=<typer.models.ArgumentInfo object>, acknowledgement=<typer.models.OptionInfo object>, day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Record that the user has processed a task by another author.

<a id="horai.cli.events.cli_delegate"></a>

### horai.cli.events.cli_delegate(key=<typer.models.ArgumentInfo object>, performer=<typer.models.OptionInfo object>, day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Transfer a task to another performer.

<a id="module-horai.cli.capture"></a>

<a id="capture"></a>

### Capture

The command capture, which appends one entry to the inbox of the central folder.

The words of the command form one line of text, joined by single spaces. The command writes the
inbox alone: the ideas file receives its entries at the week planning, which empties the inbox.

<a id="horai.cli.capture.cli_capture"></a>

### horai.cli.capture.cli_capture(words=<typer.models.ArgumentInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Append one line to the inbox, for work that arises during a block.

<a id="module-horai.cli.reports"></a>

<a id="reports"></a>

### Reports

The commands that print values of tracking: list and report time, each in text or in JSON.

Neither command writes a file: a recurring task that its rule opened again reads as reopened
until a writing command names it.

list gives the open tasks of the plan, a task whose status on the day is neither completed nor
dropped, under at least one filter, since a complete list would restore the competition among
tasks that the commitment removes. The filters combine, and –all replaces them:

- a folder, relative to the current folder, holds the file of the task;
- –due DATE: the deadline.due_by or the intended_by of the task falls on or before the date;
- –waiting: the task awaits a response, by the rule on the waiting.

The tasks of the archive are not listed. The lines follow the files, then, within a file, the tasks
of the work packages before the loose tasks, each in the order of the file.

report time sums the time spent over a period of days, both included, the week from Monday to
Sunday that holds the day of the command by default, per task, per parent, per output or per day.
The time of verification of a task whose request holds a review takes a column of its own. The
time that the grouping assigns to no row, and the unresolved time of the clock entries whose target
names no task and no work package, each take a line, and a last line gives the total.

<a id="horai.cli.reports.ListedTask"></a>

### *class* horai.cli.reports.ListedTask(key, status, action, file)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

One line of list: an open task with its status and its file.

<a id="horai.cli.reports.ListedTask.key"></a>

#### key *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The identifier of the task.

<a id="horai.cli.reports.ListedTask.status"></a>

#### status *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The status of the task on the day.

<a id="horai.cli.reports.ListedTask.action"></a>

#### action *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The action of the task, or its question.

<a id="horai.cli.reports.ListedTask.file"></a>

#### file *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The file of the task, relative to the root of the plan.

<a id="horai.cli.reports.cli_list"></a>

### horai.cli.reports.cli_list(folder=<typer.models.ArgumentInfo object>, due=<typer.models.OptionInfo object>, awaiting=<typer.models.OptionInfo object>, every=<typer.models.OptionInfo object>, day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, report=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

List the open tasks under a folder, due by a date or awaiting a response, or –all.

<a id="horai.cli.reports.Grouping"></a>

### *class* horai.cli.reports.Grouping

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

The groups of report time.

<a id="horai.cli.reports.Grouping.TASK"></a>

#### TASK *= 'task'*

<a id="horai.cli.reports.Grouping.PARENT"></a>

#### PARENT *= 'parent'*

<a id="horai.cli.reports.Grouping.OUTPUT"></a>

#### OUTPUT *= 'output'*

<a id="horai.cli.reports.Grouping.DAY"></a>

#### DAY *= 'day'*

<a id="horai.cli.reports.hours"></a>

### horai.cli.reports.hours(value)

Write a duration in hours and minutes, rounded to the minute.

### Examples

```pycon
>>> hours(timedelta(hours=2, minutes=5)), hours(timedelta(minutes=45)), hours(timedelta(0))
('2h05', '0h45', '0h00')
```

<a id="horai.cli.reports.TimeReport"></a>

### *class* horai.cli.reports.TimeReport(period, by, rows, none, unresolved, total)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The time spent over a period, grouped, with its remainders and its total.

<a id="horai.cli.reports.TimeReport.period"></a>

#### period *: [Period](tracking.md#horai.tracking.time_spent.Period)*

The days of the report, both included.

<a id="horai.cli.reports.TimeReport.by"></a>

#### by *: [Grouping](#horai.cli.reports.Grouping)*

The grouping of the rows.

<a id="horai.cli.reports.TimeReport.rows"></a>

#### rows *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta), [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta) | [None](https://docs.python.org/3/builtins/constants.html#None)], ...]*

its label, its time, and, per task, its time of verification or None.

* **Type:**
  Each row

<a id="horai.cli.reports.TimeReport.none"></a>

#### none *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

The resolved time that the grouping assigns to no row.

<a id="horai.cli.reports.TimeReport.unresolved"></a>

#### unresolved *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

The time of the clock entries whose target names no task and no work package.

<a id="horai.cli.reports.TimeReport.total"></a>

#### total *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

The time of every span over the period.

<a id="horai.cli.reports.time_report"></a>

### horai.cli.reports.time_report(time, period, by)

Group the time spent over period by by.

<a id="horai.cli.reports.cli_report_time"></a>

### horai.cli.reports.cli_report_time(first=<typer.models.OptionInfo object>, last=<typer.models.OptionInfo object>, by=<typer.models.OptionInfo object>, report=<typer.models.OptionInfo object>, day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Report the time spent over a period, per task, parent, output or day.
