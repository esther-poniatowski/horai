<a id="tracking"></a>

# Tracking

<a id="module-horai.tracking"></a>

<a id="package"></a>

## Package

Tracking: the recorded work of a plan, its history, its awaited responses, its captured entries and
its time spent.

The part planning imports this part, and this part never imports planning.

<a id="module-horai.tracking.time"></a>

<a id="time"></a>

## Time

Conversion of the ISO 8601 notations used by the records of a plan.

The records hold dates, hours of the day, timestamps and durations as strings, which their schemas
validate. This module converts them, once, into the types of the standard library.

<a id="horai.tracking.time.parse_duration"></a>

### horai.tracking.time.parse_duration(text)

Convert an ISO 8601 duration in days, hours and minutes.

* **Parameters:**
  **text** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str)) – A duration such as `PT4H`, `PT1H30M` or `P1D`.
* **Returns:**
  The duration.
* **Return type:**
  timedelta
* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – If the text is not a duration of the admitted form.

### Examples

```pycon
>>> parse_duration("PT1H30M")
datetime.timedelta(seconds=5400)
```

<a id="horai.tracking.time.format_duration"></a>

### horai.tracking.time.format_duration(value)

Write a duration in the notation that parse_duration reads, rounded to the minute.

### Examples

```pycon
>>> format_duration(timedelta(hours=1, minutes=45))
'PT1H45M'
>>> format_duration(timedelta(0))
'PT0M'
```

<a id="horai.tracking.time.parse_date"></a>

### horai.tracking.time.parse_date(text)

Convert an ISO 8601 date such as `2026-11-13`.

<a id="horai.tracking.time.parse_time"></a>

### horai.tracking.time.parse_time(text)

Convert an hour of the day such as `09:30`.

<a id="horai.tracking.time.parse_timestamp"></a>

### horai.tracking.time.parse_timestamp(text)

Convert an ISO 8601 timestamp, which must carry the offset of its time zone.

* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – If the timestamp has no offset.

### Examples

```pycon
>>> parse_timestamp("2026-11-13T09:02+01:00").utcoffset()
datetime.timedelta(seconds=3600)
```

<a id="horai.tracking.time.pert"></a>

### horai.tracking.time.pert(optimistic, probable, pessimistic)

Compute the PERT value of three durations, (optimistic + 4 probable + pessimistic) / 6.

### Examples

```pycon
>>> pert(timedelta(hours=4), timedelta(hours=5), timedelta(hours=12))
datetime.timedelta(seconds=21600)
```

<a id="horai.tracking.time.parse_span"></a>

### horai.tracking.time.parse_span(text)

Convert an interval of one day, such as `08:30-12:30`, into its bounds in minutes.

The end may be `24:00`, the end of the day. An interval that ends before it starts is
returned as written, and the check of the calendar reports it.

### Examples

```pycon
>>> parse_span("08:30-12:30")
(510, 750)
>>> parse_span("20:00-24:00")
(1200, 1440)
```

<a id="horai.tracking.time.minute_of_day"></a>

### horai.tracking.time.minute_of_day(moment)

Return the minutes after midnight of an hour of the day.

### Examples

```pycon
>>> minute_of_day(time(9, 30))
570
```

<a id="module-horai.tracking.issues"></a>

<a id="issues"></a>

## Issues

Issues: the defects that horai check reports in the records of a plan.

An issue names the rule that it breaks, the file and the record concerned, and a message. Its
severity decides the exit status of the check: an error fails it, a warning does not. The
text report of the check writes one line per issue, then a count by severity.

<a id="horai.tracking.issues.Severity"></a>

### *class* horai.tracking.issues.Severity

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

Severity of an issue.

<a id="horai.tracking.issues.Severity.ERROR"></a>

#### ERROR *= 'error'*

<a id="horai.tracking.issues.Severity.WARNING"></a>

#### WARNING *= 'warning'*

<a id="horai.tracking.issues.Issue"></a>

### *class* horai.tracking.issues.Issue(rule, message, path='', record='', severity=Severity.ERROR)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

One defect found in the records of a plan.

<a id="horai.tracking.issues.Issue.rule"></a>

#### rule *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Identifier of the broken rule, in the form `area/kind`, such as `schema/invalid`.

<a id="horai.tracking.issues.Issue.message"></a>

#### message *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Statement of the defect, naming the value at fault.

<a id="horai.tracking.issues.Issue.path"></a>

#### path *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= ''*

Path of the file concerned, relative to the plan; empty for a defect of the whole plan.

<a id="horai.tracking.issues.Issue.record"></a>

#### record *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= ''*

Identifier of the record or of the task concerned, when one is concerned.

<a id="horai.tracking.issues.Issue.severity"></a>

#### severity *: [Severity](#horai.tracking.issues.Severity)* *= 'error'*

Severity of the issue.

<a id="horai.tracking.issues.Issue.location"></a>

#### location()

Return the file and the record concerned, in the form `path#record`.

<a id="horai.tracking.issues.render_issues"></a>

### horai.tracking.issues.render_issues(issues)

Write one line per issue, then a count by severity.

<a id="module-horai.tracking.formats"></a>

<a id="formats"></a>

## Formats

The formats of the records of tracking, and the families of the records that they hold.

Each format is named by the identifier that the key \_schema of a file states. The central folder
of a plan holds some formats at fixed places, and the formats of the hierarchy may lie in any
folder under the roots. A record is named in a plan by its family and its key. The loader, the
writers, the checks and the computed values read this vocabulary here.

<a id="horai.tracking.formats.CENTRAL_FILES"></a>

### horai.tracking.formats.CENTRAL_FILES *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [str](https://docs.python.org/3/builtins/stdtypes.html#str)]* *= mappingproxy({'settings/parties.yml': 'horai:parties@1', 'settings/team.yml': 'horai:team@1', 'capture/inbox.yml': 'horai:inbox@1', 'capture/ideas.yml': 'horai:ideas@1', 'capture/archive.yml': 'horai:archive@1'})*

The files of a fixed name of the central folder, each read under that name alone.

<a id="horai.tracking.formats.CENTRAL_FOLDERS"></a>

### horai.tracking.formats.CENTRAL_FOLDERS *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [str](https://docs.python.org/3/builtins/stdtypes.html#str)]* *= mappingproxy({'plan/deliverables': 'horai:deliverable@1', 'plan/assets': 'horai:asset@1', 'plan/endeavors': 'horai:endeavor@1', 'log/clock': 'horai:clock-log@1'})*

The folders of the central folder whose files hold one format each.

<a id="horai.tracking.formats.DISTRIBUTED"></a>

### horai.tracking.formats.DISTRIBUTED *= frozenset({'horai:actions@1', 'horai:asset@1', 'horai:deliverable@1', 'horai:endeavor@1'})*

The formats of the records of the hierarchy, which may lie in any folder under the roots.

<a id="horai.tracking.formats.Family"></a>

### *class* horai.tracking.formats.Family

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

The family of a record, which together with its key names the record in a plan.

<a id="horai.tracking.formats.Family.WORK_PACKAGE"></a>

#### WORK_PACKAGE *= 'work-package'*

<a id="horai.tracking.formats.Family.TASK"></a>

#### TASK *= 'task'*

A task of a work package or a loose task of a store.

<a id="horai.tracking.formats.Family.WAIT"></a>

#### WAIT *= 'wait'*

<a id="horai.tracking.formats.Family.ARCHIVED_TASK"></a>

#### ARCHIVED_TASK *= 'archived-task'*

<a id="horai.tracking.formats.Family.DELIVERABLE"></a>

#### DELIVERABLE *= 'deliverable'*

<a id="horai.tracking.formats.Family.ASSET"></a>

#### ASSET *= 'asset'*

<a id="horai.tracking.formats.Family.ENDEAVOR"></a>

#### ENDEAVOR *= 'endeavor'*

<a id="horai.tracking.formats.Family.PARTY"></a>

#### PARTY *= 'party'*

<a id="horai.tracking.formats.Family.MEMBER"></a>

#### MEMBER *= 'member'*

<a id="horai.tracking.formats.Family.INBOX"></a>

#### INBOX *= 'inbox'*

<a id="horai.tracking.formats.Family.IDEAS"></a>

#### IDEAS *= 'ideas'*

<a id="horai.tracking.formats.Family.CLOCK_LOG"></a>

#### CLOCK_LOG *= 'clock-log'*

A clock log, keyed by its month.

<a id="horai.tracking.formats.Family.INTERMEDIATE_OUTPUT"></a>

#### INTERMEDIATE_OUTPUT *= 'intermediate-output'*

An intermediate output, keyed by the id of the field creates of its producing task; it
has no record of its own.

<a id="horai.tracking.formats.NAMED"></a>

### horai.tracking.formats.NAMED *= frozenset({Family.ARCHIVED_TASK, Family.ASSET, Family.DELIVERABLE, Family.ENDEAVOR, Family.INTERMEDIATE_OUTPUT, Family.TASK, Family.WAIT, Family.WORK_PACKAGE})*

The families of tracking that a logical target can name, which share one space of keys, by the
rule on duplicate identifiers. The members, the parties and the milestones of a roadmap stay
outside, since a field names them through their map or their roadmap.

<a id="horai.tracking.formats.KEYED"></a>

### horai.tracking.formats.KEYED *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Family](#horai.tracking.formats.Family)]]* *= mappingproxy({'horai:actions@1': mappingproxy({'work_packages': <Family.WORK_PACKAGE: 'work-package'>, 'tasks': <Family.TASK: 'task'>, 'waits': <Family.WAIT: 'wait'>}), 'horai:archive@1': mappingproxy({'tasks': <Family.ARCHIVED_TASK: 'archived-task'>}), 'horai:parties@1': mappingproxy({'parties': <Family.PARTY: 'party'>}), 'horai:team@1': mappingproxy({'members': <Family.MEMBER: 'member'>})})*

The keyed mappings at the top of each format, each with the family of its entries, whose invalid
entries are excluded alone.

The tasks of a work package belong to the entry of their work package, so that a defect of one of
them excludes the whole work package.

<a id="module-horai.tracking.io"></a>

<a id="files"></a>

## Files

Input and output of horai: configuration, schemas, and the files of a plan.

<a id="module-horai.tracking.io.yaml_loader"></a>

<a id="yaml-loader"></a>

### YAML loader

Reading of YAML with the scalar types of the YAML 1.2 core schema.

PyYAML follows YAML 1.1, which reads `2026-11-13` as a date, `10:00` as the integer 600 and
`no` as false. The records of a plan hold dates, hours and durations as strings, which their
schemas validate, so this loader keeps such scalars as strings. It resolves only `true` and
`false` as booleans, and only decimal numbers as integers and floats.

Other readers of the same files follow YAML 1.1 or YAML 1.2. A writer therefore writes a scalar
plain only when every reader reads it alike, and quotes it otherwise, so that `on`, the day of an
event, is written `'on'`; horai check warns on a plain scalar that readers read apart.

<a id="horai.tracking.io.yaml_loader.CoreLoader"></a>

### *class* horai.tracking.io.yaml_loader.CoreLoader(stream)

Bases: `SafeLoader`

A safe loader that resolves the scalar types of the YAML 1.2 core schema only.

<a id="horai.tracking.io.yaml_loader.CoreLoader.yaml_implicit_resolvers"></a>

#### yaml_implicit_resolvers *= {'': [('tag:yaml.org,2002:null', re.compile('^(?:~|null|Null|NULL|)$'))], '+': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '-': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '.': [('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '0': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '1': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '2': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '3': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '4': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '5': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '6': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '7': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '8': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '9': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], 'F': [('tag:yaml.org,2002:bool', re.compile('^(?:true|True|TRUE|false|False|FALSE)$'))], 'N': [('tag:yaml.org,2002:null', re.compile('^(?:~|null|Null|NULL|)$'))], 'T': [('tag:yaml.org,2002:bool', re.compile('^(?:true|True|TRUE|false|False|FALSE)$'))], 'f': [('tag:yaml.org,2002:bool', re.compile('^(?:true|True|TRUE|false|False|FALSE)$'))], 'n': [('tag:yaml.org,2002:null', re.compile('^(?:~|null|Null|NULL|)$'))], 't': [('tag:yaml.org,2002:bool', re.compile('^(?:true|True|TRUE|false|False|FALSE)$'))], '~': [('tag:yaml.org,2002:null', re.compile('^(?:~|null|Null|NULL|)$'))]}*

<a id="horai.tracking.io.yaml_loader.load_yaml"></a>

### horai.tracking.io.yaml_loader.load_yaml(text)

Parse a YAML document with the scalar types of the YAML 1.2 core schema.

### Examples

```pycon
>>> load_yaml("day: 2026-11-13\nstart: 10:00\nanswer: no\nrisk: true")
{'day': '2026-11-13', 'start': '10:00', 'answer': 'no', 'risk': True}
```

<a id="horai.tracking.io.yaml_loader.reads_alike"></a>

### horai.tracking.io.yaml_loader.reads_alike(text)

Whether the plain scalar text reads as one value under the reader of tracking, a reader
of YAML 1.1 and a reader of YAML 1.2.

A day or a moment in ISO form is exempt: a reader that gives it a date object keeps its text,
which the consumer writes back in ISO form. Any other difference loses the text, such as the
boolean that YAML 1.1 gives to `on`, `yes` or `off`, the integer 600 that it gives to
`10:00`, or the moment that it gives to `2026-12-31 10:00:00`, whose ISO form holds a `T`.

### Examples

```pycon
>>> texts = ["Call Ana", "2026-12-01", "on", "no", "10:00", "017", "2026-12-31 10:00:00"]
>>> [reads_alike(text) for text in texts]
[True, True, False, False, False, False, False]
```

<a id="horai.tracking.io.yaml_loader.writes_plain"></a>

### horai.tracking.io.yaml_loader.writes_plain(text)

Whether the string text can be written as a plain scalar: it reads back as the string
text under the reader of tracking, and as the same value under every other reader.

### Examples

```pycon
>>> [writes_plain(text) for text in ["Call Ana", "2026-12-01", "on", "a: b", "null"]]
[True, True, False, False, False]
```

<a id="horai.tracking.io.yaml_loader.scalar"></a>

### horai.tracking.io.yaml_loader.scalar(text)

Write text as a YAML scalar that every reader reads back as text: plain when possible,
else in single quotes, or in double quotes when the text holds a character that single quotes
cannot hold.

### Examples

```pycon
>>> [scalar(text) for text in ["Call Ana", "on", "it's: done", "tab\there"]]
['Call Ana', "'on'", "'it''s: done'", '"tab\\there"']
```

<a id="horai.tracking.io.yaml_loader.unportable_scalars"></a>

### horai.tracking.io.yaml_loader.unportable_scalars(text)

Return the plain scalars of the YAML document text, keys and values, that do not read
alike under every reader, each once, in the order of the document.

### Examples

```pycon
>>> unportable_scalars("events:\n  - {event: completed, on: 2026-12-01}\n  - {'on': x}\n")
['on']
```

<a id="module-horai.tracking.io.schemas"></a>

<a id="schemas"></a>

### Schemas

The JSON Schemas of the records, shipped as package data.

Each record type has one schema file in `horai/data/schemas`, and the definitions shared by
several types live in `common.v1.schema.yml`. The schemas are the contract of the record formats:
horai validates every file against them, and Ekphrasis builds its forms from them. A logical target
references the resource `addressing.v1` of Anagraphe by its absolute `$id`; anagraphe-read
ships that resource, which the registry of the validators holds beside the schemas of horai.

<a id="horai.tracking.io.schemas.SchemaSet"></a>

### *class* horai.tracking.io.schemas.SchemaSet(documents)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The validators of every record type, keyed by the value of \_schema.

### Examples

```pycon
>>> schemas = SchemaSet.load()
>>> "horai:actions@1" in schemas.types()
True
```

<a id="horai.tracking.io.schemas.SchemaSet.load"></a>

#### *classmethod* load()

Load the schema files shipped with the package.

<a id="horai.tracking.io.schemas.SchemaSet.types"></a>

#### types()

Return the identifiers of the record types, such as `horai:actions@1`.

<a id="horai.tracking.io.schemas.SchemaSet.errors"></a>

#### errors(schema_id, data)

Yield one message per violation of the schema schema_id by data.

Each message starts with the path of the value at fault, such as `tasks/0/budget`. A
violated pattern or format is stated by the description of its schema, and a violated
not by the description of the negated schema, when the schema holds one.

<a id="module-horai.tracking.io.config"></a>

<a id="configuration"></a>

### Configuration

Resolution of the root, the configuration file and the folder of a plan.

Hodegos locates the root and the configuration file, as its specification states:
[https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md](https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md)

The file `horai.yml` lies at one of three places of the root: the root itself, its subfolder
`.config/`, or its subfolder `config/`. Horai adds one extension: the environment variable
`HORAI_CONFIG` names a configuration file at any path, so that a path chosen once serves every
command, and the plugin sets it from its settings.

The relative paths written in the file resolve from the root, wherever the file lies. A
configuration that states no root reads the root of the plan as its one root. A root of the records
missing on the machine, such as a repository not cloned there, is kept and marked missing, so that
each loader reports it and loads the other roots.

<a id="horai.tracking.io.config.TOOL"></a>

### horai.tracking.io.config.TOOL *= Tool(name='horai', extensions=('yml',), pyproject=False, stacked=False)*

the file `horai.yml` and the variable `HORAI_ROOT`.

* **Type:**
  Convention of Horai for Hodegos

<a id="horai.tracking.io.config.DEFAULT_ROOTS"></a>

### horai.tracking.io.config.DEFAULT_ROOTS *= ('.',)*

the root of the plan alone.

* **Type:**
  The roots of a configuration that states no key roots

<a id="horai.tracking.io.config.ConfigurationError"></a>

### *exception* horai.tracking.io.config.ConfigurationError

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)

A wrong command line or configuration, reported with the exit status 2.

<a id="horai.tracking.io.config.RecordRoot"></a>

### *class* horai.tracking.io.config.RecordRoot(path, exclude=(), missing=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A folder under which the records of the plan are found by their key \_schema.

<a id="horai.tracking.io.config.RecordRoot.path"></a>

#### path *: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path)*

The folder, resolved from the root of the plan.

<a id="horai.tracking.io.config.RecordRoot.exclude"></a>

#### exclude *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

Patterns of paths, relative to this folder, under which no record is sought, in addition to
the global list exclude of the configuration.

<a id="horai.tracking.io.config.RecordRoot.missing"></a>

#### missing *: [bool](https://docs.python.org/3/builtins/functions.html#bool)* *= False*

Whether the folder is absent on this machine, such as a repository not cloned there.

<a id="horai.tracking.io.config.Configuration"></a>

### *class* horai.tracking.io.config.Configuration(root, plan, timezone, path, record_roots=(), exclude=(), actions_file='TODO.yml')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The resolved configuration of one run.

<a id="horai.tracking.io.config.Configuration.root"></a>

#### root *: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path)*

Folder from which the paths of the configuration are resolved.

<a id="horai.tracking.io.config.Configuration.plan"></a>

#### plan *: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path)*

Folder of the plan.

<a id="horai.tracking.io.config.Configuration.timezone"></a>

#### timezone *: [ZoneInfo](https://docs.python.org/3/library/zoneinfo.html#zoneinfo.ZoneInfo) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Time zone of the agent, or None for the local zone of the machine.

<a id="horai.tracking.io.config.Configuration.path"></a>

#### path *: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Configuration file read, or None when the built-in defaults apply.

<a id="horai.tracking.io.config.Configuration.record_roots"></a>

#### record_roots *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[RecordRoot](#horai.tracking.io.config.RecordRoot), ...]* *= ()*

Folders under which the records are found by their key \_schema, in the order of the
configuration, the missing ones included; the root of the plan alone when the configuration
states no root.

<a id="horai.tracking.io.config.Configuration.exclude"></a>

#### exclude *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

Patterns of paths, relative to each root, under which no record is sought.

<a id="horai.tracking.io.config.Configuration.actions_file"></a>

#### actions_file *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= 'TODO.yml'*

Name of the file in which each folder keeps its actions.

<a id="horai.tracking.io.config.is_excluded"></a>

### horai.tracking.io.config.is_excluded(relative, patterns)

Whether a file lies under a path that the patterns exclude of a configuration exclude.

relative is the path of the file relative to a root. A pattern without a slash matches a
folder name at any depth, as in .gitignore; a pattern with a slash matches a path from the
root. The result depends on the folders of the file alone, never on its name.

### Examples

```pycon
>>> is_excluded(PurePath("projects/x/archive/a.yml"), ["archive"])
True
>>> is_excluded(PurePath("utils/scripts/tests/a.yml"), ["utils/scripts/tests"])
True
>>> is_excluded(PurePath("conferences/a.yml"), ["archive"])
False
```

<a id="horai.tracking.io.config.missing_root_issues"></a>

### horai.tracking.io.config.missing_root_issues(roots, base)

Return one warning root/missing for each root absent on the machine.

The path of each warning is the path of the root relative to base, the root of the plan.

### Examples

```pycon
>>> roots = [RecordRoot(Path("/p/a")), RecordRoot(Path("/b"), missing=True)]
>>> issues = missing_root_issues(roots, Path("/p"))
>>> [(issue.rule, issue.path, issue.severity.value) for issue in issues]
[('root/missing', '../b', 'warning')]
```

<a id="horai.tracking.io.config.resolve_configuration"></a>

### horai.tracking.io.config.resolve_configuration(root, config, environ, cwd)

Resolve the root, the configuration file and the folder of the plan.

* **Parameters:**
  * **root** (*Path* *|* *None*) – Value of the option `--root`.
  * **config** (*Path* *|* *None*) – Value of the option `--config`.
  * **environ** (*Mapping* *[*[*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *,* [*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *]*) – Environment variables, read for `HORAI_ROOT` and `HORAI_CONFIG`.
  * **cwd** (*Path*) – Current folder.
* **Returns:**
  The resolved configuration.
* **Return type:**
  [Configuration](#horai.tracking.io.config.Configuration)
* **Raises:**
  [**ConfigurationError**](#horai.tracking.io.config.ConfigurationError) – If a named file is absent, if two places of the root hold a file, if the file is invalid,
      if the folder of the plan is absent, or if a root names a file. A root absent on the machine
      is no error: it is kept, marked missing. A configuration without the key roots has the
      root of the plan as its one root, and an empty list roots fails the schema.

<a id="module-horai.tracking.io.writing"></a>

<a id="writing"></a>

### Writing

The steps that every writer of horai shares: the refusals, the validation and the replacement.

A writer reads the bytes of its file once, builds the new content from those bytes, parses that
content back with the YAML reader of tracking, and validates it against the schema that its key
\_schema names, since the schema alone states the rules across the fields of a record. The new
content then replaces the file through a temporary file in the same folder and a rename, and the
temporary file is removed on every failure.

Immediately before the rename, the writer reads the file again, and refuses to write when its bytes
differ from the bytes first read, or when a file absent at the first read now exists. No lock
excludes a text editor, so an edit saved between that second read and the rename is still lost;
the guard narrows the window of a lost edit to that interval, and does not close it.

The writers of the lists entries, the clock logs and the capture files, append one line of text
to the list, which is the last key of the file, so that the rest of the file, comments included, is
left as written.

<a id="horai.tracking.io.writing.WriteRefused"></a>

### *exception* horai.tracking.io.writing.WriteRefused

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)

A write that a writer refuses, leaving the file unchanged; each message names the file.

<a id="horai.tracking.io.writing.FileChangedError"></a>

### *exception* horai.tracking.io.writing.FileChangedError

Bases: [`WriteRefused`](#horai.tracking.io.writing.WriteRefused)

A file changed since the writer read it, or created since the writer found it absent.

<a id="horai.tracking.io.writing.InvalidResultError"></a>

### *exception* horai.tracking.io.writing.InvalidResultError

Bases: [`WriteRefused`](#horai.tracking.io.writing.WriteRefused)

A new content that fails the schema named by its key \_schema.

<a id="horai.tracking.io.writing.RecordNotFoundError"></a>

### *exception* horai.tracking.io.writing.RecordNotFoundError

Bases: [`WriteRefused`](#horai.tracking.io.writing.WriteRefused)

A file that does not hold the record named by its family and its key.

<a id="horai.tracking.io.writing.LayoutError"></a>

### *exception* horai.tracking.io.writing.LayoutError

Bases: [`WriteRefused`](#horai.tracking.io.writing.WriteRefused)

A file whose layout the writer cannot keep, or whose shape forbids the change.

<a id="horai.tracking.io.writing.read_original"></a>

### horai.tracking.io.writing.read_original(path)

Return the bytes of path, or None when no file lies there.

<a id="horai.tracking.io.writing.validate"></a>

### horai.tracking.io.writing.validate(path, text, schemas)

Parse text with the YAML reader of tracking, validate it against the schema that its key
\_schema names, and return the parsed content.

* **Raises:**
  [**InvalidResultError**](#horai.tracking.io.writing.InvalidResultError) – If the text does not parse, names no schema of horai, or fails that schema.

<a id="horai.tracking.io.writing.replace_file"></a>

### horai.tracking.io.writing.replace_file(path, original, text)

Replace path by text through a temporary file in the same folder and a rename.

The temporary file takes the permissions of the file that it replaces, or, for a new file, the
permissions that the umask of the process gives to a file that it creates, since mkstemp
creates its temporary file readable by its owner alone. Immediately before the
rename, the file is read again and compared with original, the bytes first read, or None
when the file was absent. An edit saved between that read and the rename is not detected.

* **Raises:**
  [**FileChangedError**](#horai.tracking.io.writing.FileChangedError) – If the file changed or was removed since its first read, or exists although it was
      absent. The file is left unchanged, and the temporary file is removed.

<a id="horai.tracking.io.writing.append_entry"></a>

### horai.tracking.io.writing.append_entry(path, header, line, schemas, \*, refusal=<class 'horai.tracking.io.writing.LayoutError'>, expected=<object object>)

Append line to the list entries of path, which must be the last key of the file.

An absent file is created with header, which ends with the key entries. An empty flow list
entries: [] becomes a block list. The new content must parse back with one more entry, equal
to expected when it is given, and must pass its schema before it replaces the file.

* **Raises:**
  [**WriteRefused**](#horai.tracking.io.writing.WriteRefused) – An instance of refusal when the list entries is not the last key of the file, or when
      the result does not read back with one more entry equal to expected;
      InvalidResultError when the result fails its schema; FileChangedError when the file
      changed since its read.

<a id="module-horai.tracking.io.clock_writer"></a>

<a id="clock-writer"></a>

### Clock writer

Writing of clock entries, the marks of the start and of the stop of work.

An entry is appended as one line to the list entries of the clock file of its month, so that the
rest of the file, comments included, is left as written. The new content is parsed back, must hold
one more entry and pass the schema of a clock log, and replaces the file through a temporary file
and a rename in the same folder, unless the file changed since it was read, as writing states.

<a id="horai.tracking.io.clock_writer.ClockFileError"></a>

### *exception* horai.tracking.io.clock_writer.ClockFileError

Bases: [`LayoutError`](#horai.tracking.io.writing.LayoutError)

A clock file whose shape forbids an append, reported with the exit status 2.

<a id="horai.tracking.io.clock_writer.append_clock_entry"></a>

### horai.tracking.io.clock_writer.append_clock_entry(plan_folder, entry, \*, schemas=None)

Append entry to the clock file of its month, and return the path of that file.

schemas validates the result, and defaults to the schemas shipped with horai.

* **Raises:**
  * [**ClockFileError**](#horai.tracking.io.clock_writer.ClockFileError) – If the existing file does not end with its list entries, or if the result does not parse
        back with one more entry.
  * [**InvalidResultError**](#horai.tracking.io.writing.InvalidResultError) – If the result fails the schema of a clock log.
  * [**FileChangedError**](#horai.tracking.io.writing.FileChangedError) – If the file changed between its read and the rename, or was created meanwhile.

<a id="module-horai.tracking.io.capture_writer"></a>

<a id="capture-writer"></a>

### Capture writer

Writing of the capture files whose list entries holds one line of text per entry.

The inbox receives the work that arises during a block, one line of authored text per entry. An
entry is appended as one line to the list entries of the file, in the form of the clock entries,
so that the rest of the file, comments included, is left as written. The text is written as a YAML
scalar that reads back as the same string: plain when every YAML reader reads the plain form alike,
a day or a moment included, and quoted otherwise, such as a text that holds `: `` or `` #`,
starts with `-` or `{`, or reads as a boolean or a null.

<a id="horai.tracking.io.capture_writer.INBOX_PLACE"></a>

### horai.tracking.io.capture_writer.INBOX_PLACE *= 'capture/inbox.yml'*

The place of the inbox in the central folder of a plan.

<a id="horai.tracking.io.capture_writer.append_text_entry"></a>

### horai.tracking.io.capture_writer.append_text_entry(path, schema_id, text, \*, schemas=None)

Append text as one line to the list entries of the capture file path, of the format
schema_id, and create the file with its key \_schema when it is absent.

* **Raises:**
  * [**InvalidResultError**](#horai.tracking.io.writing.InvalidResultError) – If text is empty or holds a line break, since an entry is one line of text, or if the
        result fails the schema schema_id.
  * [**LayoutError**](#horai.tracking.io.writing.LayoutError) – If the list entries is not the last key of the file, or if the entry would not read back
        as text.
  * [**FileChangedError**](#horai.tracking.io.writing.FileChangedError) – If the file changed between its read and the rename, or was created meanwhile.

<a id="horai.tracking.io.capture_writer.append_inbox_entry"></a>

### horai.tracking.io.capture_writer.append_inbox_entry(plan_folder, text, \*, schemas=None)

Append text to the inbox of the plan whose central folder is plan_folder, and return the
path of the inbox. The errors are those of append_text_entry.

<a id="module-horai.tracking.io.event_writer"></a>

<a id="event-writer"></a>

### Event writer

Writing of the events of a record: one event appended to the list events of a task, of a work
package or of a record of output.

The file is one that the author also edits in a text editor, so the writer changes only the list
events of the record and keeps the rest of the file byte for byte. It reads and rewrites the file
through ruamel.yaml in round-trip mode, which keeps the comments and the layout, with the quotes
of the file, a width that never folds a line, and the indentation of the file, guessed from its
text. The new event takes the style of its siblings, a flow or a block mapping, and writes each
day and each moment as the siblings write them, unquoted.

A record lies in its file as follows:

- a task at tasks/<key> of a store of actions, or at work_packages/<wp>/tasks/<key>;
- a work package at work_packages/<key> of a store of actions;
- a deliverable, an asset or an endeavor record as the top-level mapping of its own file, whose
  field id is the key of the record.

A record without a list events receives the key events as its last key, a block list of flow
mappings, or a flow list inside a record written as one flow mapping.

Before the replacement, three guards compare the new content with the text read. The new text must
be the text read with one contiguous insertion, which lies within the record: whole lines, or a
part of the one line that holds a flow list events or a flow record. The new content must read
back, through the YAML reader of tracking, as the content read with the one event appended. The
new content must pass the schema of its file. Each layout that ruamel.yaml cannot keep therefore
draws a refusal, never a silent rewrite.

<a id="horai.tracking.io.event_writer.FORMATS"></a>

### horai.tracking.io.event_writer.FORMATS *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[Family](#horai.tracking.formats.Family), [str](https://docs.python.org/3/builtins/stdtypes.html#str)]* *= mappingproxy({<Family.TASK: 'task'>: 'horai:actions@1', <Family.WORK_PACKAGE: 'work-package'>: 'horai:actions@1', <Family.DELIVERABLE: 'deliverable'>: 'horai:deliverable@1', <Family.ASSET: 'asset'>: 'horai:asset@1', <Family.ENDEAVOR: 'endeavor'>: 'horai:endeavor@1'})*

The families whose records receive events, each with the format of the file that holds it.

<a id="horai.tracking.io.event_writer.DEFAULT_INDENTATION"></a>

### horai.tracking.io.event_writer.DEFAULT_INDENTATION *= (2, 4, 2)*

the indentation of a nested mapping, of
the content of a block list, and of its dash, as the stores of the fixtures write them.

* **Type:**
  The indentation of a file that states none of its own

<a id="horai.tracking.io.event_writer.Location"></a>

### horai.tracking.io.event_writer.Location

The keys that lead from the top of a file to a record; empty for a record of output.

alias of [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), …]

<a id="horai.tracking.io.event_writer.append_event"></a>

### horai.tracking.io.event_writer.append_event(path, family, key, event, \*, schemas=None)

Append event to the list events of the record of family and key in the file path.

* **Parameters:**
  * **path** (*Path*) – The absolute path of the file, which may lie in any repository of the plan; the writer
    resolves nothing itself.
  * **family** ([*Family*](#horai.tracking.formats.Family)) – A task, a work package, a deliverable, an asset or an endeavor record.
  * **key** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str)) – The key of the record: its key in the store, or the field id of a record of output.
  * **event** (*Mapping* *[*[*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *,* *Any* *]*) – The event, such as `{"event": "completed", "on": "2026-12-31"}`, whose values are those
    that the YAML reader of tracking reads: strings for a day and for a moment.
  * **schemas** ([*SchemaSet*](#horai.tracking.io.schemas.SchemaSet) *|* *None*) – The validators of the result; the schemas shipped with horai by default.
* **Raises:**
  * [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – If family names no family whose records receive events.
  * [**RecordNotFoundError**](#horai.tracking.io.writing.RecordNotFoundError) – If the file is absent, its format holds no record of family, or it holds no record of
        key, or several.
  * [**LayoutError**](#horai.tracking.io.writing.LayoutError) – If the file cannot be read, or if the new text would change a line beyond the insertion of
        the event, or would not read back as the content read with the event appended.
  * [**InvalidResultError**](#horai.tracking.io.writing.InvalidResultError) – If the new content fails the schema of the file.
  * [**FileChangedError**](#horai.tracking.io.writing.FileChangedError) – If the file changed between its read and the rename.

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

#### origins *: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Family](#horai.tracking.formats.Family), [str](https://docs.python.org/3/builtins/stdtypes.html#str)], [Origin](#horai.tracking.loader.Origin)]*

The origin of each record of plan, and of each intermediate output that a task of plan
creates, which lies in the file of that task.

<a id="horai.tracking.loader.LoadedPlan.excluded"></a>

#### excluded *: [frozenset](https://docs.python.org/3/builtins/stdtypes.html#frozenset)[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Family](#horai.tracking.formats.Family), [str](https://docs.python.org/3/builtins/stdtypes.html#str)]]* *= frozenset({})*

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
  * **configuration** ([*Configuration*](#horai.tracking.io.config.Configuration)) – The resolved configuration: the central folder, the roots with their exclusions, the
    global exclusions and the name of the stores of actions.
  * **schemas** ([*SchemaSet*](#horai.tracking.io.schemas.SchemaSet)) – Validators of the formats.
* **Returns:**
  The records of the valid files, with the origin of each record and the keys of the
  excluded records, and the issues: a warning for each missing root and for each file of a
  format not read, an error for each file that cannot be read, that names an unknown format
  of horai or that fails its schema, and for each holder of a shared key.
* **Return type:**
  [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[LoadedPlan](#horai.tracking.loader.LoadedPlan), [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Issue](#horai.tracking.issues.Issue)]]

<a id="horai.tracking.loader.clock_repository"></a>

### horai.tracking.loader.clock_repository(configuration)

Return the identifier of the repository of the clock logs of a plan, from which the target of
a clock entry resolves; None when that repository has no identity.

The repository is derived as load_plan derives it for each clock log, also before the folder
of the clock logs holds a file. An identity that cannot be derived gives None, and load_plan
reports it.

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
The last completion is the day of the last event completed in the order of the list events, and
only a last event dropped ends the task, as the status of a record reads its last event alone.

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

Return the day of the last event completed in the order of the list, or None.

The answer is None when the list holds no event completed, and when its last event
completed states neither on nor at, even if an earlier one states a day.

### Examples

```pycon
>>> events = [Event(event=EventName.COMPLETED, on=date(2026, 12, 21)),
...           Event(event=EventName.REOPENED, on=date(2026, 12, 28))]
>>> last_completion(events)
datetime.date(2026, 12, 21)
>>> last_completion([*events, Event(event=EventName.COMPLETED)]) is None
True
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

The last event completed of the task states neither on nor at, so no opening is
computed.

<a id="horai.tracking.recurrence.Opening.DROPPED"></a>

#### DROPPED *= 'dropped'*

The last event of the task is dropped, which ends it, so no opening is computed.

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

The day of the last event completed; None when the task records none, or when that
event states no day.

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

<a id="module-horai.tracking.placement"></a>

<a id="placement"></a>

## Placement

Placement of a task in a loaded plan: its work package, its family and the repository of its file.

A task lies in a work package, among the loose tasks of a store, or in the archive. The computed
values of tracking read that placement to find the parent of a task and the repository from which
its targets resolve.

<a id="horai.tracking.placement.plan_tasks"></a>

### horai.tracking.placement.plan_tasks(plan)

Return every task of a plan: the loose tasks, the tasks of the work packages and the tasks
of the archive.

### Examples

```pycon
>>> plan = Plan(tasks={"t": Task(key="t")}, archive={"a": Task(key="a")})
>>> [task.key for task in plan_tasks(plan)]
['t', 'a']
```

<a id="horai.tracking.placement.work_package_of"></a>

### horai.tracking.placement.work_package_of(plan, task_key)

Return the work package that holds the task task_key, or None for a loose task.

### Examples

```pycon
>>> plan = Plan(work_packages={"p": WorkPackage(key="p", tasks={"t": Task(key="t")})})
>>> work_package_of(plan, "t").key, work_package_of(plan, "other")
('p', None)
```

<a id="horai.tracking.placement.task_family"></a>

### horai.tracking.placement.task_family(plan, task_key)

Return the family of a task: archived-task for a task of the archive, task otherwise.

### Examples

```pycon
>>> task_family(Plan(archive={"a": Task(key="a")}), "a")
<Family.ARCHIVED_TASK: 'archived-task'>
```

<a id="horai.tracking.placement.task_repository"></a>

### horai.tracking.placement.task_repository(loaded, task_key)

Return the repository of the file that holds a task; None when the plan records no origin
for it, or when that repository has no identity.

<a id="module-horai.tracking.status"></a>

<a id="status"></a>

## Status

Status of a record and of a member, computed from the records of tracking alone.

The status of a task, a work package, an endeavor record, a deliverable and an asset is the name of
the last event of its list events, in the order of that list, and created for an empty list.
The dates of the events play no part, so a list whose dates run against its order still gives the
name of its last entry. A recorded event reopened is such a last event.

A recurring task whose last event is completed reads its rule of recurrence, through the answer
of reopening, on the day asked:

- a rule that has opened the task again gives reopened;
- a rule still pending gives completed;
- a last completion without a day gives reopened, marked as an undated completion;
- a rule that the input does not resolve leaves the task open: reopened, marked as an unresolved
  rule.

The marks are read by the warnings of horai check; this module emits no issue.

A member has left once its left_at is not later than the moment asked, and is active otherwise.

<a id="horai.tracking.status.EventRecord"></a>

### horai.tracking.status.EventRecord *: [TypeAlias](https://docs.python.org/3/library/typing.html#typing.TypeAlias)* *= horai.tracking.records.work.WorkPackage | horai.tracking.records.outputs.EndeavorRecord | horai.tracking.records.outputs.Deliverable | horai.tracking.records.outputs.Asset*

A record other than a task whose status is read from its events.

<a id="horai.tracking.status.StatusMark"></a>

### *class* horai.tracking.status.StatusMark

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

Why the status of a recurring task departs from its last event completed.

<a id="horai.tracking.status.StatusMark.UNDATED_COMPLETION"></a>

#### UNDATED_COMPLETION *= 'undated-completion'*

The last event completed states neither on nor at.

<a id="horai.tracking.status.StatusMark.UNRESOLVED_RULE"></a>

#### UNRESOLVED_RULE *= 'unresolved-rule'*

The input of recurrence gives no series for the key of the rule.

<a id="horai.tracking.status.RecordStatus"></a>

### *class* horai.tracking.status.RecordStatus(value, mark=None, reopening=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The status of a record on one day.

<a id="horai.tracking.status.RecordStatus.value"></a>

#### value *: [EventName](#horai.tracking.records.events.EventName)*

the name of the last event, created for an empty list, or reopened for a
recurring task that its rule keeps open.

* **Type:**
  The status

<a id="horai.tracking.status.RecordStatus.mark"></a>

#### mark *: [StatusMark](#horai.tracking.status.StatusMark) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For a recurring task, why its status departs from its last event completed.

<a id="horai.tracking.status.RecordStatus.reopening"></a>

#### reopening *: [Reopening](#horai.tracking.recurrence.Reopening) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For a recurring task whose last event is completed, the answer of its rule.

<a id="horai.tracking.status.last_event"></a>

### horai.tracking.status.last_event(events)

Return the name of the last event in the order of the list, or created for an empty list.

### Examples

```pycon
>>> last_event(()) is EventName.CREATED
True
>>> last_event([Event(event=EventName.DROPPED, on=date(2026, 12, 20)),
...             Event(event=EventName.COMPLETED, on=date(2026, 12, 1))])
<EventName.COMPLETED: 'completed'>
```

<a id="horai.tracking.status.record_status"></a>

### horai.tracking.status.record_status(record)

Return the status of a work package, an endeavor record, a deliverable or an asset.

### Examples

```pycon
>>> package = WorkPackage(key="p", events=(Event(event=EventName.REDUCED),))
>>> record_status(package).value
<EventName.REDUCED: 'reduced'>
```

<a id="horai.tracking.status.task_status"></a>

### horai.tracking.status.task_status(task, starts, day)

Return the status of a task of a store or of the archive on day.

* **Parameters:**
  * **task** ([*Task*](#horai.tracking.records.work.Task)) – The task.
  * **starts** ([*PeriodStarts*](#horai.tracking.recurrence.PeriodStarts)) – The input of recurrence, read only for a recurring task whose last event is completed;
    its series cover the days from the last completion of the task to day.
  * **day** ([*datetime.date*](https://docs.python.org/3/library/datetime.html#datetime.date)) – The day asked.

### Examples

```pycon
>>> task = Task(key="t", recurs="week", events=(
...     Event(event=EventName.COMPLETED, on=date(2026, 12, 21)),))
>>> starts = calendar_period_starts(date(2026, 12, 21), date(2026, 12, 31))
>>> task_status(task, starts, date(2026, 12, 27)).value
<EventName.COMPLETED: 'completed'>
>>> task_status(task, starts, date(2026, 12, 28)).value
<EventName.REOPENED: 'reopened'>
```

<a id="horai.tracking.status.default_period_starts"></a>

### horai.tracking.status.default_period_starts(tasks, day)

Return the default input of recurrence that the tasks need on day.

The calendar series run from the earliest last completion of the recurring tasks, or from
day when none is dated or earlier, to day.

### Examples

```pycon
>>> task = Task(key="t", recurs="P1D", events=(
...     Event(event=EventName.COMPLETED, on=date(2026, 12, 28)),))
>>> default_period_starts([task], date(2026, 12, 31)).of("D")[0]
datetime.date(2026, 12, 28)
```

<a id="horai.tracking.status.MemberStatus"></a>

### *class* horai.tracking.status.MemberStatus

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

Whether a member of the team is active or has left.

<a id="horai.tracking.status.MemberStatus.ACTIVE"></a>

#### ACTIVE *= 'active'*

<a id="horai.tracking.status.MemberStatus.LEFT"></a>

#### LEFT *= 'left'*

<a id="horai.tracking.status.member_status"></a>

### horai.tracking.status.member_status(member, moment)

Return the status of a member at moment, a moment with the offset of its time zone.

The member has left once its left_at is not later than moment; joined_at is not read.

### Examples

```pycon
>>> from datetime import timedelta, timezone
>>> paris = timezone(timedelta(hours=1))
>>> member = Member(key="coder", name="Coder", joined_at=datetime(2026, 12, 1, tzinfo=paris),
...                 left_at=datetime(2026, 12, 15, 18, tzinfo=paris))
>>> member_status(member, datetime(2026, 12, 15, 17, tzinfo=paris))
<MemberStatus.ACTIVE: 'active'>
>>> member_status(member, datetime(2026, 12, 15, 18, tzinfo=paris))
<MemberStatus.LEFT: 'left'>
```

<a id="module-horai.tracking.readiness"></a>

<a id="readiness"></a>

## Readiness

Readiness and waiting of a task, and the completion of a named record for its dependents.

A record named by an entry of depends_on counts as completed by its family alone:

- a task, of a store or of the archive, once its status is completed or dropped, so a recurring
  task that its rule opened again counts as open;
- a work package once its status is completed or dropped, so reduced and paused leave it
  open;
- a wait once its received_on is set and not later than the day;
- an intermediate output once its producing task has the status completed;
- a one-shot deliverable or an endeavor record once its last event is completed or dropped, as a
  work package;
- a standing deliverable or an asset once its events include released, whatever follows;
- a record supplied by planning once its completed_on is set and not later than the day;
- an excluded or missing target never.

A task is ready once every entry of its own depends_on, and of the depends_on of its work
package, counts as completed, once its ready_from, when stated, is not later than the day, and
while neither the task nor its work package has the status paused. The event resumed ends the
pause, since the status is read from the last event alone. A paused work package stays open for its
dependents, as the rule of completion above states. A task is waiting from the sent_on of its
request, inclusive, until the wait that request.wait names records received_on. The waiting is
a value apart from the readiness, and does not enter it.

An open task awaits a response when it is waiting, depends on a wait that records no received_on
up to the day, or depends on an open task of the same work package that meets one of these
conditions. A work package is waiting when it holds an open waiting task, and when each of its open
tasks awaits a response. An open task is a task whose status is neither completed nor dropped.

<a id="horai.tracking.readiness.CLOSED"></a>

### horai.tracking.readiness.CLOSED *= frozenset({EventName.COMPLETED, EventName.DROPPED})*

The statuses of a task, a work package, a one-shot deliverable or an endeavor record that
release its dependents.

<a id="horai.tracking.readiness.completed_for_dependents"></a>

### horai.tracking.readiness.completed_for_dependents(resolution, starts, day)

Whether the record that a target designates counts as completed for its dependents on day.

* **Parameters:**
  * **resolution** ([*Resolution*](#horai.tracking.resolution.Resolution)) – The resolution of the target on of an entry of depends_on.
  * **starts** ([*PeriodStarts*](#horai.tracking.recurrence.PeriodStarts)) – The input of recurrence, read for a recurring task whose last event is completed.
  * **day** ([*datetime.date*](https://docs.python.org/3/library/datetime.html#datetime.date)) – The day asked.

### Examples

```pycon
>>> from anagraphe_read import Target
>>> wait = Wait(key="reply", expects="A reply", received_on=date(2026, 12, 22))
>>> found = Resolution(Target(id="reply"), None, Status.FOUND,
...                    Named(Family.WAIT, "reply", None, wait))
>>> completed_for_dependents(found, PeriodStarts(), date(2026, 12, 21))
False
>>> completed_for_dependents(found, PeriodStarts(), date(2026, 12, 22))
True
```

<a id="horai.tracking.readiness.BlockingEntry"></a>

### *class* horai.tracking.readiness.BlockingEntry(dependency, resolution, work_package=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

An entry of depends_on whose record does not count as completed.

<a id="horai.tracking.readiness.BlockingEntry.dependency"></a>

#### dependency *: [Dependency](#horai.tracking.records.work.Dependency)*

The entry as written.

<a id="horai.tracking.readiness.BlockingEntry.resolution"></a>

#### resolution *: [Resolution](#horai.tracking.resolution.Resolution)*

an open record, an excluded key or a missing record.

* **Type:**
  The resolution of its target

<a id="horai.tracking.readiness.BlockingEntry.work_package"></a>

#### work_package *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The key of the work package that states the entry; None for an entry of the task itself.

<a id="horai.tracking.readiness.PauseMark"></a>

### *class* horai.tracking.readiness.PauseMark

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

Which paused record holds a task back, whatever the entries of its depends_on.

<a id="horai.tracking.readiness.PauseMark.TASK"></a>

#### TASK *= 'task'*

The task itself has the status paused.

<a id="horai.tracking.readiness.PauseMark.WORK_PACKAGE"></a>

#### WORK_PACKAGE *= 'work-package'*

The work package of the task has the status paused.

<a id="horai.tracking.readiness.Readiness"></a>

### *class* horai.tracking.readiness.Readiness(blocking=(), not_before=None, paused=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The readiness of a task on one day.

<a id="horai.tracking.readiness.Readiness.blocking"></a>

#### blocking *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[BlockingEntry](#horai.tracking.readiness.BlockingEntry), ...]* *= ()*

those of the task, then those of its work
package, each in the order of the entries.

* **Type:**
  The entries of depends_on that block the task

<a id="horai.tracking.readiness.Readiness.not_before"></a>

#### not_before *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The ready_from of the task, when it is later than the day asked.

<a id="horai.tracking.readiness.Readiness.paused"></a>

#### paused *: [PauseMark](#horai.tracking.readiness.PauseMark) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

the task itself, else its work package; None
when neither has the status paused.

* **Type:**
  The paused record that holds the task back

<a id="horai.tracking.readiness.Readiness.ready"></a>

#### *property* ready *: [bool](https://docs.python.org/3/builtins/functions.html#bool)*

Whether no entry blocks the task, its ready_from is reached, and neither the task nor
its work package is paused.

<a id="horai.tracking.readiness.readiness"></a>

### horai.tracking.readiness.readiness(task, loaded, index, starts, day)

Return the readiness of a task on day, from the entries of its own depends_on, from
those of its work package, from its ready_from, and from the status of the task and of its
work package.

The entries of the task resolve from the repository of the file of the task, and the entries of
its work package from the repository of the file of the work package.

<a id="horai.tracking.readiness.WaitMark"></a>

### *class* horai.tracking.readiness.WaitMark

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

Why the wait of a sent request cannot be read, so that the task is held waiting.

<a id="horai.tracking.readiness.WaitMark.NO_WAIT"></a>

#### NO_WAIT *= 'no-wait'*

The request names no wait.

<a id="horai.tracking.readiness.WaitMark.UNRESOLVED_WAIT"></a>

#### UNRESOLVED_WAIT *= 'unresolved-wait'*

The target wait resolves to an excluded key or to no record.

<a id="horai.tracking.readiness.WaitMark.NOT_A_WAIT"></a>

#### NOT_A_WAIT *= 'not-a-wait'*

The target wait names a record of another family.

<a id="horai.tracking.readiness.Waiting"></a>

### *class* horai.tracking.readiness.Waiting(waiting, sent_on=None, wait=None, mark=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Whether a task awaits the response to its request on one day.

<a id="horai.tracking.readiness.Waiting.waiting"></a>

#### waiting *: [bool](https://docs.python.org/3/builtins/functions.html#bool)*

Whether the request is sent, on or before the day, and its wait records no received_on
up to the day.

<a id="horai.tracking.readiness.Waiting.sent_on"></a>

#### sent_on *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The day on which the request was sent; None for a task without a sent request.

<a id="horai.tracking.readiness.Waiting.wait"></a>

#### wait *: [Resolution](#horai.tracking.resolution.Resolution) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The resolution of the target wait of the request; None when the request names none.

<a id="horai.tracking.readiness.Waiting.mark"></a>

#### mark *: [WaitMark](#horai.tracking.readiness.WaitMark) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For a sent request, why its wait cannot be read.

<a id="horai.tracking.readiness.waiting"></a>

### horai.tracking.readiness.waiting(task, loaded, index, day)

Return whether a task awaits the response to its request on day.

A task without a request, or whose request is not sent by day, is not waiting. A sent request
whose wait cannot be read keeps the task waiting, with a mark.

<a id="horai.tracking.readiness.awaits_response"></a>

### horai.tracking.readiness.awaits_response(task, loaded, index, starts, day)

Return whether a task awaits a response on day, by the rule on the waiting.

An open task awaits a response when it is waiting, or when it depends on a wait that records no
received_on up to the day, or on an open task of the same work package that awaits a
response. A task whose status is completed or dropped awaits none.

<a id="horai.tracking.readiness.work_package_waiting"></a>

### horai.tracking.readiness.work_package_waiting(package, loaded, index, starts, day)

Return whether a work package awaits a response on day.

The work package is waiting when it holds an open waiting task, and when each of its open tasks
is waiting, depends on a wait that records no received_on up to the day, or depends on a task
of the same work package that meets one of these conditions. A dependency cycle among its tasks
ends the search, so that a task on the cycle meets no condition through it.

<a id="module-horai.tracking.performers"></a>

<a id="performers"></a>

## Performers

Performers of a task, computed from its events: the author, the assignee and the acknowledgement.

- The author is the actor by of the event created, and the user for a task without that event.
- The assignee is the performer to of the last event delegated, and the author for a task never
  delegated.
- The acknowledgement is the value as of the last event acknowledged, and none for a task never
  acknowledged.

A performer keeps the key of its map as written; whether the team or the file of the parties
declares that key is a check of horai check.

<a id="horai.tracking.performers.USER"></a>

### horai.tracking.performers.USER *= 'user'*

The value of by that names the user.

<a id="horai.tracking.performers.author"></a>

### horai.tracking.performers.author(task)

Return the author of a task: the actor by of its first event created, or the user.

An event created without by, or with by: user, names the user.

### Examples

```pycon
>>> from horai.tracking.records.events import Event
>>> author(Task(key="t", events=(Event(event=EventName.CREATED, by="coder"),)))
Performer(member='coder', party=None)
>>> author(Task(key="t")).is_user
True
```

<a id="horai.tracking.performers.assignee"></a>

### horai.tracking.performers.assignee(task)

Return the assignee of a task: the performer to of its last event delegated, or its
author.

### Examples

```pycon
>>> from horai.tracking.records.events import Event
>>> task = Task(key="t", events=(
...     Event(event=EventName.DELEGATED, to=Performer(member="coder")),
...     Event(event=EventName.DELEGATED, to=Performer(party="colleague-b"))))
>>> assignee(task)
Performer(member=None, party='colleague-b')
```

<a id="horai.tracking.performers.acknowledgement"></a>

### horai.tracking.performers.acknowledgement(task)

Return the acknowledgement of a task: the value as of its last event acknowledged, or
None.

<a id="module-horai.tracking.target_output"></a>

<a id="target-output"></a>

## Target output

Target output of a work package and of a task: the output to which their hours are charged.

The rules read the field serves, resolved through the index of the named records from the
repository of the record that states it:

- a work package that names a deliverable or an asset has that output as its target output;
- a work package that names an endeavor record has the standing output that the endeavor names in
  its own serves;
- a work package of the overhead has its own management output, which has no record;
- a task of a work package takes the target output of its work package, whatever it states itself;
- a loose task, of a store or of the archive, applies the rules of a work package to its own
  serves;
- a record without serves, or whose serves or endeavor does not resolve to a record, has no
  target output.

A serves that resolves to a record of another family, such as a task, gives no target output
either. Each departure from a resolved output carries a mark, which the warnings of horai check
read; this module emits no issue.

<a id="horai.tracking.target_output.OUTPUT_FAMILIES"></a>

### horai.tracking.target_output.OUTPUT_FAMILIES *= frozenset({Family.ASSET, Family.DELIVERABLE})*

The families of a record that is a target output.

<a id="horai.tracking.target_output.ManagementOutput"></a>

### *class* horai.tracking.target_output.ManagementOutput(family, key)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The management output of work for the overhead, which has no record: the output of the work
package, or of the loose task, that states serves: overhead.

<a id="horai.tracking.target_output.ManagementOutput.family"></a>

#### family *: [Family](#horai.tracking.formats.Family)*

a work package, a task or an archived task.

* **Type:**
  The family of the record whose output it is

<a id="horai.tracking.target_output.ManagementOutput.key"></a>

#### key *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The identifier of the work package or of the loose task whose output it is.

<a id="horai.tracking.target_output.OutputMark"></a>

### *class* horai.tracking.target_output.OutputMark

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

Why a record that states serves has no target output.

<a id="horai.tracking.target_output.OutputMark.UNRESOLVED_SERVES"></a>

#### UNRESOLVED_SERVES *= 'unresolved-serves'*

The target of serves resolves to an excluded key or to no record.

<a id="horai.tracking.target_output.OutputMark.SERVES_OTHER_FAMILY"></a>

#### SERVES_OTHER_FAMILY *= 'serves-other-family'*

The target of serves names a record that is neither an output nor an endeavor record.

<a id="horai.tracking.target_output.OutputMark.UNRESOLVED_ENDEAVOR"></a>

#### UNRESOLVED_ENDEAVOR *= 'unresolved-endeavor'*

The serves of the endeavor record named resolves to an excluded key or to no record.

<a id="horai.tracking.target_output.OutputMark.ENDEAVOR_SERVES_OTHER_FAMILY"></a>

#### ENDEAVOR_SERVES_OTHER_FAMILY *= 'endeavor-serves-other-family'*

The serves of the endeavor record named names a record that is not an output.

<a id="horai.tracking.target_output.TargetOutput"></a>

### *class* horai.tracking.target_output.TargetOutput(output, mark=None, resolution=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The target output of a work package or of a task; output is None when it has none.

<a id="horai.tracking.target_output.TargetOutput.output"></a>

#### output *: [Named](#horai.tracking.resolution.Named) | [ManagementOutput](#horai.tracking.target_output.ManagementOutput) | [None](https://docs.python.org/3/builtins/constants.html#None)*

The deliverable or the asset, as the index names it, or the management output; None for a
record without a parent or whose parent does not resolve to an output.

<a id="horai.tracking.target_output.TargetOutput.mark"></a>

#### mark *: [OutputMark](#horai.tracking.target_output.OutputMark) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

For a record that states serves and has no target output, why it has none.

<a id="horai.tracking.target_output.TargetOutput.resolution"></a>

#### resolution *: [Resolution](#horai.tracking.resolution.Resolution) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

the serves of the record, or of the
endeavor record that it names; None for the overhead and for a record without serves.

* **Type:**
  The resolution of the target that decided the answer

<a id="horai.tracking.target_output.work_package_output"></a>

### horai.tracking.target_output.work_package_output(package, loaded, index)

Return the target output of a work package.

### Examples

```pycon
>>> from horai.tracking.records.plan import Plan
>>> package = WorkPackage(key="p", serves=Overhead.OVERHEAD)
>>> loaded = LoadedPlan(Plan(work_packages={"p": package}), {})
>>> str(work_package_output(package, loaded, NameIndex(loaded)).output)
'overhead/p'
```

<a id="horai.tracking.target_output.task_output"></a>

### horai.tracking.target_output.task_output(task, loaded, index)

Return the target output of a task: that of its work package, or, for a loose task of a
store or of the archive, the output that its own serves gives.

<a id="module-horai.tracking.time_spent"></a>

<a id="time-spent"></a>

## Time spent

Time spent, computed from the clock entries of every clock log and stored nowhere.

The entries of every clock log are merged and sorted by their moment. A start opens a span on its
target, which the next clock entry closes, whether a stop or the start of another target. A
span still open runs until the moment given, when one is given, and is left out otherwise. A span
is split at each midnight, in the time zone of its start, to be summed per day.

The target of a span is a logical target, resolved through the index of the named records from the
repository of its clock log. It names a task, or a work package for work without a task. Each span
is charged:

- to its task, when it names a task;
- to its parent: the work package of the task, the work package that the entry names, or, for a
  loose task, the record that its serves names, or the overhead;
- to the target output of its task or of its work package.

A span whose target is excluded, missing, or names a record of another family enters the unresolved
time, under its target, so that no time is lost. The consumed of a work package sums the spans on
the work package and on its tasks over their whole life. On a task whose request holds a review
and whose wait records received_on, the time of verification sums the spans on the task whose
start, read as a date in its own time zone, is not earlier than received_on; a span counts whole
or not at all.

A period of days, both included, restricts every sum to the parts of the spans that fall on its
days, each span split at midnight in the time zone of its start, so that a report over a week
counts the time of that week alone. Whether a span counts as time of verification still reads the
day of its start, so that a span cut by the start of the period keeps its answer.

<a id="horai.tracking.time_spent.TASK_FAMILIES"></a>

### horai.tracking.time_spent.TASK_FAMILIES *= frozenset({Family.ARCHIVED_TASK, Family.TASK})*

The families of a task, which a clock entry names for work on that task.

<a id="horai.tracking.time_spent.RecordRef"></a>

### *class* horai.tracking.time_spent.RecordRef(family, key)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A record named by its family and its key, which identify it in a plan.

<a id="horai.tracking.time_spent.RecordRef.family"></a>

#### family *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The family of the record, as the index of the named records states it.

<a id="horai.tracking.time_spent.RecordRef.key"></a>

#### key *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The identifier of the record.

<a id="horai.tracking.time_spent.Parent"></a>

### horai.tracking.time_spent.Parent *: [TypeAlias](https://docs.python.org/3/library/typing.html#typing.TypeAlias)* *= horai.tracking.time_spent.RecordRef | horai.tracking.records.work.Overhead*

a work package, the record named by the serves of a loose task, or the
overhead.

* **Type:**
  The parent of a span

<a id="horai.tracking.time_spent.OutputRef"></a>

### horai.tracking.time_spent.OutputRef *: [TypeAlias](https://docs.python.org/3/library/typing.html#typing.TypeAlias)* *= horai.tracking.time_spent.RecordRef | horai.tracking.target_output.ManagementOutput*

a deliverable, an asset, or a management output.

* **Type:**
  The target output of a span

<a id="horai.tracking.time_spent.Span"></a>

### *class* horai.tracking.time_spent.Span(target, repository, start, end, running=False, recalled=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A period of work on one target, between a start and the next clock entry.

<a id="horai.tracking.time_spent.Span.target"></a>

#### target *: Target*

The logical target of the start, as written.

<a id="horai.tracking.time_spent.Span.repository"></a>

#### repository *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

The repository of the clock log that holds the start, from which the target resolves.

<a id="horai.tracking.time_spent.Span.start"></a>

#### start *: [datetime](https://docs.python.org/3/library/datetime.html#datetime.datetime)*

The moment of the start.

<a id="horai.tracking.time_spent.Span.end"></a>

#### end *: [datetime](https://docs.python.org/3/library/datetime.html#datetime.datetime)*

The moment of the next clock entry, or the moment given for a running span.

<a id="horai.tracking.time_spent.Span.running"></a>

#### running *: [bool](https://docs.python.org/3/builtins/functions.html#bool)* *= False*

Whether no clock entry closes the span yet.

<a id="horai.tracking.time_spent.Span.recalled"></a>

#### recalled *: [bool](https://docs.python.org/3/builtins/functions.html#bool)* *= False*

Whether the start is marked recalled.

<a id="horai.tracking.time_spent.Span.duration"></a>

#### *property* duration *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

The length of the span.

<a id="horai.tracking.time_spent.spans"></a>

### horai.tracking.time_spent.spans(loaded, moment=None)

Pair the clock entries of every clock log of the plan into spans, in the order of start.

* **Parameters:**
  * **loaded** ([*LoadedPlan*](#horai.tracking.loader.LoadedPlan)) – The loaded plan, whose clock logs hold the entries.
  * **moment** (*datetime* *|* *None*) – The end of a span still open, with the offset of its time zone; without it, an open span is
    left out.

<a id="horai.tracking.time_spent.split_by_day"></a>

### horai.tracking.time_spent.split_by_day(span)

Split a span at each midnight, in the time zone of its start.

### Examples

```pycon
>>> from datetime import timezone
>>> paris = timezone(timedelta(hours=1))
>>> span = Span(Target(id="t"), None, datetime(2026, 12, 29, 23, tzinfo=paris),
...             datetime(2026, 12, 30, 1, 30, tzinfo=paris))
>>> [(str(day), str(length)) for day, length in split_by_day(span)]
[('2026-12-29', '1:00:00'), ('2026-12-30', '1:30:00')]
```

<a id="horai.tracking.time_spent.Period"></a>

### *class* horai.tracking.time_spent.Period(first, last)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A span of days, both included, over which the time spent is summed.

### Examples

```pycon
>>> from datetime import timezone
>>> paris = timezone(timedelta(hours=1))
>>> span = Span(Target(id="t"), None, datetime(2026, 12, 27, 23, tzinfo=paris),
...             datetime(2026, 12, 28, 1, 30, tzinfo=paris))
>>> str(Period(date(2026, 12, 28), date(2027, 1, 3)).length(span))
'1:30:00'
```

<a id="horai.tracking.time_spent.Period.first"></a>

#### first *: [date](https://docs.python.org/3/library/datetime.html#datetime.date)*

The first day of the period.

<a id="horai.tracking.time_spent.Period.last"></a>

#### last *: [date](https://docs.python.org/3/library/datetime.html#datetime.date)*

The last day of the period, included.

<a id="horai.tracking.time_spent.Period.holds"></a>

#### holds(day)

Whether day falls within the period.

<a id="horai.tracking.time_spent.Period.length"></a>

#### length(span)

Return the part of span that falls on the days of the period, the span split at
each midnight in the time zone of its start.

<a id="horai.tracking.time_spent.Charge"></a>

### *class* horai.tracking.time_spent.Charge(span, resolution, record=None, parent=None, output=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Where the time of one span is charged.

<a id="horai.tracking.time_spent.Charge.span"></a>

#### span *: [Span](#horai.tracking.time_spent.Span)*

The span.

<a id="horai.tracking.time_spent.Charge.resolution"></a>

#### resolution *: [Resolution](#horai.tracking.resolution.Resolution)*

The resolution of the target of the span.

<a id="horai.tracking.time_spent.Charge.record"></a>

#### record *: [RecordRef](#horai.tracking.time_spent.RecordRef) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The task or the work package that the span names; None for unresolved time.

<a id="horai.tracking.time_spent.Charge.parent"></a>

#### parent *: [RecordRef](#horai.tracking.time_spent.RecordRef) | [Overhead](#horai.tracking.records.work.Overhead) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The parent of the span; None for unresolved time and for a loose task without a parent.

<a id="horai.tracking.time_spent.Charge.output"></a>

#### output *: [RecordRef](#horai.tracking.time_spent.RecordRef) | [ManagementOutput](#horai.tracking.target_output.ManagementOutput) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The target output of the span; None when its task or its work package has none.

<a id="horai.tracking.time_spent.TimeSpent"></a>

### *class* horai.tracking.time_spent.TimeSpent(loaded, index, moment=None, period=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The spans of a plan, each charged to its task, its parent and its target output.

* **Parameters:**
  * **loaded** ([*LoadedPlan*](#horai.tracking.loader.LoadedPlan)) – The loaded plan, whose clock logs hold the entries.
  * **index** ([*NameIndex*](#horai.tracking.resolution.NameIndex)) – The index of the named records, which resolves the target of each span.
  * **moment** (*datetime* *|* *None*) – The end of a span still open; without it, an open span is left out.
  * **period** ([*Period*](#horai.tracking.time_spent.Period) *|* *None*) – The days over which every sum counts the time; without it, the whole life of the plan.

<a id="horai.tracking.time_spent.TimeSpent.charges"></a>

#### charges *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Charge](#horai.tracking.time_spent.Charge), ...]*

The spans of the plan, in the order of start, each with its charge.

<a id="horai.tracking.time_spent.TimeSpent.by_task"></a>

#### by_task()

Return the time spent on each task, keyed by the identifier of the task.

<a id="horai.tracking.time_spent.TimeSpent.by_parent"></a>

#### by_parent()

Return the time spent under each parent; the time of a loose task without a parent is
left out.

<a id="horai.tracking.time_spent.TimeSpent.by_output"></a>

#### by_output()

Return the time spent for each target output; the time without one is left out.

<a id="horai.tracking.time_spent.TimeSpent.by_day"></a>

#### by_day()

Return the time spent on each day, in the time zone of the start of each span, the
unresolved time included.

<a id="horai.tracking.time_spent.TimeSpent.unresolved"></a>

#### unresolved()

Return the time of the spans whose target is excluded, missing or names a record of
another family than a task or a work package, keyed by the target with its repository.

<a id="horai.tracking.time_spent.TimeSpent.consumed"></a>

#### consumed(package)

Return the time spent on a work package and on its tasks over their whole life, or
over the period when one is given.

<a id="horai.tracking.time_spent.TimeSpent.verification"></a>

#### verification(task)

Return the time of verification of a task, or None when it has none.

A task has a time of verification when its request holds a review and the target wait
of that request resolves to a wait that records received_on. The time sums the spans on
the task whose start, read as a date in its own time zone, is not earlier than
received_on, each over the period when one is given.

<a id="horai.tracking.time_spent.TimeSpent.verifications"></a>

#### verifications()

Return the time of verification of every task that has one, keyed by its identifier.

<a id="module-horai.tracking.checks"></a>

<a id="checks"></a>

## Checks

The checks of tracking: every defect that horai check finds in the records of tracking.

check_tracking returns the issues of the loader, followed by the issues of each check below, in
the order of the list CHECKS. Each check reads only values of tracking, the day and the moment;
none reads the system clock, a file, the environment, or a value of planning. The moment is an
argument, which the command computes from its options. A warning never fails the check; an error
does.

The rules that the schema of a record states, such as the events that each kind of output admits,
are not checked again here, and neither are the defects that the loader reports: the duplicate
identifiers, the suffixes, the name of the stores and the files of planning.

<a id="horai.tracking.checks.Check"></a>

### horai.tracking.checks.Check

the issues that it finds in one context.

* **Type:**
  A check of tracking

alias of [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable)[[[`CheckContext`](#horai.tracking.checks.context.CheckContext)], [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator)[[`Issue`](#horai.tracking.issues.Issue)]]

<a id="horai.tracking.checks.CHECKS"></a>

### horai.tracking.checks.CHECKS *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Callable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable)[[[CheckContext](#horai.tracking.checks.context.CheckContext)], [Iterator](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator)[[Issue](#horai.tracking.issues.Issue)]], ...]* *= (<function check_unresolved_dependencies>, <function check_dependency_cycles>, <function check_unresolved_serves>, <function check_endeavor_serves>, <function check_recurrence>, <function check_completion_due>, <function check_request_dates>, <function check_request_wait>, <function check_derived_deliverables>, <function check_parties>, <function check_members>, <function check_assignees>, <function check_milestones>, <function check_task_start>, <function check_event_order>, <function check_stops>, <function check_clock_targets>)*

The checks of tracking, in the order in which their issues are reported.

<a id="horai.tracking.checks.check_tracking"></a>

### horai.tracking.checks.check_tracking(loaded, issues, day, moment)

Return the issues of the loader, followed by the issues of every check of tracking.

* **Parameters:**
  * **loaded** ([*LoadedPlan*](#horai.tracking.loader.LoadedPlan)) – The loaded plan.
  * **issues** (*Iterable* *[*[*Issue*](#horai.tracking.issues.Issue) *]*) – The issues that the loader reported on that plan, kept first and in their order.
  * **day** ([*datetime.date*](https://docs.python.org/3/library/datetime.html#datetime.date)) – The day of the check, which the status, the waiting and the reviews read.
  * **moment** ([*datetime.datetime*](https://docs.python.org/3/library/datetime.html#datetime.datetime)) – The moment of the check, with the offset of its time zone: the end of a span still open,
    and the moment at which the status of a member is read.

### Examples

```pycon
>>> from datetime import timedelta, timezone
>>> from horai.tracking.records.plan import Plan
>>> moment = datetime(2026, 12, 31, 12, tzinfo=timezone(timedelta(hours=1)))
>>> check_tracking(LoadedPlan(Plan(), {}), [], moment.date(), moment)
[]
```

<a id="module-horai.tracking.checks.context"></a>

<a id="context"></a>

### Context

The inputs shared by the checks of tracking, and the location of the issues that they report.

Every check reads one CheckContext: the loaded plan, the index of the named records, the input of
recurrence, the day and the moment, and the time spent computed from them. No check reads the
system clock, a file or the environment, so two runs on one context give the same issues.

An issue is located at the file that holds its record, read from the origins of the loaded plan,
and at the key of that record.

A field that names an excluded identifier draws the warning reference/excluded in every position,
a logical target, a party, a member or the target of a clock entry, since the loader excluded the
record that held the identifier, or every holder of a duplicate; excluded states that warning
once.

<a id="horai.tracking.checks.context.CheckContext"></a>

### *class* horai.tracking.checks.context.CheckContext(loaded, index, starts, day, moment, time)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The values that the checks of tracking read.

<a id="horai.tracking.checks.context.CheckContext.loaded"></a>

#### loaded *: [LoadedPlan](#horai.tracking.loader.LoadedPlan)*

The loaded plan, with the origin of each record.

<a id="horai.tracking.checks.context.CheckContext.index"></a>

#### index *: [NameIndex](#horai.tracking.resolution.NameIndex)*

The index of the named records, which resolves every logical target.

<a id="horai.tracking.checks.context.CheckContext.starts"></a>

#### starts *: [PeriodStarts](#horai.tracking.recurrence.PeriodStarts)*

The input of recurrence, read by the status of the recurring tasks.

<a id="horai.tracking.checks.context.CheckContext.day"></a>

#### day *: [date](https://docs.python.org/3/library/datetime.html#datetime.date)*

The day of the check.

<a id="horai.tracking.checks.context.CheckContext.moment"></a>

#### moment *: [datetime](https://docs.python.org/3/library/datetime.html#datetime.datetime)*

the end of a span still open, and the moment at which the status of
a member is read.

* **Type:**
  The moment of the check

<a id="horai.tracking.checks.context.CheckContext.time"></a>

#### time *: [TimeSpent](#horai.tracking.time_spent.TimeSpent)*

The spans of the plan up to moment, each charged to its task, parent and output.

<a id="horai.tracking.checks.context.CheckContext.issue"></a>

#### issue(rule, message, family, key, severity=Severity.ERROR)

Return an issue located at the file that holds the record key of family, and at
that key; the path is empty when the plan records no origin for the record.

<a id="horai.tracking.checks.context.records_with_events"></a>

### horai.tracking.checks.context.records_with_events(context)

Yield the family, the key and the events of every record that holds a list events: the
tasks, the work packages, the deliverables, the assets and the endeavor records.

<a id="horai.tracking.checks.context.excluded"></a>

### horai.tracking.checks.context.excluded(context, subject, field, identifier, consequence)

Return the warning reference/excluded on a field that names an excluded identifier.

The subject is the family and the key of the record whose field names the identifier, and
the issue is located at that record.

<a id="horai.tracking.checks.context.unresolved"></a>

### horai.tracking.checks.context.unresolved(context, resolution, subject, field, consequence)

Return the warning on a target that resolves to no record, or None for a target found.

The subject is the family and the key of the record whose field names the target. A
missing record draws reference/unresolved, an excluded key reference/excluded.

<a id="horai.tracking.checks.context.written"></a>

### horai.tracking.checks.context.written(target)

Return a logical target as the records write it.

### Examples

```pycon
>>> written(Target(repository="repo1", id="kernel-survey"))
'{repository: repo1, id: kernel-survey}'
```

<a id="module-horai.tracking.checks.references"></a>

<a id="references"></a>

### References

Checks of the references between the records of tracking.

- **Dependencies.** An entry of depends_on of a task or of a work package whose target resolves
  to no record draws a warning, since the dependency counts as not completed; the entries that
  resolve must form no cycle.
- **Parents.** A serves of a task, of a work package or of an endeavor record that resolves to no
  record draws a warning, since the record has no target output, and neither have the tasks and the
  work packages that serve an endeavor record without one; a serves that names a record of
  another family, and the serves of an endeavor record that names no standing output, draw a
  warning too.
- **Derived deliverables.** A derived_from names a deliverable, and the sources form no cycle;
  chains are admitted.
- **Parties and members.** A party named by its key is declared in the file of the parties, and a
  member named by an event is declared in the team file, or is user.
- **Milestones.** The milestone of a work package names a milestone of the roadmap of the record
  that its serves names.

Each target resolves from the repository of the file that states it. In every position, a field
that names an excluded identifier draws the warning reference/excluded, located at the record
that holds the field.

<a id="horai.tracking.checks.references.Node"></a>

### horai.tracking.checks.references.Node

its family and its key.

* **Type:**
  A record of the graph of dependencies

alias of [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

<a id="horai.tracking.checks.references.check_unresolved_dependencies"></a>

### horai.tracking.checks.references.check_unresolved_dependencies(context)

An entry of depends_on whose target is missing draws reference/unresolved, and one whose
key is excluded draws reference/excluded, both warnings.

<a id="horai.tracking.checks.references.check_dependency_cycles"></a>

### horai.tracking.checks.references.check_dependency_cycles(context)

The resolved entries of depends_on form no cycle; each cycle is an error
reference/cycle that names its records in order, located at its first record.

<a id="horai.tracking.checks.references.check_unresolved_serves"></a>

### horai.tracking.checks.references.check_unresolved_serves(context)

A loose task or a work package whose serves names a missing record draws
reference/unresolved, one that names an excluded identifier reference/excluded, and one
that names a record of another family output/serves; all three are warnings.

A task of a work package takes the target output of its work package, which is checked once,
on the work package.

<a id="horai.tracking.checks.references.check_endeavor_serves"></a>

### horai.tracking.checks.references.check_endeavor_serves(context)

The serves of an endeavor record that names a missing record draws reference/unresolved,
one that names an excluded identifier reference/excluded, and one that names a record other
than a standing deliverable or an asset output/serves; each is a warning located at the
endeavor record, whether or not a task or a work package serves that endeavor.

<a id="horai.tracking.checks.references.check_derived_deliverables"></a>

### horai.tracking.checks.references.check_derived_deliverables(context)

A derived_from that resolves to no record draws a warning, as an entry of depends_on
does; one that names a record other than a deliverable is an error reference/family; the
sources form no cycle, a deliverable derived from itself included, and each cycle is an error
reference/cycle.

<a id="horai.tracking.checks.references.check_parties"></a>

### horai.tracking.checks.references.check_parties(context)

A party named by its key is declared in settings/parties.yml; an occasional party, written
{name: …}, is exempt. An undeclared key is an error reference/party, and a key whose
entry the loader excluded draws the warning reference/excluded.

<a id="horai.tracking.checks.references.check_members"></a>

### horai.tracking.checks.references.check_members(context)

The field by of every event names user or a declared member, and to: {member: <key>}
names a declared member; a key absent from the team is an error reference/member, and a key
whose entry the loader excluded draws the warning reference/excluded.

<a id="horai.tracking.checks.references.check_milestones"></a>

### horai.tracking.checks.references.check_milestones(context)

The milestone of a work package names the id of a milestone in the roadmap of the record
that its serves names; a serves absent or overhead, a record without a roadmap, or an
id absent from it is an error reference/milestone. A serves that resolves to no record is
reported by check_unresolved_serves alone.

<a id="module-horai.tracking.checks.life"></a>

<a id="life"></a>

### Life

Checks of the life of the records of tracking: their status, their requests and their events.

- **Status.** A recurring task whose rule the input of recurrence does not resolve, and a recurring
  task whose last completion has no day, draw a warning, since each stays open.
- **Completion due.** A work package without acceptance criteria whose tasks are all closed, and a
  task whose review has accepted its output, draw a warning while the record lacks the event
  completed.
- **Requests.** The dates of a request follow its exchange: sent, received, accepted. A completed
  task whose review has accepted no output, and a sent request whose wait cannot be read, draw a
  warning.
- **Assignees.** An open task whose assignee is a member who has left at the moment of the check
  draws a warning, so that the user delegates the task again or drops it.
- **Events.** The first event started of a task is not later than its first session, and the days
  of the events of a record follow the order of its list.

<a id="horai.tracking.checks.life.check_recurrence"></a>

### horai.tracking.checks.life.check_recurrence(context)

A recurring task whose rule the input does not resolve draws status/unresolved-rule, and
one whose last event completed states neither on nor at draws
status/undated-completion; both are warnings.

A task whose last event is dropped has ended, so its rule is not reported.

<a id="horai.tracking.checks.life.check_completion_due"></a>

### horai.tracking.checks.life.check_completion_due(context)

A condition of completion that holds on a record that lacks a closing event draws the
warning status/completion-due:

- a work package without acceptance criteria that holds at least one task, all of them
  completed or dropped;
- a task whose review states an accepted_on not later than the day.

<a id="horai.tracking.checks.life.check_request_dates"></a>

### horai.tracking.checks.life.check_request_dates(context)

The dates of a request follow its exchange: sent_on is not later than the received_on of
its wait, and received_on is not later than the accepted_on of its review; a review that
accepts an output while the wait records no received_on breaks the order too. Each break is an
error request/dates. A completed task whose review states a test and no accepted_on draws
the warning request/review.

A comparison with received_on is made only when the target wait of the request resolves to
a wait.

<a id="horai.tracking.checks.life.check_request_wait"></a>

### horai.tracking.checks.life.check_request_wait(context)

A sent request whose wait cannot be read draws the warning request/wait, since the task is
held waiting until a wait records the response; a wait that names an excluded identifier draws
reference/excluded, as in every other position.

<a id="horai.tracking.checks.life.check_assignees"></a>

### horai.tracking.checks.life.check_assignees(context)

An open task, whose status is neither completed nor dropped on the day, whose assignee is
a declared member who has left at the moment of the check draws the warning member/left,
located at the task.

The assignee is read by the rule on performers: the performer of the last event delegated,
else the author. A member that the team does not declare is reported by check_members.

<a id="horai.tracking.checks.life.check_task_start"></a>

### horai.tracking.checks.life.check_task_start(context)

The first event started of a task whose day is later than the day of its first session
draws the warning task/started.

<a id="horai.tracking.checks.life.check_event_order"></a>

### horai.tracking.checks.life.check_event_order(context)

An event whose day is earlier than the day of the last dated event before it in the list
draws the warning events/order; the status reads the order of the list alone.

<a id="module-horai.tracking.checks.clock"></a>

<a id="clock"></a>

### Clock

Checks of the clock entries of every clock log of the plan.

- **Stops.** The entries of every clock log are merged and sorted by their moment, as the time spent
  pairs them. A stop that follows no start closes no running span, and draws a warning.
- **Targets.** Each start whose target does not resolve to a task or to a work package draws a
  warning that names its target, whatever the moment of the check; when the time spent counts a
  span for that entry, the warning names its time, which is unresolved time. A target that names an
  excluded identifier draws reference/excluded, as in every other position.

<a id="horai.tracking.checks.clock.TARGET_FAMILIES"></a>

### horai.tracking.checks.clock.TARGET_FAMILIES *= frozenset({Family.ARCHIVED_TASK, Family.TASK, Family.WORK_PACKAGE})*

a task, or a work package for work without a
task.

* **Type:**
  The families that the target of a start names

<a id="horai.tracking.checks.clock.check_stops"></a>

### horai.tracking.checks.clock.check_stops(context)

A stop that closes no running span draws the warning clock/stop, located at its log.

<a id="horai.tracking.checks.clock.check_clock_targets"></a>

### horai.tracking.checks.clock.check_clock_targets(context)

Each start whose target does not resolve to a task or to a work package draws a warning
located at its log, one per entry, whatever the moment of the check: reference/excluded for
an excluded identifier, clock/unresolved otherwise. When the time spent counts a span for the
entry, the message names its time.

A target that names an appointment falls here, since planning supplies the appointments.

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

<a id="id1"></a>

### Clock

<a id="module-horai.tracking.records.clock"></a>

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

<a id="horai.tracking.records.outputs.AGENT"></a>

### horai.tracking.records.outputs.AGENT *= 'agent'*

The value of reached_by that names the work of the agent; every other value is a party key.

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

AGENT, or the key of a party, as written.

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
