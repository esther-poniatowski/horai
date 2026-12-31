<a id="tracking"></a>

# Tracking

<a id="module-horai.tracking"></a>

<a id="package"></a>

## Package

Tracking: the recorded work of a plan, its history, its awaited responses, its captured entries and
its time spent.

The part planning imports this part, and this part never imports planning.

<a id="module-horai.tracking.loader"></a>

<a id="loader"></a>

## Loader

Loading of the files of a plan into the records of tracking.

The loader reads the central folder at the places of the file layout, then finds every other file
of the central folder and of the roots of the configuration by its key \_schema. A file of a
format of tracking becomes its records. A file of a format of planning or of a retired format
draws a warning that names the file and its format, and is not read. Any other format of the owner
horai is an error, and its file is not read, so that a mistyped identifier never hides a record of
tracking. Outside the places of the central folder, a file is read only when its first key is
\_schema with a value of the owner horai; any other file is skipped.

A defect of one file excludes that file alone, and every defect is an issue that names its file.
A defect located in one entry of a keyed mapping, such as a task of a store or a party, excludes
that entry alone, and the other entries of the file load. When several records hold one key, every
holder is excluded, so that no key resolves to a holder chosen by the order of the files. The
families that a logical target can name, NAMED, share one space of keys, so that a task and a
wait of one key exclude each other; every other family holds its keys apart. The loader records the
key of every record that it excludes.
The loader records, for each record, the file that holds it and the identity of the repository of
that file. It keeps every logical target as written; the resolution of the targets comes later.

<a id="horai.tracking.loader.RECORD_SUFFIXES"></a>

### horai.tracking.loader.RECORD_SUFFIXES *= ('.yml', '.yaml')*

Suffixes of the files in which the records are sought.

<a id="horai.tracking.loader.CENTRAL_FILES"></a>

### horai.tracking.loader.CENTRAL_FILES *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [str](https://docs.python.org/3/builtins/stdtypes.html#str)]* *= mappingproxy({'settings/parties.yml': 'horai:parties@1', 'settings/team.yml': 'horai:team@1', 'capture/inbox.yml': 'horai:inbox@1', 'capture/ideas.yml': 'horai:ideas@1', 'capture/archive.yml': 'horai:archive@1'})*

The files of a fixed name of the central folder, each read under that name alone.

<a id="horai.tracking.loader.CENTRAL_FOLDERS"></a>

### horai.tracking.loader.CENTRAL_FOLDERS *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [str](https://docs.python.org/3/builtins/stdtypes.html#str)]* *= mappingproxy({'plan/deliverables': 'horai:deliverable@1', 'plan/assets': 'horai:asset@1', 'plan/endeavors': 'horai:endeavor@1', 'log/clock': 'horai:clock-log@1'})*

The folders of the central folder whose files hold one format each.

<a id="horai.tracking.loader.DISTRIBUTED"></a>

### horai.tracking.loader.DISTRIBUTED *= frozenset({'horai:actions@1', 'horai:asset@1', 'horai:deliverable@1', 'horai:endeavor@1'})*

The formats of the records of the hierarchy, which may lie in any folder under the roots.

<a id="horai.tracking.loader.Family"></a>

### *class* horai.tracking.loader.Family

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

The family of a record, which together with its key names the record in a plan.

<a id="horai.tracking.loader.Family.WORK_PACKAGE"></a>

#### WORK_PACKAGE *= 'work-package'*

<a id="horai.tracking.loader.Family.TASK"></a>

#### TASK *= 'task'*

A task of a work package or a loose task of a store.

<a id="horai.tracking.loader.Family.WAIT"></a>

#### WAIT *= 'wait'*

<a id="horai.tracking.loader.Family.ARCHIVED_TASK"></a>

#### ARCHIVED_TASK *= 'archived-task'*

<a id="horai.tracking.loader.Family.DELIVERABLE"></a>

#### DELIVERABLE *= 'deliverable'*

<a id="horai.tracking.loader.Family.ASSET"></a>

#### ASSET *= 'asset'*

<a id="horai.tracking.loader.Family.ENDEAVOR"></a>

#### ENDEAVOR *= 'endeavor'*

<a id="horai.tracking.loader.Family.PARTY"></a>

#### PARTY *= 'party'*

<a id="horai.tracking.loader.Family.MEMBER"></a>

#### MEMBER *= 'member'*

<a id="horai.tracking.loader.Family.INBOX"></a>

#### INBOX *= 'inbox'*

<a id="horai.tracking.loader.Family.IDEAS"></a>

#### IDEAS *= 'ideas'*

<a id="horai.tracking.loader.Family.CLOCK_LOG"></a>

#### CLOCK_LOG *= 'clock-log'*

A clock log, keyed by its month.

<a id="horai.tracking.loader.Family.INTERMEDIATE_OUTPUT"></a>

#### INTERMEDIATE_OUTPUT *= 'intermediate-output'*

An intermediate output, keyed by the id of the field creates of its producing task; it
has no record of its own.

<a id="horai.tracking.loader.NAMED"></a>

### horai.tracking.loader.NAMED *= frozenset({Family.ARCHIVED_TASK, Family.ASSET, Family.DELIVERABLE, Family.ENDEAVOR, Family.INTERMEDIATE_OUTPUT, Family.TASK, Family.WAIT, Family.WORK_PACKAGE})*

The families of tracking that a logical target can name, which share one space of keys, by the
rule on duplicate identifiers. The members, the parties and the milestones of a roadmap stay
outside, since a field names them through their map or their roadmap.

<a id="horai.tracking.loader.KEYED"></a>

### horai.tracking.loader.KEYED *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Family](#horai.tracking.loader.Family)]]* *= mappingproxy({'horai:actions@1': mappingproxy({'work_packages': <Family.WORK_PACKAGE: 'work-package'>, 'tasks': <Family.TASK: 'task'>, 'waits': <Family.WAIT: 'wait'>}), 'horai:archive@1': mappingproxy({'tasks': <Family.ARCHIVED_TASK: 'archived-task'>}), 'horai:parties@1': mappingproxy({'parties': <Family.PARTY: 'party'>}), 'horai:team@1': mappingproxy({'members': <Family.MEMBER: 'member'>})})*

The keyed mappings at the top of each format, each with the family of its entries, whose invalid
entries are excluded alone.

The tasks of a work package belong to the entry of their work package, so that a defect of one of
them excludes the whole work package.

<a id="horai.tracking.loader.Origin"></a>

### *class* horai.tracking.loader.Origin(path, repository)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Where a record lies: its file and the repository of that file.

<a id="horai.tracking.loader.Origin.path"></a>

#### path *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The file that holds the record, relative to the root of the plan, as an issue names it.

<a id="horai.tracking.loader.Origin.repository"></a>

#### repository *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

The identifier of the repository that holds the file, as anagraphe-read derives it; None
when that repository has no identity.

<a id="horai.tracking.loader.LoadedPlan"></a>

### *class* horai.tracking.loader.LoadedPlan(plan, origins, excluded=frozenset({}))

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The records of tracking of a plan, with the origin of each record.

The key of an origin is the family of the record and its key: the key of an entry of a store or
of the settings, the field id of a record of output, the id of the field creates of an
intermediate output, the month of a clock log, and the empty string for the inbox and the ideas
file.

<a id="horai.tracking.loader.LoadedPlan.plan"></a>

#### plan *: [Plan](#horai.tracking.records.plan.Plan)*

The records of the valid files.

<a id="horai.tracking.loader.LoadedPlan.origins"></a>

#### origins *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Family](#horai.tracking.loader.Family), [str](https://docs.python.org/3/builtins/stdtypes.html#str)], [Origin](#horai.tracking.loader.Origin)]*

The origin of each record of plan, and of each intermediate output that a task of plan
creates, which lies in the file of that task.

<a id="horai.tracking.loader.LoadedPlan.excluded"></a>

#### excluded *: [frozenset](https://docs.python.org/3/builtins/stdtypes.html#frozenset)[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Family](#horai.tracking.loader.Family), [str](https://docs.python.org/3/builtins/stdtypes.html#str)]]* *= frozenset({})*

an invalid entry, an entry or
a file whose value cannot be read, an invalid file of a known format whose records state their
keys, and every holder of a key or of a file name that several holders share, valid or not, and
the intermediate output of an excluded task. A reference to one of these keys designates an
excluded record, not a missing one, and no key of this set names a record of plan in its
family, nor an intermediate output of origins.

* **Type:**
  The family and the key of each record that the loader excluded

<a id="horai.tracking.loader.LoadedPlan.repository"></a>

#### repository(family, key='')

Return the identifier of the repository that holds a record, or None.

### Examples

```pycon
>>> loaded = LoadedPlan(Plan(), {(Family.WAIT, "w"): Origin("plan/TODO.yml", "vault")})
>>> loaded.repository(Family.WAIT, "w"), loaded.repository(Family.TASK, "w")
('vault', None)
```

<a id="horai.tracking.loader.formats_not_read"></a>

### horai.tracking.loader.formats_not_read()

Return the formats of planning and the retired formats, each with its group.

The list is the data file `formats-not-read.yml` of the package. Each format maps to
`planning` or to `retired`.

### Examples

```pycon
>>> formats_not_read()["horai:domain-profile@1"], formats_not_read()["horai:profile@1"]
('planning', 'retired')
```

<a id="horai.tracking.loader.load_plan"></a>

### horai.tracking.loader.load_plan(configuration, schemas)

Load the records of tracking from the central folder and from every root of a plan.

* **Parameters:**
  * **configuration** ([*Configuration*](io.md#horai.io.config.Configuration)) – The resolved configuration: the central folder, the roots with their exclusions, the
    global exclusions and the name of the stores of actions.
  * **schemas** ([*SchemaSet*](io.md#horai.io.schemas.SchemaSet)) – Validators of the formats.
* **Returns:**
  The records of the valid files, with the origin of each record and the keys of the
  excluded records, and the issues: a warning for each missing root and for each file of a
  format not read, an error for each file that cannot be read, that names an unknown format
  of horai or that fails its schema, and for each holder of a shared key.
* **Return type:**
  [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[LoadedPlan](#horai.tracking.loader.LoadedPlan), [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Issue](top-level.md#horai.issues.Issue)]]

<a id="module-horai.tracking.recurrence"></a>

<a id="recurrence"></a>

## Recurrence

Recurrence: the day on which the rule of a recurring task opens the task again.

A rule of recurrence is a period P<n>D, P<n>W or P<n>M, or a key: a default rule day,
week or round, or a named rule. The point of extension of recurrence is an input of data,
PeriodStarts, which gives for each key the sorted dates on which a period begins. The keys are the
units D, W and M of a period, the default rules and the named rules. The algorithm below is
the only reader of that input, and it reads no rule of planning:

- a period P<n>X opens the task once n starts of the series X follow its last completion;
- a key opens the task once one start of its series follows its last completion.

A start s is counted when last completion < s <= day, so that a period that begins on the day of
the completion does not open the task again. The task opens on the day of the counted start, which
the event reopened records. A rule whose key has no series is unresolved, and the task stays open.

The default, calendar_period_starts, gives the days under D and day, the calendar weeks, which
begin on Monday as in ISO 8601, under W and week, and the months, which begin on the first,
under M. It gives no series for round nor for a named rule. planning supplies fuller data: the
starts of the cycles, of their iterations and of the named rules, and the weeks of commitment in
place of the calendar weeks.

<a id="horai.tracking.recurrence.DAY_UNIT"></a>

### horai.tracking.recurrence.DAY_UNIT *= 'D'*

The unit of a period of days, and the key of the series of the days.

<a id="horai.tracking.recurrence.WEEK_UNIT"></a>

### horai.tracking.recurrence.WEEK_UNIT *= 'W'*

The unit of a period of weeks, and the key of the series of the weeks.

<a id="horai.tracking.recurrence.MONTH_UNIT"></a>

### horai.tracking.recurrence.MONTH_UNIT *= 'M'*

The unit of a period of months, and the key of the series of the months.

<a id="horai.tracking.recurrence.DEFAULT_RULES"></a>

### horai.tracking.recurrence.DEFAULT_RULES *= ('day', 'week', 'round')*

The default rules, each the key of a declared cycle.

<a id="horai.tracking.recurrence.PeriodStarts"></a>

### *class* horai.tracking.recurrence.PeriodStarts(series=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The input of recurrence: for each key, the dates on which a period begins.

The constructor sorts each series and removes its repeated dates, and keeps the series in a
read-only mapping.

### Examples

```pycon
>>> starts = PeriodStarts({"round": [date(2027, 1, 4), date(2026, 12, 7), date(2026, 12, 7)]})
>>> starts.of("round")
(datetime.date(2026, 12, 7), datetime.date(2027, 1, 4))
>>> starts.of("seminar") is None
True
```

<a id="horai.tracking.recurrence.PeriodStarts.series"></a>

#### series *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Iterable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[date](https://docs.python.org/3/library/datetime.html#datetime.date)]]*

The dates on which a period begins, for each unit of a period and each key of a rule.

<a id="horai.tracking.recurrence.PeriodStarts.of"></a>

#### of(key)

Return the sorted series of key, or None when the input gives no series for it.

<a id="horai.tracking.recurrence.PeriodStarts.resolves"></a>

#### resolves(rule)

Whether the input gives the series that the rule rule counts.

### Examples

```pycon
>>> calendar = calendar_period_starts(date(2026, 12, 1), date(2026, 12, 31))
>>> calendar.resolves("P2W"), calendar.resolves("week"), calendar.resolves("round")
(True, True, False)
```

<a id="horai.tracking.recurrence.rule_parts"></a>

### horai.tracking.recurrence.rule_parts(rule)

Return the number of starts that a rule counts and the key of the series that it reads.

A period P<n>X counts n starts of the series X; any other rule counts one start of the
series of its own key.

### Examples

```pycon
>>> rule_parts("P2W"), rule_parts("week"), rule_parts("seminar")
((2, 'W'), (1, 'week'), (1, 'seminar'))
```

<a id="horai.tracking.recurrence.calendar_period_starts"></a>

### horai.tracking.recurrence.calendar_period_starts(first, last)

Return the default series of recurrence over the days from first to last, both included.

The days form the series D and day, the Mondays the series W and week, and the first
days of the months the series M. A computation that reads several tasks builds the series
from the earliest last completion of these tasks to the day asked, so that every start that the
algorithm counts lies in the span.

### Examples

```pycon
>>> starts = calendar_period_starts(date(2026, 12, 27), date(2027, 1, 5))
>>> starts.of("W"), starts.of("M")
((datetime.date(2026, 12, 28), datetime.date(2027, 1, 4)), (datetime.date(2027, 1, 1),))
>>> len(starts.of("day")), sorted(starts.series)
(10, ['D', 'M', 'W', 'day', 'week'])
```

<a id="horai.tracking.recurrence.event_day"></a>

### horai.tracking.recurrence.event_day(event)

Return the day of an event: its on, else the day of its moment at in its own offset.

<a id="horai.tracking.recurrence.last_completion"></a>

### horai.tracking.recurrence.last_completion(events)

Return the latest day of the events completed that state a day, or None.

### Examples

```pycon
>>> events = [Event(event=EventName.COMPLETED, on=date(2026, 12, 21)),
...           Event(event=EventName.REOPENED, on=date(2026, 12, 28))]
>>> last_completion(events)
datetime.date(2026, 12, 21)
```

<a id="horai.tracking.recurrence.Opening"></a>

### *class* horai.tracking.recurrence.Opening

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

What the rule of a recurring task states on one day.

<a id="horai.tracking.recurrence.Opening.NOT_COMPLETED"></a>

#### NOT_COMPLETED *= 'not-completed'*

The task records no event completed, so it is open.

<a id="horai.tracking.recurrence.Opening.UNDATED"></a>

#### UNDATED *= 'undated'*

The task records events completed, none of which states a day, so no opening is
computed.

<a id="horai.tracking.recurrence.Opening.DROPPED"></a>

#### DROPPED *= 'dropped'*

The task records an event dropped, which ends it for good, so no opening is computed.

<a id="horai.tracking.recurrence.Opening.UNRESOLVED"></a>

#### UNRESOLVED *= 'unresolved'*

The input gives no series for the key of the rule, so the task stays open.

<a id="horai.tracking.recurrence.Opening.PENDING"></a>

#### PENDING *= 'pending'*

Fewer starts than the rule counts follow the last completion, up to the day asked.

<a id="horai.tracking.recurrence.Opening.REOPENED"></a>

#### REOPENED *= 'reopened'*

The rule has opened the task again, on the day opens_on.

<a id="horai.tracking.recurrence.Reopening"></a>

### *class* horai.tracking.recurrence.Reopening(rule, opening, completed_on=None, opens_on=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The answer of the rule of a recurring task on one day.

<a id="horai.tracking.recurrence.Reopening.rule"></a>

#### rule *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The rule of recurrence, as written.

<a id="horai.tracking.recurrence.Reopening.opening"></a>

#### opening *: [Opening](#horai.tracking.recurrence.Opening)*

What the rule states.

<a id="horai.tracking.recurrence.Reopening.completed_on"></a>

#### completed_on *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The day of the last completion; None when no event completed states a day.

<a id="horai.tracking.recurrence.Reopening.opens_on"></a>

#### opens_on *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For REOPENED, the day of the counted start on which the rule opened the task.

<a id="horai.tracking.recurrence.reopening"></a>

### horai.tracking.recurrence.reopening(task, starts, day)

Return what the rule of the recurring task task states on day.

* **Parameters:**
  * **task** ([*Task*](#horai.tracking.records.work.Task)) – A task that states recurs.
  * **starts** ([*PeriodStarts*](#horai.tracking.recurrence.PeriodStarts)) – The input of recurrence, whose series cover the days from the last completion of the task
    to day.
  * **day** ([*datetime.date*](https://docs.python.org/3/library/datetime.html#datetime.date)) – The day asked.
* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – If the task states no rule of recurrence.

### Examples

```pycon
>>> task = Task(key="t", recurs="week", events=(
...     Event(event=EventName.COMPLETED, on=date(2026, 12, 27)),))
>>> starts = calendar_period_starts(date(2026, 12, 27), date(2026, 12, 30))
>>> reopening(task, starts, date(2026, 12, 30)).opens_on
datetime.date(2026, 12, 28)
```

<a id="module-horai.tracking.resolution"></a>

<a id="resolution"></a>

## Resolution

Resolution of the logical targets: which record a target designates, by the rule on references.

The target {id} names a record of the repository that holds the citing file, and the target
{repository, id} names a record of the repository that it states. A record of the key in another
repository does not resolve the target. The identifiers form one space across the families that a
target can name, the families NAMED of the loader and the families of the records known beyond
tracking, so that a key designates one record of the plan at most.

The point of extension of named records is an input of data: the records known beyond those of
tracking, each a KnownRecord with its family, its key, its repository and the day of its
completion. The default knows the records of the loaded plan and adds none; planning adds its own
records, such as the appointments. The index applies the rule on duplicate identifiers to that input
as the loader applies it to the files: every holder of a key that several records hold is excluded.

A target resolves to one of three answers. It finds a record; or its key is excluded, as the key of
an invalid record or of a duplicate; or no record of its key lies in the repository that it names.
An intermediate output, which has no record of its own, resolves to the task that creates it.
Whether a field admits the family of the record found is a check of horai check.

<a id="horai.tracking.resolution.TrackedRecord"></a>

### horai.tracking.resolution.TrackedRecord *: [TypeAlias](https://docs.python.org/3/library/typing.html#typing.TypeAlias)* *= horai.tracking.records.work.Task | horai.tracking.records.work.WorkPackage | horai.tracking.records.work.Wait | horai.tracking.records.outputs.Deliverable | horai.tracking.records.outputs.Asset | horai.tracking.records.outputs.EndeavorRecord*

A record of tracking that a logical target can name.

<a id="horai.tracking.resolution.KnownRecord"></a>

### *class* horai.tracking.resolution.KnownRecord(family, key, repository, completed_on=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A record known beyond those of tracking, which planning supplies, such as an
appointment.

<a id="horai.tracking.resolution.KnownRecord.family"></a>

#### family *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The family of the record, as planning names it.

<a id="horai.tracking.resolution.KnownRecord.key"></a>

#### key *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The identifier of the record, unique in the plan.

<a id="horai.tracking.resolution.KnownRecord.repository"></a>

#### repository *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

The identifier of the repository that holds the record; None when it has no identity.

<a id="horai.tracking.resolution.KnownRecord.completed_on"></a>

#### completed_on *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The day on which the record was completed; None while it is not completed.

<a id="horai.tracking.resolution.Named"></a>

### *class* horai.tracking.resolution.Named(family, key, repository, record=None, completed_on=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A record that a logical target designates, with its family and its repository.

<a id="horai.tracking.resolution.Named.family"></a>

#### family *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

a Family of tracking, or a family of a known record.

* **Type:**
  The family of the record

<a id="horai.tracking.resolution.Named.key"></a>

#### key *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The identifier of the record.

<a id="horai.tracking.resolution.Named.repository"></a>

#### repository *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

The identifier of the repository that holds the record; None when it has no identity.

<a id="horai.tracking.resolution.Named.record"></a>

#### record *: [Task](#horai.tracking.records.work.Task) | [WorkPackage](#horai.tracking.records.work.WorkPackage) | [Wait](#horai.tracking.records.work.Wait) | [Deliverable](#horai.tracking.records.outputs.Deliverable) | [Asset](#horai.tracking.records.outputs.Asset) | [EndeavorRecord](#horai.tracking.records.outputs.EndeavorRecord) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The record of tracking; for an intermediate output, the task that creates it, whose
completion completes the output; None for a known record.

<a id="horai.tracking.resolution.Named.completed_on"></a>

#### completed_on *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For a known record, the day of its completion, as the input states it.

<a id="horai.tracking.resolution.Status"></a>

### *class* horai.tracking.resolution.Status

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

The answer of the resolution of a target.

<a id="horai.tracking.resolution.Status.FOUND"></a>

#### FOUND *= 'found'*

The target designates one record.

<a id="horai.tracking.resolution.Status.EXCLUDED"></a>

#### EXCLUDED *= 'excluded'*

an invalid record or a duplicate holds it.

* **Type:**
  The key of the target is excluded

<a id="horai.tracking.resolution.Status.MISSING"></a>

#### MISSING *= 'missing'*

No record of the key of the target lies in the repository that the target names.

<a id="horai.tracking.resolution.Resolution"></a>

### *class* horai.tracking.resolution.Resolution(target, repository, status, named=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The answer of the resolution of one logical target.

<a id="horai.tracking.resolution.Resolution.target"></a>

#### target *: Target*

The target as written.

<a id="horai.tracking.resolution.Resolution.repository"></a>

#### repository *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

the repository that it states, else
the repository of the citing file.

* **Type:**
  The repository in which the target names its record

<a id="horai.tracking.resolution.Resolution.status"></a>

#### status *: [Status](#horai.tracking.resolution.Status)*

Whether the target designates a record, an excluded key or no record.

<a id="horai.tracking.resolution.Resolution.named"></a>

#### named *: [Named](#horai.tracking.resolution.Named) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For FOUND, the record designated.

<a id="horai.tracking.resolution.NameIndex"></a>

### *class* horai.tracking.resolution.NameIndex(loaded, known=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The records that a logical target can name in a plan, each under its key.

* **Parameters:**
  * **loaded** ([*LoadedPlan*](#horai.tracking.loader.LoadedPlan)) – The loaded plan, whose origins give the repository of each record and whose excluded keys
    resolve to EXCLUDED.
  * **known** (*Iterable* *[*[*KnownRecord*](#horai.tracking.resolution.KnownRecord) *]*) – The records known beyond those of tracking; none by default.

### Examples

```pycon
>>> from horai.tracking.loader import Origin
>>> from horai.tracking.records.plan import Plan
>>> plan = Plan(waits={"reply": Wait(key="reply", expects="A reply")})
>>> loaded = LoadedPlan(plan, {(Family.WAIT, "reply"): Origin("plan/TODO.yml", "vault")})
>>> index = NameIndex(loaded, [KnownRecord("appointment", "lab-meeting", "vault")])
>>> index.resolve(Target(id="reply"), "vault").status
<Status.FOUND: 'found'>
>>> index.resolve(Target(id="reply"), "lab-notes").status
<Status.MISSING: 'missing'>
>>> index.resolve(Target(id="lab-meeting"), "vault").named.family
'appointment'
```

<a id="horai.tracking.resolution.NameIndex.shared"></a>

#### shared *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Named](#horai.tracking.resolution.Named), ...]]*

The keys that several records hold once the known records join those of tracking,
each with its holders; every holder is excluded.

<a id="horai.tracking.resolution.NameIndex.excluded"></a>

#### excluded *: [frozenset](https://docs.python.org/3/builtins/stdtypes.html#frozenset)[[str](https://docs.python.org/3/builtins/stdtypes.html#str)]*

those of the families NAMED that the loader
excluded, and those that several records hold.

* **Type:**
  The keys that resolve to EXCLUDED

<a id="horai.tracking.resolution.NameIndex.records"></a>

#### records *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Named](#horai.tracking.resolution.Named)]*

The record that each key designates, for the keys that are not excluded.

<a id="horai.tracking.resolution.NameIndex.resolve"></a>

#### resolve(target, repository)

Return the record that target designates, cited from a file of repository.

* **Parameters:**
  * **target** (*Target*) – The logical target as written.
  * **repository** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *|* *None*) – The identifier of the repository that holds the citing file; None when that repository
    has no identity, so that {id} names a record of a repository without identity.

<a id="horai.tracking.resolution.NameIndex.resolve_serves"></a>

#### resolve_serves(serves, repository)

Resolve the field serves of a task, of a work package or of an endeavor record.

The constant overhead is returned as it is, and an absent value gives None.

<a id="horai.tracking.resolution.NameIndex.resolve_dependencies"></a>

#### resolve_dependencies(depends_on, repository)

Resolve the target on of each entry of a field depends_on, in the order of the
entries.

<a id="module-horai.tracking.records"></a>

<a id="records"></a>

## Records

Typed records of tracking, built from files that their schemas have validated.

Each module holds one family of records. A record holds the fields that its file states and no
computed value; its group planning is carried as a read-only mapping that tracking never reads.

<a id="module-horai.tracking.records.actors"></a>

<a id="actors"></a>

### Actors

Actors named by the records: the parties that work outside the plan, and the members of its team.

A party is an entry of the file of the parties, a member an entry of the team file, each keyed by
the identifier that the records write. A reference to a party names a declared party by its
identifier, or an occasional party by its name.

<a id="horai.tracking.records.actors.PartyRef"></a>

### *class* horai.tracking.records.actors.PartyRef(\*, key=None, name=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A party named by a record: a declared party by its identifier, or an occasional one by its
name; exactly one of the two fields is set.

<a id="horai.tracking.records.actors.PartyRef.key"></a>

#### key *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The identifier of a declared party, as written.

<a id="horai.tracking.records.actors.PartyRef.name"></a>

#### name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The name of an occasional party, which the file of the parties does not declare.

<a id="horai.tracking.records.actors.PartyRef.from_data"></a>

#### *classmethod* from_data(data)

Build a reference from an identifier or from a mapping {name}.

### Examples

```pycon
>>> PartyRef.from_data("consortium").key
'consortium'
>>> PartyRef.from_data({"name": "Grant agency"}).name
'Grant agency'
```

<a id="horai.tracking.records.actors.party_ref_or_none"></a>

### horai.tracking.records.actors.party_ref_or_none(data)

Build an optional reference to a party.

<a id="horai.tracking.records.actors.Relation"></a>

### *class* horai.tracking.records.actors.Relation

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

What a party does for the agent or with its results.

<a id="horai.tracking.records.actors.Relation.SUPPLIES"></a>

#### SUPPLIES *= 'supplies'*

<a id="horai.tracking.records.actors.Relation.DELEGATES"></a>

#### DELEGATES *= 'delegates'*

<a id="horai.tracking.records.actors.Relation.CONSUMES"></a>

#### CONSUMES *= 'consumes'*

<a id="horai.tracking.records.actors.Relation.REVIEWS"></a>

#### REVIEWS *= 'reviews'*

<a id="horai.tracking.records.actors.Relation.IMPOSES"></a>

#### IMPOSES *= 'imposes'*

<a id="horai.tracking.records.actors.Relation.REQUESTS"></a>

#### REQUESTS *= 'requests'*

<a id="horai.tracking.records.actors.Party"></a>

### *class* horai.tracking.records.actors.Party(\*, key, name, kind=None, relations=(), planning=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A declared party, one entry of the mapping parties.

<a id="horai.tracking.records.actors.Party.key"></a>

#### key *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The identifier of the party, by which records name it.

<a id="horai.tracking.records.actors.Party.name"></a>

#### name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The name of the party.

<a id="horai.tracking.records.actors.Party.kind"></a>

#### kind *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The kind of the party, stored as written; planning checks it.

<a id="horai.tracking.records.actors.Party.relations"></a>

#### relations *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Relation](#horai.tracking.records.actors.Relation), ...]* *= ()*

The relations of the party, empty when the file states none.

<a id="horai.tracking.records.actors.Party.planning"></a>

#### planning *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Any](https://docs.python.org/3/library/typing.html#typing.Any)]*

The group planning of the party, carried untouched.

<a id="horai.tracking.records.actors.Party.from_data"></a>

#### *classmethod* from_data(key, data)

Build a party from its key and its validated entry.

### Examples

```pycon
>>> Party.from_data("journal-x", {"name": "Journal X", "relations": ["reviews"]}).relations
(<Relation.REVIEWS: 'reviews'>,)
```

<a id="horai.tracking.records.actors.Member"></a>

### *class* horai.tracking.records.actors.Member(\*, key, name, description=None, joined_at, left_at=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A member of the team, one entry of the mapping members.

<a id="horai.tracking.records.actors.Member.key"></a>

#### key *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The short name of the member, which the fields by and to of an event write.

<a id="horai.tracking.records.actors.Member.name"></a>

#### name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The name of the member.

<a id="horai.tracking.records.actors.Member.description"></a>

#### description *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

A statement of the work that the member serves.

<a id="horai.tracking.records.actors.Member.joined_at"></a>

#### joined_at *: [datetime](https://docs.python.org/3/library/datetime.html#datetime.datetime)*

The moment at which the member joined the team.

<a id="horai.tracking.records.actors.Member.left_at"></a>

#### left_at *: [datetime](https://docs.python.org/3/library/datetime.html#datetime.datetime) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The moment at which the member left the team; absent while the member is active.

<a id="horai.tracking.records.actors.Member.from_data"></a>

#### *classmethod* from_data(key, data)

Build a member from its key and its validated entry.

<a id="module-horai.tracking.records.captures"></a>

<a id="captures"></a>

### Captures

Captured entries: the inbox and the ideas file, each a list of lines of authored text.

An entry bears no field beyond its text, so each file is one record that holds its entries in
their order.

<a id="horai.tracking.records.captures.Inbox"></a>

### *class* horai.tracking.records.captures.Inbox(\*, entries=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The inbox: the work that arises during a block, one line each.

<a id="horai.tracking.records.captures.Inbox.entries"></a>

#### entries *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

The entries of the inbox, in their order.

<a id="horai.tracking.records.captures.Inbox.from_data"></a>

#### *classmethod* from_data(data)

Build the inbox from the validated content of its file.

### Examples

```pycon
>>> Inbox.from_data({"_schema": "horai:inbox@1", "entries": ["Answer the mail"]}).entries
('Answer the mail',)
```

<a id="horai.tracking.records.captures.Ideas"></a>

### *class* horai.tracking.records.captures.Ideas(\*, entries=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The ideas file: the possible deliverables, work packages and readings, one line each.

<a id="horai.tracking.records.captures.Ideas.entries"></a>

#### entries *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

The entries of the ideas file, in their order.

<a id="horai.tracking.records.captures.Ideas.from_data"></a>

#### *classmethod* from_data(data)

Build the ideas file from the validated content of its file.

<a id="module-horai.tracking.records.clock"></a>

<a id="clock"></a>

### Clock

Clock entries: the marks of the start and of the stop of work, one file per month.

The time spent is computed from these entries elsewhere, and stored nowhere.

<a id="horai.tracking.records.clock.ClockEvent"></a>

### *class* horai.tracking.records.clock.ClockEvent

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

The mark of a clock entry.

<a id="horai.tracking.records.clock.ClockEvent.START"></a>

#### START *= 'start'*

<a id="horai.tracking.records.clock.ClockEvent.STOP"></a>

#### STOP *= 'stop'*

<a id="horai.tracking.records.clock.ClockEntry"></a>

### *class* horai.tracking.records.clock.ClockEntry(\*, at, event, task=None, recalled=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

One mark of the start or of the stop of work.

<a id="horai.tracking.records.clock.ClockEntry.at"></a>

#### at *: [datetime](https://docs.python.org/3/library/datetime.html#datetime.datetime)*

The date and the hour of the mark, with the offset of its time zone.

<a id="horai.tracking.records.clock.ClockEntry.event"></a>

#### event *: [ClockEvent](#horai.tracking.records.clock.ClockEvent)*

Start when the work begins, stop when it ends.

<a id="horai.tracking.records.clock.ClockEntry.task"></a>

#### task *: Target | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For a start, the logical target of a task, or of a work package for work without a task.

<a id="horai.tracking.records.clock.ClockEntry.recalled"></a>

#### recalled *: [bool](https://docs.python.org/3/builtins/functions.html#bool) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The mark recalled as stated; None when the entry omits it.

<a id="horai.tracking.records.clock.ClockEntry.from_data"></a>

#### *classmethod* from_data(data)

Build a clock entry from one validated entry of a clock log.

### Examples

```pycon
>>> ClockEntry.from_data({"at": "2026-12-29T10:00+01:00", "event": "stop"}).event
<ClockEvent.STOP: 'stop'>
```

<a id="horai.tracking.records.clock.ClockLog"></a>

### *class* horai.tracking.records.clock.ClockLog(\*, month, entries=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The clock entries of one month, the content of one file of the clock log.

<a id="horai.tracking.records.clock.ClockLog.month"></a>

#### month *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The month of the entries, YYYY-MM, as written.

<a id="horai.tracking.records.clock.ClockLog.entries"></a>

#### entries *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[ClockEntry](#horai.tracking.records.clock.ClockEntry), ...]* *= ()*

The clock entries of the month, in their order.

<a id="horai.tracking.records.clock.ClockLog.from_data"></a>

#### *classmethod* from_data(data)

Build the clock log of a month from the validated content of its file.

<a id="module-horai.tracking.records.events"></a>

<a id="events"></a>

### Events

Events of a record: the history of its life and the decisions taken on it.

A task, a work package and a record of output each hold a list events, in their order. The status,
the author, the assignee and the acknowledgement of a record are computed from that list elsewhere;
an event holds only what its entry states. The performer to names the map of its key, member or
party, or is the user; the record link is a logical target.

<a id="horai.tracking.records.events.EventName"></a>

### *class* horai.tracking.records.events.EventName

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

The closed set of the names of an event, each the past participle of its verb.

<a id="horai.tracking.records.events.EventName.CREATED"></a>

#### CREATED *= 'created'*

<a id="horai.tracking.records.events.EventName.ACKNOWLEDGED"></a>

#### ACKNOWLEDGED *= 'acknowledged'*

<a id="horai.tracking.records.events.EventName.COMMITTED"></a>

#### COMMITTED *= 'committed'*

<a id="horai.tracking.records.events.EventName.STARTED"></a>

#### STARTED *= 'started'*

<a id="horai.tracking.records.events.EventName.DEFERRED"></a>

#### DEFERRED *= 'deferred'*

<a id="horai.tracking.records.events.EventName.DELEGATED"></a>

#### DELEGATED *= 'delegated'*

<a id="horai.tracking.records.events.EventName.PAUSED"></a>

#### PAUSED *= 'paused'*

<a id="horai.tracking.records.events.EventName.REDUCED"></a>

#### REDUCED *= 'reduced'*

<a id="horai.tracking.records.events.EventName.DROPPED"></a>

#### DROPPED *= 'dropped'*

<a id="horai.tracking.records.events.EventName.COMPLETED"></a>

#### COMPLETED *= 'completed'*

<a id="horai.tracking.records.events.EventName.REOPENED"></a>

#### REOPENED *= 'reopened'*

<a id="horai.tracking.records.events.EventName.RESUMED"></a>

#### RESUMED *= 'resumed'*

<a id="horai.tracking.records.events.EventName.RELEASED"></a>

#### RELEASED *= 'released'*

<a id="horai.tracking.records.events.EventName.RETIRED"></a>

#### RETIRED *= 'retired'*

<a id="horai.tracking.records.events.Acknowledgement"></a>

### *class* horai.tracking.records.events.Acknowledgement

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

The value with which the user acknowledges a task authored by another than the user.

<a id="horai.tracking.records.events.Acknowledgement.UNDERSTOOD"></a>

#### UNDERSTOOD *= 'understood'*

<a id="horai.tracking.records.events.Acknowledgement.NEEDS_CLARIFICATION"></a>

#### NEEDS_CLARIFICATION *= 'needs_clarification'*

<a id="horai.tracking.records.events.Performer"></a>

### *class* horai.tracking.records.events.Performer(\*, member=None, party=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The performer who receives a record by an event delegated: the user, a member of the team
or a party.

The fields take the keys of the written mapping, {member: <key>} or {party: <key>}, so at
most one of them is set; the written value user sets neither.

<a id="horai.tracking.records.events.Performer.member"></a>

#### member *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The key of the member in the team file, as written.

<a id="horai.tracking.records.events.Performer.party"></a>

#### party *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The key of the party in the file of the parties, as written.

<a id="horai.tracking.records.events.Performer.from_data"></a>

#### *classmethod* from_data(data)

Build a performer from the value user or from a mapping {member} or {party}.

### Examples

```pycon
>>> Performer.from_data({"member": "coder"})
Performer(member='coder', party=None)
>>> Performer.from_data("user").is_user
True
```

<a id="horai.tracking.records.events.Performer.is_user"></a>

#### *property* is_user *: [bool](https://docs.python.org/3/builtins/functions.html#bool)*

Whether the performer is the user, who names no member and no party.

<a id="horai.tracking.records.events.Event"></a>

### *class* horai.tracking.records.events.Event(\*, event, on=None, at=None, by=None, to=None, as_=None, in_=None, reason=None, link=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

One event of a record, as its entry of the list events states it.

The keys in and as of the entry are Python keywords, so their fields are in_ and as_.

<a id="horai.tracking.records.events.Event.event"></a>

#### event *: [EventName](#horai.tracking.records.events.EventName)*

The name of the event.

<a id="horai.tracking.records.events.Event.on"></a>

#### on *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The day of the event; for reopened, the day on which the rule opened the task.

<a id="horai.tracking.records.events.Event.at"></a>

#### at *: [datetime](https://docs.python.org/3/library/datetime.html#datetime.datetime) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The moment of the event, with the offset of its time zone.

<a id="horai.tracking.records.events.Event.by"></a>

#### by *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The actor of the event, a member of the team or user, as written.

<a id="horai.tracking.records.events.Event.to"></a>

#### to *: [Performer](#horai.tracking.records.events.Performer) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

On delegated, the performer who receives the record.

<a id="horai.tracking.records.events.Event.as_"></a>

#### as_ *: [Acknowledgement](#horai.tracking.records.events.Acknowledgement) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

On acknowledged, the acknowledgement, from the key as.

<a id="horai.tracking.records.events.Event.in_"></a>

#### in_ *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For a decision of a planning, the entry <date>/<cycle> of the log of plannings, from the
key in, stored as written.

<a id="horai.tracking.records.events.Event.reason"></a>

#### reason *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The justification of the event.

<a id="horai.tracking.records.events.Event.link"></a>

#### link *: Target | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The logical target of a record that the event concerns.

<a id="horai.tracking.records.events.Event.from_data"></a>

#### *classmethod* from_data(data)

Build an event from one validated entry of a list events.

### Examples

```pycon
>>> Event.from_data({"event": "delegated", "to": {"member": "coder"}}).to
Performer(member='coder', party=None)
```

<a id="horai.tracking.records.events.events_from"></a>

### horai.tracking.records.events.events_from(entries)

Build the events of a validated list events, in their order; empty when absent.

### Examples

```pycon
>>> [str(event.event) for event in events_from([{"event": "created"}, {"event": "started"}])]
['created', 'started']
```

<a id="module-horai.tracking.records.outputs"></a>

<a id="outputs"></a>

### Outputs

Records of output: the deliverable, the asset, the endeavor record, and the milestone of a roadmap.

A deliverable, an asset and an endeavor record are each kept in one file, and state their
identifier in the field id; the name of the file plays no part in it. A milestone is keyed by its
id within its roadmap. A field that names another record, such as derived_from and the serves
of an endeavor record, holds a logical target.

<a id="horai.tracking.records.outputs.Milestone"></a>

### *class* horai.tracking.records.outputs.Milestone(\*, id, acceptance_criteria, reached_by, deadline=None, intended_by=None, reached_on=None, planning=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A checkable state of an endeavor, one step of its roadmap.

<a id="horai.tracking.records.outputs.Milestone.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The key of the milestone within its roadmap; the schema names it id.

<a id="horai.tracking.records.outputs.Milestone.acceptance_criteria"></a>

#### acceptance_criteria *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str) | [IndicatorCriterion](#horai.tracking.records.work.IndicatorCriterion), ...]*

The state to check.

<a id="horai.tracking.records.outputs.Milestone.reached_by"></a>

#### reached_by *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

agent, or the key of a party, as written.

<a id="horai.tracking.records.outputs.Milestone.deadline"></a>

#### deadline *: [Deadline](#horai.tracking.records.work.Deadline) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The deadline of the milestone.

<a id="horai.tracking.records.outputs.Milestone.intended_by"></a>

#### intended_by *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

A date set by the user.

<a id="horai.tracking.records.outputs.Milestone.reached_on"></a>

#### reached_on *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The date at which the acceptance criteria hold; absent until then.

<a id="horai.tracking.records.outputs.Milestone.planning"></a>

#### planning *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Any](https://docs.python.org/3/library/typing.html#typing.Any)]*

The group planning of the milestone, carried untouched.

<a id="horai.tracking.records.outputs.Milestone.from_data"></a>

#### *classmethod* from_data(data)

Build a milestone from one validated entry of a list milestones, which holds its key
in id.

<a id="horai.tracking.records.outputs.milestones_from"></a>

### horai.tracking.records.outputs.milestones_from(entries)

Build the roadmap of a validated list milestones, in its order; empty when absent.

<a id="horai.tracking.records.outputs.Deliverable"></a>

### *class* horai.tracking.records.outputs.Deliverable(\*, id, title, type, role=None, aim=None, completes=None, accountable_to=None, derived_from=None, acceptance_criteria=(), milestones=(), events=(), planning=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

An output yielded to a party under a role, keyed by its field id.

The field completes keeps what the file states, and is None when the file omits it. The
property is_one_shot reads an absent value as true.

<a id="horai.tracking.records.outputs.Deliverable.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The identifier of the deliverable, from its field id; the name of its file plays no
part.

<a id="horai.tracking.records.outputs.Deliverable.title"></a>

#### title *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The title of the deliverable.

<a id="horai.tracking.records.outputs.Deliverable.type"></a>

#### type *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

A deliverable type of the domain profile, stored as written.

<a id="horai.tracking.records.outputs.Deliverable.role"></a>

#### role *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The role charged with the hours of the deliverable, as written.

<a id="horai.tracking.records.outputs.Deliverable.aim"></a>

#### aim *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

An aim of the agent settings, as written.

<a id="horai.tracking.records.outputs.Deliverable.completes"></a>

#### completes *: [bool](https://docs.python.org/3/builtins/functions.html#bool) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

True for a one-shot deliverable, false for a standing one, as stated; None when absent.

<a id="horai.tracking.records.outputs.Deliverable.accountable_to"></a>

#### accountable_to *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The identifier of the party to whom the agent answers for the deliverable, as written.

<a id="horai.tracking.records.outputs.Deliverable.derived_from"></a>

#### derived_from *: Target | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The logical target of the deliverable that this one presents or revises.

<a id="horai.tracking.records.outputs.Deliverable.acceptance_criteria"></a>

#### acceptance_criteria *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str) | [IndicatorCriterion](#horai.tracking.records.work.IndicatorCriterion), ...]* *= ()*

For a one-shot deliverable, the acceptance criteria of its endeavor.

<a id="horai.tracking.records.outputs.Deliverable.milestones"></a>

#### milestones *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Milestone](#horai.tracking.records.outputs.Milestone), ...]* *= ()*

For a one-shot deliverable, the roadmap of its endeavor; empty when absent.

<a id="horai.tracking.records.outputs.Deliverable.events"></a>

#### events *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Event](#horai.tracking.records.events.Event), ...]* *= ()*

The events of the deliverable, in their order.

<a id="horai.tracking.records.outputs.Deliverable.planning"></a>

#### planning *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Any](https://docs.python.org/3/library/typing.html#typing.Any)]*

The group planning of the deliverable, carried untouched.

<a id="horai.tracking.records.outputs.Deliverable.from_data"></a>

#### *classmethod* from_data(data)

Build a deliverable from the validated content of its file.

### Examples

```pycon
>>> data = {"id": "t", "title": "T", "type": "talk", "acceptance_criteria": ["Given"],
...         "events": []}
>>> Deliverable.from_data(data).completes is None
True
```

<a id="horai.tracking.records.outputs.Deliverable.is_one_shot"></a>

#### *property* is_one_shot *: [bool](https://docs.python.org/3/builtins/functions.html#bool)*

true unless it states completes: false, since an
absent value means true.

### Examples

```pycon
>>> Deliverable(id="t", title="T", type="talk").is_one_shot
True
>>> Deliverable(id="h", title="H", type="software", completes=False).is_one_shot
False
```

* **Type:**
  Whether the deliverable completes

<a id="horai.tracking.records.outputs.Asset"></a>

### *class* horai.tracking.records.outputs.Asset(\*, id, title, type, aim=None, events=(), planning=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

An output kept by the agent to serve its future work, keyed by its field id.

<a id="horai.tracking.records.outputs.Asset.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The identifier of the asset, from its field id; the name of its file plays no part.

<a id="horai.tracking.records.outputs.Asset.title"></a>

#### title *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The name of the asset.

<a id="horai.tracking.records.outputs.Asset.type"></a>

#### type *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

A type of asset of the domain profile, stored as written.

<a id="horai.tracking.records.outputs.Asset.aim"></a>

#### aim *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

An aim on the type of the asset, as written.

<a id="horai.tracking.records.outputs.Asset.events"></a>

#### events *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Event](#horai.tracking.records.events.Event), ...]* *= ()*

The events of the asset, in their order.

<a id="horai.tracking.records.outputs.Asset.planning"></a>

#### planning *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Any](https://docs.python.org/3/library/typing.html#typing.Any)]*

The group planning of the asset, carried untouched.

<a id="horai.tracking.records.outputs.Asset.from_data"></a>

#### *classmethod* from_data(data)

Build an asset from the validated content of its file.

<a id="horai.tracking.records.outputs.EndeavorRecord"></a>

### *class* horai.tracking.records.outputs.EndeavorRecord(\*, id, title, serves, type=None, acceptance_criteria=(), milestones=(), events=(), planning=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A bounded effort on one standing output, keyed by its field id.

<a id="horai.tracking.records.outputs.EndeavorRecord.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The identifier of the endeavor record, from its field id; the name of its file plays
no part.

<a id="horai.tracking.records.outputs.EndeavorRecord.title"></a>

#### title *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The title of the endeavor.

<a id="horai.tracking.records.outputs.EndeavorRecord.serves"></a>

#### serves *: Target*

The logical target of the standing deliverable or of the asset on which the endeavor
bears.

<a id="horai.tracking.records.outputs.EndeavorRecord.type"></a>

#### type *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

A type of endeavor of the type of the output served, stored as written.

<a id="horai.tracking.records.outputs.EndeavorRecord.acceptance_criteria"></a>

#### acceptance_criteria *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str) | [IndicatorCriterion](#horai.tracking.records.work.IndicatorCriterion), ...]* *= ()*

The acceptance criteria of the endeavor.

<a id="horai.tracking.records.outputs.EndeavorRecord.milestones"></a>

#### milestones *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Milestone](#horai.tracking.records.outputs.Milestone), ...]* *= ()*

The roadmap of the endeavor; empty when absent.

<a id="horai.tracking.records.outputs.EndeavorRecord.events"></a>

#### events *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Event](#horai.tracking.records.events.Event), ...]* *= ()*

The events of the endeavor, in their order.

<a id="horai.tracking.records.outputs.EndeavorRecord.planning"></a>

#### planning *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Any](https://docs.python.org/3/library/typing.html#typing.Any)]*

The group planning of the endeavor record, carried untouched.

<a id="horai.tracking.records.outputs.EndeavorRecord.from_data"></a>

#### *classmethod* from_data(data)

Build an endeavor record from the validated content of its file.

<a id="module-horai.tracking.records.plan"></a>

<a id="plan"></a>

### Plan

The plan of tracking: every record of tracking that the files of a plan hold.

The keyed records sit in read-only mappings keyed by their identifiers: the key of an entry of a
store or of the settings, or the field id of a record of output. The tasks of a work package stay
in their work package, the loose tasks of the stores sit in tasks, and the tasks of the archive
sit in archive. The plan states no path of a file and runs no check: the loader builds it, and
the checks read it.

<a id="horai.tracking.records.plan.Plan"></a>

### *class* horai.tracking.records.plan.Plan(\*, work_packages=<factory>, tasks=<factory>, waits=<factory>, archive=<factory>, deliverables=<factory>, assets=<factory>, endeavors=<factory>, parties=<factory>, members=<factory>, inbox=<factory>, ideas=<factory>, clock_logs=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The records of tracking of one plan.

Each mapping passed to the constructor is copied into a read-only mapping.

### Examples

```pycon
>>> plan = Plan(waits={"w": Wait(key="w", expects="A reply")})
>>> plan.waits["w"].expects, len(plan.tasks)
('A reply', 0)
```

<a id="horai.tracking.records.plan.Plan.work_packages"></a>

#### work_packages *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [WorkPackage](#horai.tracking.records.work.WorkPackage)]*

The work packages of every store, each holding its tasks.

<a id="horai.tracking.records.plan.Plan.tasks"></a>

#### tasks *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Task](#horai.tracking.records.work.Task)]*

The loose tasks of every store.

<a id="horai.tracking.records.plan.Plan.waits"></a>

#### waits *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Wait](#horai.tracking.records.work.Wait)]*

The waits of every store.

<a id="horai.tracking.records.plan.Plan.archive"></a>

#### archive *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Task](#horai.tracking.records.work.Task)]*

The tasks of the archive.

<a id="horai.tracking.records.plan.Plan.deliverables"></a>

#### deliverables *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Deliverable](#horai.tracking.records.outputs.Deliverable)]*

The deliverables, keyed by their field id.

<a id="horai.tracking.records.plan.Plan.assets"></a>

#### assets *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Asset](#horai.tracking.records.outputs.Asset)]*

The assets, keyed by their field id.

<a id="horai.tracking.records.plan.Plan.endeavors"></a>

#### endeavors *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [EndeavorRecord](#horai.tracking.records.outputs.EndeavorRecord)]*

The endeavor records, keyed by their field id.

<a id="horai.tracking.records.plan.Plan.parties"></a>

#### parties *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Party](#horai.tracking.records.actors.Party)]*

The declared parties.

<a id="horai.tracking.records.plan.Plan.members"></a>

#### members *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Member](#horai.tracking.records.actors.Member)]*

The members of the team.

<a id="horai.tracking.records.plan.Plan.inbox"></a>

#### inbox *: [Inbox](#horai.tracking.records.captures.Inbox)*

The inbox; empty when the plan holds none.

<a id="horai.tracking.records.plan.Plan.ideas"></a>

#### ideas *: [Ideas](#horai.tracking.records.captures.Ideas)*

The ideas file; empty when the plan holds none.

<a id="horai.tracking.records.plan.Plan.clock_logs"></a>

#### clock_logs *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[ClockLog](#horai.tracking.records.clock.ClockLog), ...]* *= ()*

The clock logs, one per month.

<a id="module-horai.tracking.records.work"></a>

<a id="work"></a>

### Work

Recorded work: the task with its request, its review and its deadline, the work package, the wait,
and the structures that they share with the records of output.

A store of actions keys its work packages, its loose tasks and its waits by identifier. A field that
names another record, such as serves, wait or on, holds a logical target, parsed by
anagraphe-read and not resolved; a later step resolves it. The parent serves of a task or of a
work package is a target or the constant overhead.

<a id="horai.tracking.records.work.Complexity"></a>

### *class* horai.tracking.records.work.Complexity

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

The demand of a task on the agent.

<a id="horai.tracking.records.work.Complexity.LOW"></a>

#### LOW *= 'low'*

<a id="horai.tracking.records.work.Complexity.MEDIUM"></a>

#### MEDIUM *= 'medium'*

<a id="horai.tracking.records.work.Complexity.HIGH"></a>

#### HIGH *= 'high'*

<a id="horai.tracking.records.work.Importance"></a>

### *class* horai.tracking.records.work.Importance

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

The importance of a task within its parent.

<a id="horai.tracking.records.work.Importance.HIGHEST"></a>

#### HIGHEST *= 'highest'*

<a id="horai.tracking.records.work.Importance.HIGH"></a>

#### HIGH *= 'high'*

<a id="horai.tracking.records.work.Importance.MEDIUM"></a>

#### MEDIUM *= 'medium'*

<a id="horai.tracking.records.work.Importance.LOW"></a>

#### LOW *= 'low'*

<a id="horai.tracking.records.work.Importance.LOWEST"></a>

#### LOWEST *= 'lowest'*

<a id="horai.tracking.records.work.RiskLevel"></a>

### *class* horai.tracking.records.work.RiskLevel

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

How likely a task is to fail, or to show that its parent cannot be reached as planned.

<a id="horai.tracking.records.work.RiskLevel.HIGH"></a>

#### HIGH *= 'high'*

<a id="horai.tracking.records.work.RiskLevel.MEDIUM"></a>

#### MEDIUM *= 'medium'*

<a id="horai.tracking.records.work.RiskLevel.LOW"></a>

#### LOW *= 'low'*

<a id="horai.tracking.records.work.Trigger"></a>

### *class* horai.tracking.records.work.Trigger

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

The event that revealed the issue answered by a maintaining task.

<a id="horai.tracking.records.work.Trigger.SCHEDULE"></a>

#### SCHEDULE *= 'schedule'*

<a id="horai.tracking.records.work.Trigger.CONDITION"></a>

#### CONDITION *= 'condition'*

<a id="horai.tracking.records.work.Trigger.DEBT"></a>

#### DEBT *= 'debt'*

<a id="horai.tracking.records.work.Trigger.FAULT"></a>

#### FAULT *= 'fault'*

<a id="horai.tracking.records.work.Strictness"></a>

### *class* horai.tracking.records.work.Strictness

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

What missing the date of a deadline costs the party that relies on it.

<a id="horai.tracking.records.work.Strictness.HARD"></a>

#### HARD *= 'hard'*

<a id="horai.tracking.records.work.Strictness.SOFT"></a>

#### SOFT *= 'soft'*

<a id="horai.tracking.records.work.Bound"></a>

### *class* horai.tracking.records.work.Bound

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

Whether the value of an indicator must reach a level, equal it or stay below it.

<a id="horai.tracking.records.work.Bound.AT_LEAST"></a>

#### AT_LEAST *= 'at_least'*

<a id="horai.tracking.records.work.Bound.EXACT"></a>

#### EXACT *= 'exact'*

<a id="horai.tracking.records.work.Bound.AT_MOST"></a>

#### AT_MOST *= 'at_most'*

<a id="horai.tracking.records.work.Overhead"></a>

### *class* horai.tracking.records.work.Overhead

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

The constant of serves that marks work for the overhead, which serves no output.

<a id="horai.tracking.records.work.Overhead.OVERHEAD"></a>

#### OVERHEAD *= 'overhead'*

<a id="horai.tracking.records.work.Serves"></a>

### horai.tracking.records.work.Serves *: [TypeAlias](https://docs.python.org/3/library/typing.html#typing.TypeAlias)* *= anagraphe_read._targets.model.Target | horai.tracking.records.work.Overhead*

a logical target, or the overhead.

* **Type:**
  The parent of a task or of a work package

<a id="horai.tracking.records.work.serves_or_none"></a>

### horai.tracking.records.work.serves_or_none(value)

Build an optional parent from the constant overhead or from a logical target.

### Examples

```pycon
>>> serves_or_none("overhead")
<Overhead.OVERHEAD: 'overhead'>
>>> serves_or_none({"id": "ctx-geometry"})
Target(repository=None, id='ctx-geometry', unit=None)
```

<a id="horai.tracking.records.work.IndicatorCriterion"></a>

### *class* horai.tracking.records.work.IndicatorCriterion(\*, indicator, bound, level)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

An acceptance criterion that reads an indicator at a level from the log of indicators.

<a id="horai.tracking.records.work.IndicatorCriterion.indicator"></a>

#### indicator *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The key of the indicator, as written.

<a id="horai.tracking.records.work.IndicatorCriterion.bound"></a>

#### bound *: [Bound](#horai.tracking.records.work.Bound)*

Whether the value must reach the level, equal it or stay below it.

<a id="horai.tracking.records.work.IndicatorCriterion.level"></a>

#### level *: [int](https://docs.python.org/3/builtins/functions.html#int) | [float](https://docs.python.org/3/builtins/functions.html#float)*

The level that the value of the indicator is compared with, as written.

<a id="horai.tracking.records.work.IndicatorCriterion.from_data"></a>

#### *classmethod* from_data(data)

Build a criterion from a validated mapping {indicator, bound, level}.

<a id="horai.tracking.records.work.AcceptanceCriterion"></a>

### horai.tracking.records.work.AcceptanceCriterion *: [TypeAlias](https://docs.python.org/3/library/typing.html#typing.TypeAlias)* *= str | horai.tracking.records.work.IndicatorCriterion*

A condition that the agent checks, in one sentence, or an indicator at a level.

<a id="horai.tracking.records.work.criteria_from"></a>

### horai.tracking.records.work.criteria_from(entries)

Build the acceptance criteria of a validated list, in their order; empty when absent.

### Examples

```pycon
>>> criteria_from(["The talk is given"])
('The talk is given',)
>>> criteria_from([{"indicator": "citations", "bound": "at_least", "level": 1}])[0].level
1
```

<a id="horai.tracking.records.work.Deadline"></a>

### *class* horai.tracking.records.work.Deadline(\*, due_by, strictness, party=None, resource=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A date on which a party relies, or that the exhaustion of a resource fixes; it names
party or resource.

<a id="horai.tracking.records.work.Deadline.due_by"></a>

#### due_by *: [date](https://docs.python.org/3/library/datetime.html#datetime.date)*

The latest date of the result.

<a id="horai.tracking.records.work.Deadline.strictness"></a>

#### strictness *: [Strictness](#horai.tracking.records.work.Strictness)*

Hard when missing the date loses the result, soft when its value only decays.

<a id="horai.tracking.records.work.Deadline.party"></a>

#### party *: [PartyRef](#horai.tracking.records.actors.PartyRef) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The party that relies on the date.

<a id="horai.tracking.records.work.Deadline.resource"></a>

#### resource *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The resource whose exhaustion fixes the date.

<a id="horai.tracking.records.work.Deadline.from_data"></a>

#### *classmethod* from_data(data)

Build a deadline from a validated mapping.

### Examples

```pycon
>>> Deadline.from_data({"due_by": "2027-01-15", "strictness": "hard", "party": "x"}).due_by
datetime.date(2027, 1, 15)
```

<a id="horai.tracking.records.work.deadline_or_none"></a>

### horai.tracking.records.work.deadline_or_none(data)

Build an optional deadline.

<a id="horai.tracking.records.work.Dependency"></a>

### *class* horai.tracking.records.work.Dependency(\*, on, because=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A record that must be done before the record that names it.

<a id="horai.tracking.records.work.Dependency.on"></a>

#### on *: Target*

The logical target of a work package, a task, a wait or an output; an intermediate output is
named by the identifier that its producing task gives it.

<a id="horai.tracking.records.work.Dependency.because"></a>

#### because *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

Why the dependency holds.

<a id="horai.tracking.records.work.Dependency.from_data"></a>

#### *classmethod* from_data(data)

Build a dependency from a validated entry {on, because}.

<a id="horai.tracking.records.work.dependencies_from"></a>

### horai.tracking.records.work.dependencies_from(entries)

Build the dependencies of a validated list depends_on; empty when absent.

<a id="horai.tracking.records.work.Risk"></a>

### *class* horai.tracking.records.work.Risk(\*, level, reason=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The risk of a task.

<a id="horai.tracking.records.work.Risk.level"></a>

#### level *: [RiskLevel](#horai.tracking.records.work.RiskLevel)*

How likely the task is to fail.

<a id="horai.tracking.records.work.Risk.reason"></a>

#### reason *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

What could fail.

<a id="horai.tracking.records.work.Risk.from_data"></a>

#### *classmethod* from_data(data)

Build a risk from a validated mapping {level, reason}.

<a id="horai.tracking.records.work.Step"></a>

### *class* horai.tracking.records.work.Step(\*, action, done=None, details=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

One check within a task.

<a id="horai.tracking.records.work.Step.action"></a>

#### action *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

One brief imperative sentence.

<a id="horai.tracking.records.work.Step.done"></a>

#### done *: [bool](https://docs.python.org/3/builtins/functions.html#bool) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The mark done as stated; None when the step omits it.

<a id="horai.tracking.records.work.Step.details"></a>

#### details *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The context, the links and the remarks of the step.

<a id="horai.tracking.records.work.Step.from_data"></a>

#### *classmethod* from_data(data)

Build a step from a validated entry of a list steps.

<a id="horai.tracking.records.work.Review"></a>

### *class* horai.tracking.records.work.Review(\*, test, accepted_on=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The check of the output of delegated work.

<a id="horai.tracking.records.work.Review.test"></a>

#### test *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The test by which the output is accepted.

<a id="horai.tracking.records.work.Review.accepted_on"></a>

#### accepted_on *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The date on which the review accepted the output.

<a id="horai.tracking.records.work.Review.from_data"></a>

#### *classmethod* from_data(data)

Build a review from a validated mapping {test, accepted_on}.

<a id="horai.tracking.records.work.Request"></a>

### *class* horai.tracking.records.work.Request(\*, party=None, sent_on=None, fallback_by=None, wait=None, review=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The exchange that a task opens with a party, or the work that it delegates to a member.

<a id="horai.tracking.records.work.Request.party"></a>

#### party *: [PartyRef](#horai.tracking.records.actors.PartyRef) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The party to which the request is sent; absent for a request to a member.

<a id="horai.tracking.records.work.Request.sent_on"></a>

#### sent_on *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The date on which the request was sent.

<a id="horai.tracking.records.work.Request.fallback_by"></a>

#### fallback_by *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The date from which a fallback replaces the response.

<a id="horai.tracking.records.work.Request.wait"></a>

#### wait *: Target | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The logical target of the wait that holds the awaited response.

<a id="horai.tracking.records.work.Request.review"></a>

#### review *: [Review](#horai.tracking.records.work.Review) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For delegated work, the check of its output.

<a id="horai.tracking.records.work.Request.from_data"></a>

#### *classmethod* from_data(data)

Build a request from a validated mapping.

### Examples

```pycon
>>> Request.from_data({"party": "consortium", "wait": {"id": "dataset-reply"}}).wait
Target(repository=None, id='dataset-reply', unit=None)
```

<a id="horai.tracking.records.work.Coordination"></a>

### *class* horai.tracking.records.work.Coordination(\*, request=None, prepares=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The relations of a task with parties and with their appointments.

<a id="horai.tracking.records.work.Coordination.request"></a>

#### request *: [Request](#horai.tracking.records.work.Request) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The exchange that the task opens, or the work that it delegates.

<a id="horai.tracking.records.work.Coordination.prepares"></a>

#### prepares *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The identifier of the appointment that the task prepares, as written.

<a id="horai.tracking.records.work.Coordination.from_data"></a>

#### *classmethod* from_data(data)

Build the coordination of a task from a validated mapping.

<a id="horai.tracking.records.work.OutputToCreate"></a>

### *class* horai.tracking.records.work.OutputToCreate(\*, type, name, id=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The output {type, name, id} that a task creates, stated in its field creates.

The optional id gives an identifier, unique in the plan, to an intermediate output, which has
no record of its own; a dependent names that output by the target {id}, and a later task that
works on it states output: {id}.

<a id="horai.tracking.records.work.OutputToCreate.type"></a>

#### type *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The type of the output to create, as written.

<a id="horai.tracking.records.work.OutputToCreate.name"></a>

#### name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The name of the output to create.

<a id="horai.tracking.records.work.OutputToCreate.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The identifier of an intermediate output, as written; the schema names it id.

<a id="horai.tracking.records.work.OutputToCreate.from_data"></a>

#### *classmethod* from_data(data)

Build an optional output to create from its validated mapping.

### Examples

```pycon
>>> OutputToCreate.from_data({"type": "decision-note", "name": "Form", "id": "form"}).id
'form'
>>> OutputToCreate.from_data(None) is None
True
```

<a id="horai.tracking.records.work.Task"></a>

### *class* horai.tracking.records.work.Task(\*, key, action=None, question=None, answer=None, activity=None, output=None, creates=None, options=(), chosen=None, rationale=None, details=None, serves=None, complexity=None, importance=None, risk=None, deadline=None, intended_by=None, ready_from=None, recurs=None, trigger=None, depends_on=(), steps=(), coordination=None, events=(), planning=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A task, keyed by its identifier, in a store, in a work package or in the archive.

The task holds the fields that its entry states. Its status, readiness, target output, author,
assignee and acknowledgement are computed from these fields and from its events elsewhere.
The fields options, chosen and rationale form the group decision, bound to deciding.

<a id="horai.tracking.records.work.Task.key"></a>

#### key *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The identifier of the task.

<a id="horai.tracking.records.work.Task.action"></a>

#### action *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

One brief imperative sentence; absent when the task states a question.

<a id="horai.tracking.records.work.Task.question"></a>

#### question *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The question that the task answers, in place of action.

<a id="horai.tracking.records.work.Task.answer"></a>

#### answer *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For a task that states a question, the answer found.

<a id="horai.tracking.records.work.Task.activity"></a>

#### activity *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

An activity of the domain profile, stored as written.

<a id="horai.tracking.records.work.Task.output"></a>

#### output *: Target | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The logical target of the existing output that the task works on.

<a id="horai.tracking.records.work.Task.creates"></a>

#### creates *: [OutputToCreate](#horai.tracking.records.work.OutputToCreate) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The output that the task creates; never stated beside output.

<a id="horai.tracking.records.work.Task.options"></a>

#### options *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

Of the group decision, the options weighed.

<a id="horai.tracking.records.work.Task.chosen"></a>

#### chosen *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

Of the group decision, the option chosen.

<a id="horai.tracking.records.work.Task.rationale"></a>

#### rationale *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

Of the group decision, why that option was chosen.

<a id="horai.tracking.records.work.Task.details"></a>

#### details *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The context, the links and the remarks that the action needs.

<a id="horai.tracking.records.work.Task.serves"></a>

#### serves *: Target | [Overhead](#horai.tracking.records.work.Overhead) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For a loose task, the logical target of its parent, or the overhead.

<a id="horai.tracking.records.work.Task.complexity"></a>

#### complexity *: [Complexity](#horai.tracking.records.work.Complexity) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The demand of the task on the agent.

<a id="horai.tracking.records.work.Task.importance"></a>

#### importance *: [Importance](#horai.tracking.records.work.Importance) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The importance of the task within its parent.

<a id="horai.tracking.records.work.Task.risk"></a>

#### risk *: [Risk](#horai.tracking.records.work.Risk) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The risk of the task.

<a id="horai.tracking.records.work.Task.deadline"></a>

#### deadline *: [Deadline](#horai.tracking.records.work.Deadline) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The date on which a party relies, or that a resource fixes.

<a id="horai.tracking.records.work.Task.intended_by"></a>

#### intended_by *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

A date set by the user.

<a id="horai.tracking.records.work.Task.ready_from"></a>

#### ready_from *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The earliest date at which the task can start.

<a id="horai.tracking.records.work.Task.recurs"></a>

#### recurs *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For a recurring loose task, its rule of recurrence, stored as written.

<a id="horai.tracking.records.work.Task.trigger"></a>

#### trigger *: [Trigger](#horai.tracking.records.work.Trigger) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For a task that maintains, the event that revealed its issue.

<a id="horai.tracking.records.work.Task.depends_on"></a>

#### depends_on *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Dependency](#horai.tracking.records.work.Dependency), ...]* *= ()*

The records that must be done before this task.

<a id="horai.tracking.records.work.Task.steps"></a>

#### steps *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Step](#horai.tracking.records.work.Step), ...]* *= ()*

The checks within the task.

<a id="horai.tracking.records.work.Task.coordination"></a>

#### coordination *: [Coordination](#horai.tracking.records.work.Coordination) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The request that the task opens, and the appointment that it prepares.

<a id="horai.tracking.records.work.Task.events"></a>

#### events *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Event](#horai.tracking.records.events.Event), ...]* *= ()*

The events of the task, in their order.

<a id="horai.tracking.records.work.Task.planning"></a>

#### planning *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Any](https://docs.python.org/3/library/typing.html#typing.Any)]*

The group planning of the task, carried untouched.

<a id="horai.tracking.records.work.Task.from_data"></a>

#### *classmethod* from_data(key, data)

Build a task from its key and its validated entry.

### Examples

```pycon
>>> Task.from_data("t", {"action": "Act", "recurs": "week", "events": []}).recurs
'week'
```

<a id="horai.tracking.records.work.tasks_from"></a>

### horai.tracking.records.work.tasks_from(entries)

Build the tasks of a validated mapping of tasks, keyed by identifier; empty when absent.

<a id="horai.tracking.records.work.Wait"></a>

### *class* horai.tracking.records.work.Wait(\*, key, expects, follow_up_on=None, received_on=None, party=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

An awaited response or event, keyed by its identifier in the mapping waits of a store.

<a id="horai.tracking.records.work.Wait.key"></a>

#### key *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The identifier of the wait.

<a id="horai.tracking.records.work.Wait.expects"></a>

#### expects *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The response or the event expected in return.

<a id="horai.tracking.records.work.Wait.follow_up_on"></a>

#### follow_up_on *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The date at which the party is reminded, or the expected delivery of a member.

<a id="horai.tracking.records.work.Wait.received_on"></a>

#### received_on *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The date at which the response was received.

<a id="horai.tracking.records.work.Wait.party"></a>

#### party *: [PartyRef](#horai.tracking.records.actors.PartyRef) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For a wait that no request opens, the party from which the event is awaited.

<a id="horai.tracking.records.work.Wait.from_data"></a>

#### *classmethod* from_data(key, data)

Build a wait from its key and its validated entry.

<a id="horai.tracking.records.work.WorkPackage"></a>

### *class* horai.tracking.records.work.WorkPackage(\*, key, output=None, question=None, serves=None, milestone=None, acceptance_criteria=(), depends_on=(), supplied_by=None, events=(), planning=<factory>, tasks=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A set of tasks with one budget, keyed by its identifier in the mapping work_packages.

<a id="horai.tracking.records.work.WorkPackage.key"></a>

#### key *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The identifier of the work package.

<a id="horai.tracking.records.work.WorkPackage.output"></a>

#### output *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The result that the work package delivers; absent when it states a question.

<a id="horai.tracking.records.work.WorkPackage.question"></a>

#### question *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The question that the work package answers, in place of output.

<a id="horai.tracking.records.work.WorkPackage.serves"></a>

#### serves *: Target | [Overhead](#horai.tracking.records.work.Overhead) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The logical target of the deliverable, the endeavor record or the asset served, or the
overhead.

<a id="horai.tracking.records.work.WorkPackage.milestone"></a>

#### milestone *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The id of the milestone at which the work package aims, a key within the roadmap of the
record named in serves, as written.

<a id="horai.tracking.records.work.WorkPackage.acceptance_criteria"></a>

#### acceptance_criteria *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str) | [IndicatorCriterion](#horai.tracking.records.work.IndicatorCriterion), ...]* *= ()*

The observable states that judge the work package completed; empty when absent.

<a id="horai.tracking.records.work.WorkPackage.depends_on"></a>

#### depends_on *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Dependency](#horai.tracking.records.work.Dependency), ...]* *= ()*

The records that must be done before this work package.

<a id="horai.tracking.records.work.WorkPackage.supplied_by"></a>

#### supplied_by *: [PartyRef](#horai.tracking.records.actors.PartyRef) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The party on which the work package depends.

<a id="horai.tracking.records.work.WorkPackage.events"></a>

#### events *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Event](#horai.tracking.records.events.Event), ...]* *= ()*

The events of the work package, in their order.

<a id="horai.tracking.records.work.WorkPackage.planning"></a>

#### planning *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Any](https://docs.python.org/3/library/typing.html#typing.Any)]*

The group planning of the work package, carried untouched.

<a id="horai.tracking.records.work.WorkPackage.tasks"></a>

#### tasks *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Task](#horai.tracking.records.work.Task)]*

The tasks of the work package, keyed by identifier.

<a id="horai.tracking.records.work.WorkPackage.from_data"></a>

#### *classmethod* from_data(key, data)

Build a work package and its tasks from its key and its validated entry.
