<a id="input-and-output"></a>

# Input and Output

<a id="module-horai.io.actions_writer"></a>

<a id="actions-writer"></a>

## Actions Writer

Writing of the milestone of a stage into the store of actions of a folder.

The milestone is appended to the mapping milestones of the store, created when absent. The
rest of the file, comments included, is left as written. The new content is parsed back, and must
hold the new milestone, before it replaces the file through a temporary file in the same folder.

<a id="horai.io.actions_writer.ActionsFileError"></a>

### *exception* horai.io.actions_writer.ActionsFileError

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)

A store of actions that the milestone cannot be appended to, with the exit status 2.

<a id="horai.io.actions_writer.milestone_entry"></a>

### horai.io.actions_writer.milestone_entry(milestone, stream)

Return the fields of the milestone of a stage, in the order of the form; its key is its
name.

### Examples

```pycon
>>> from horai.domain.records import Deliverable, Stage
>>> paper = Deliverable("ctx", "Geometry", "p", "paper", "active")
>>> entry = milestone_entry(StageMilestone("ctx-draft", paper, Stage("draft", "delivery"),
...                                        "routine", "inquiry"), "inquiry")
>>> entry["objective"], entry["status"]
('Draft of Geometry', 'open')
```

<a id="horai.io.actions_writer.append_stage_milestone"></a>

### horai.io.actions_writer.append_stage_milestone(store, milestone, stream)

Append the milestone of a stage to the store store, created when absent.

<a id="module-horai.io.clock_writer"></a>

<a id="clock-writer"></a>

## Clock Writer

Writing of clock entries, the only records that this increment of horai writes.

An entry is appended as one line to the list entries of the clock file of its month, so that the
rest of the file, comments included, is left as written. The new content is parsed back before it
replaces the file, through a temporary file and a rename in the same folder.

<a id="horai.io.clock_writer.ClockFileError"></a>

### *exception* horai.io.clock_writer.ClockFileError

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)

A clock file whose shape forbids an append, reported with the exit status 2.

<a id="horai.io.clock_writer.append_clock_entry"></a>

### horai.io.clock_writer.append_clock_entry(plan_folder, entry)

Append entry to the clock file of its month, and return the path of that file.

* **Raises:**
  [**ClockFileError**](#horai.io.clock_writer.ClockFileError) – If the existing file does not end with its list entries, or if the result does not parse
      back with one more entry.

<a id="module-horai.io.config"></a>

<a id="config"></a>

## Config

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

<a id="horai.io.config.TOOL"></a>

### horai.io.config.TOOL *= Tool(name='horai', extensions=('yml',), pyproject=False, stacked=False)*

the file `horai.yml` and the variable `HORAI_ROOT`.

* **Type:**
  Convention of Horai for Hodegos

<a id="horai.io.config.DEFAULT_ROOTS"></a>

### horai.io.config.DEFAULT_ROOTS *= ('.',)*

the root of the plan alone.

* **Type:**
  The roots of a configuration that states no key roots

<a id="horai.io.config.ConfigurationError"></a>

### *exception* horai.io.config.ConfigurationError

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)

A wrong command line or configuration, reported with the exit status 2.

<a id="horai.io.config.RecordRoot"></a>

### *class* horai.io.config.RecordRoot(path, exclude=(), missing=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A folder under which the records of the plan are found by their key \_schema.

<a id="horai.io.config.RecordRoot.path"></a>

#### path *: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path)*

The folder, resolved from the root of the plan.

<a id="horai.io.config.RecordRoot.exclude"></a>

#### exclude *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

Patterns of paths, relative to this folder, under which no record is sought, in addition to
the global list exclude of the configuration.

<a id="horai.io.config.RecordRoot.missing"></a>

#### missing *: [bool](https://docs.python.org/3/builtins/functions.html#bool)* *= False*

Whether the folder is absent on this machine, such as a repository not cloned there.

<a id="horai.io.config.Configuration"></a>

### *class* horai.io.config.Configuration(root, plan, timezone, path, record_roots=(), exclude=(), actions_file='TODO.yml')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The resolved configuration of one run.

<a id="horai.io.config.Configuration.root"></a>

#### root *: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path)*

Folder from which the paths of the configuration are resolved.

<a id="horai.io.config.Configuration.plan"></a>

#### plan *: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path)*

Folder of the plan.

<a id="horai.io.config.Configuration.timezone"></a>

#### timezone *: [ZoneInfo](https://docs.python.org/3/library/zoneinfo.html#zoneinfo.ZoneInfo) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Time zone of the agent, or None for the local zone of the machine.

<a id="horai.io.config.Configuration.path"></a>

#### path *: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Configuration file read, or None when the built-in defaults apply.

<a id="horai.io.config.Configuration.record_roots"></a>

#### record_roots *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[RecordRoot](#horai.io.config.RecordRoot), ...]* *= ()*

Folders under which the records are found by their key \_schema, in the order of the
configuration, the missing ones included; the root of the plan alone when the configuration
states no root.

<a id="horai.io.config.Configuration.exclude"></a>

#### exclude *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

Patterns of paths, relative to each root, under which no record is sought.

<a id="horai.io.config.Configuration.actions_file"></a>

#### actions_file *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= 'TODO.yml'*

Name of the file in which each folder keeps its actions.

<a id="horai.io.config.is_excluded"></a>

### horai.io.config.is_excluded(relative, patterns)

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

<a id="horai.io.config.missing_root_issues"></a>

### horai.io.config.missing_root_issues(roots, base)

Return one warning root/missing for each root absent on the machine.

The path of each warning is the path of the root relative to base, the root of the plan.

### Examples

```pycon
>>> roots = [RecordRoot(Path("/p/a")), RecordRoot(Path("/b"), missing=True)]
>>> issues = missing_root_issues(roots, Path("/p"))
>>> [(issue.rule, issue.path, issue.severity.value) for issue in issues]
[('root/missing', '../b', 'warning')]
```

<a id="horai.io.config.resolve_configuration"></a>

### horai.io.config.resolve_configuration(root, config, environ, cwd)

Resolve the root, the configuration file and the folder of the plan.

* **Parameters:**
  * **root** (*Path* *|* *None*) – Value of the option `--root`.
  * **config** (*Path* *|* *None*) – Value of the option `--config`.
  * **environ** (*Mapping* *[*[*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *,* [*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *]*) – Environment variables, read for `HORAI_ROOT` and `HORAI_CONFIG`.
  * **cwd** (*Path*) – Current folder.
* **Returns:**
  The resolved configuration.
* **Return type:**
  [Configuration](#horai.io.config.Configuration)
* **Raises:**
  [**ConfigurationError**](#horai.io.config.ConfigurationError) – If a named file is absent, if two places of the root hold a file, if the file is invalid,
      if the folder of the plan is absent, or if a root names a file. A root absent on the machine
      is no error: it is kept, marked missing. A configuration without the key roots has the
      root of the plan as its one root, and an empty list roots fails the schema.

<a id="module-horai.io.loader"></a>

<a id="loader"></a>

## Loader

Loading of the files of a plan into typed records.

Each file is parsed, checked for its \_schema, and validated against the schema of its type, then
converted into records. A file that fails any of these steps is reported as an issue and excluded:
its identifier joins Plan.excluded, so that a computation that needs it reports itself undefined
instead of running on a partial plan. In a store of actions, an invalid milestone, question or
loose task is excluded alone, with its tasks.

<a id="horai.io.loader.RECORD_SUFFIXES"></a>

### horai.io.loader.RECORD_SUFFIXES *= ('.yml', '.yaml')*

Suffixes of the files in which the records are searched.

<a id="horai.io.loader.record_files"></a>

### horai.io.loader.record_files(folder, \*, recursive=False)

List the files of folder that may hold a record, sorted by path.

* **Parameters:**
  * **folder** (*Path*) – Folder searched.
  * **recursive** ([*bool*](https://docs.python.org/3/builtins/functions.html#bool)) – Whether the subfolders are searched as well, at any depth.
* **Returns:**
  The paths that end with one of RECORD_SUFFIXES, in one order whatever their suffix.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[Path]

### Examples

```pycon
>>> import tempfile
>>> with tempfile.TemporaryDirectory() as name:
...     for file in ("b.yml", "a.yaml", "c.yml.bak"):
...         _ = Path(name, file).write_text("")
...     [path.name for path in record_files(Path(name))]
['a.yaml', 'b.yml']
```

<a id="horai.io.loader.Discovery"></a>

### *class* horai.io.loader.Discovery(roots=(), exclude=(), base=None, actions_file='TODO.yml')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Where the records of the hierarchy are found, outside the central folder of a plan.

<a id="horai.io.loader.Discovery.roots"></a>

#### roots *: [Sequence](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence)[[Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path) | [RecordRoot](#horai.io.config.RecordRoot)]* *= ()*

Folders under which the records are found by their key \_schema. A path is a root present
on the machine without patterns of its own; a RecordRoot carries its own patterns exclude
and may be missing.

<a id="horai.io.loader.Discovery.exclude"></a>

#### exclude *: [Sequence](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence)[[str](https://docs.python.org/3/builtins/stdtypes.html#str)]* *= ()*

Patterns of paths, relative to a root, under which no record is sought.

<a id="horai.io.loader.Discovery.base"></a>

#### base *: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

Folder against which the paths of the distributed records are reported; the central folder by
default.

<a id="horai.io.loader.Discovery.actions_file"></a>

#### actions_file *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= 'TODO.yml'*

Name of the file in which each folder, the central plan/ included, keeps its actions.

<a id="horai.io.loader.load_plan"></a>

### horai.io.loader.load_plan(folder, schemas, discovery=Discovery(roots=(), exclude=(), base=None, actions_file='TODO.yml'))

Load the central folder of a plan, then the records found under its roots.

* **Parameters:**
  * **folder** (*Path*) – Central folder of the plan.
  * **schemas** ([*SchemaSet*](#horai.io.schemas.SchemaSet)) – Validators of the record types.
  * **discovery** ([*Discovery*](#horai.io.loader.Discovery)) – Where the distributed records are found, and the name of the stores of actions.
* **Returns:**
  The records of the valid files, and the issues of the invalid ones.
* **Return type:**
  [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[*Plan*](domain.md#horai.domain.records.Plan), [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Issue](top-level.md#horai.issues.Issue)]]

<a id="module-horai.io.schemas"></a>

<a id="schemas"></a>

## Schemas

The JSON Schemas of the records, shipped as package data.

Each record type has one schema file in `horai/data/schemas`, and the definitions shared by
several types live in `common.v1.schema.yml`. The schemas are the contract of the record formats:
horai validates every file against them, and Ekphrasis builds its forms from them. A logical target
references the resource `addressing.v1` of Anagraphe by its absolute `$id`; anagraphe-read
ships that resource, which the registry of the validators holds beside the schemas of horai.

<a id="horai.io.schemas.SchemaSet"></a>

### *class* horai.io.schemas.SchemaSet(documents)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The validators of every record type, keyed by the value of \_schema.

### Examples

```pycon
>>> schemas = SchemaSet.load()
>>> "horai:actions@1" in schemas.types()
True
```

<a id="horai.io.schemas.SchemaSet.load"></a>

#### *classmethod* load()

Load the schema files shipped with the package.

<a id="horai.io.schemas.SchemaSet.types"></a>

#### types()

Return the identifiers of the record types, such as `horai:actions@1`.

<a id="horai.io.schemas.SchemaSet.errors"></a>

#### errors(schema_id, data)

Yield one message per violation of the schema schema_id by data.

Each message starts with the path of the value at fault, such as `tasks/0/budget`. A
violated pattern or format is stated by the description of its schema, and a violated
not by the description of the negated schema, when the schema holds one.

<a id="module-horai.io.yaml_loader"></a>

<a id="yaml-loader"></a>

## Yaml Loader

Reading of YAML with the scalar types of the YAML 1.2 core schema.

PyYAML follows YAML 1.1, which reads `2026-11-13` as a date, `10:00` as the integer 600 and
`no` as false. The records of a plan hold dates, hours and durations as strings, which their
schemas validate, so this loader keeps such scalars as strings. It resolves only `true` and
`false` as booleans, and only decimal numbers as integers and floats.

<a id="horai.io.yaml_loader.CoreLoader"></a>

### *class* horai.io.yaml_loader.CoreLoader(stream)

Bases: `SafeLoader`

A safe loader that resolves the scalar types of the YAML 1.2 core schema only.

<a id="horai.io.yaml_loader.CoreLoader.yaml_implicit_resolvers"></a>

#### yaml_implicit_resolvers *= {'': [('tag:yaml.org,2002:null', re.compile('^(?:~|null|Null|NULL|)$'))], '+': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '-': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '.': [('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '0': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '1': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '2': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '3': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '4': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '5': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '6': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '7': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '8': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], '9': [('tag:yaml.org,2002:int', re.compile('^[-+]?[0-9]+$')), ('tag:yaml.org,2002:float', re.compile('^[-+]?(?:\\\\.[0-9]+|[0-9]+(?:\\\\.[0-9]\*)?)(?:[eE][-+]?[0-9]+)?$'))], 'F': [('tag:yaml.org,2002:bool', re.compile('^(?:true|True|TRUE|false|False|FALSE)$'))], 'N': [('tag:yaml.org,2002:null', re.compile('^(?:~|null|Null|NULL|)$'))], 'T': [('tag:yaml.org,2002:bool', re.compile('^(?:true|True|TRUE|false|False|FALSE)$'))], 'f': [('tag:yaml.org,2002:bool', re.compile('^(?:true|True|TRUE|false|False|FALSE)$'))], 'n': [('tag:yaml.org,2002:null', re.compile('^(?:~|null|Null|NULL|)$'))], 't': [('tag:yaml.org,2002:bool', re.compile('^(?:true|True|TRUE|false|False|FALSE)$'))], '~': [('tag:yaml.org,2002:null', re.compile('^(?:~|null|Null|NULL|)$'))]}*

<a id="horai.io.yaml_loader.load_yaml"></a>

### horai.io.yaml_loader.load_yaml(text)

Parse a YAML document with the scalar types of the YAML 1.2 core schema.

### Examples

```pycon
>>> load_yaml("day: 2026-11-13\nstart: 10:00\nanswer: no\nrisk: true")
{'day': '2026-11-13', 'start': '10:00', 'answer': 'no', 'risk': True}
```
