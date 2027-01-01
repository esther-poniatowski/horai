# CLI Reference

The commands of `horai` read the YAML records of one plan, check them, and print the values that `tracking` computes from them. Three groups of commands write, each only to its own files, and none asks the user to confirm a write:

- `start` and `stop` append a mark to the clock file of the month, and `start` may first append the events `reopened` and `started` to the record that it starts;
- the eight [commands of events](#commands-of-events) append one event to the record that their key names;
- `capture` appends one entry to the inbox.

The plan is assumed to follow the [file layout](../specification/file-layout.md).

## Global Options

Every command is invoked on the plan that the configuration names:

```sh
horai [OPTIONS] COMMAND [ARGS]
```

| Option | Description |
| ------ | ----------- |
| `--version`, `-v` | Display the version and exit. |
| `--help` | Display the help message and exit. |

The commands that read a plan accept two common options:

| Option | Description | Default |
| ------ | ----------- | ------- |
| `--root`, `-r` | Folder from which the configuration file is searched, and against which its paths are resolved. | the environment variable `HORAI_ROOT`, then the nearest folder, from the current one upwards, holding `horai.yml` at one of its places, then the current folder |
| `--config`, `-c` | Configuration file at any path. | the environment variable `HORAI_CONFIG`, then `horai.yml` at one of its places: the root, its subfolder `.config/`, or its subfolder `config/` |

The page on [configuration](configuration.md) states how both are found, and how to name a file kept in another folder.

The configuration file states five keys, each optional:

| Key | Value | Default |
| --- | --- | --- |
| `plan` | the central folder of the plan, relative to the root | the root |
| `roots` | the folders, relative to the root, under which the records of the hierarchy are found by their key `_schema`, beside what they concern, in files ending in `.yml` or `.yaml`. An entry is a path, or a mapping `{path, exclude}` whose list `exclude` adds patterns read from that root. A root missing on the machine draws a warning, and the other roots are read. An empty list is an error, since the central folder is located under one root at least | the root, as `[.]` |
| `exclude` | the patterns of paths under which no record is sought, read from each root and applied to every root; hidden folders are always skipped | none |
| `actions_file` | the name of the file in which every folder keeps its actions, the same in every folder | `TODO.yml` |
| `timezone` | the time zone of the agent, an IANA name | the local zone |

The configuration below serves a workspace whose central folder is `planning/`, whose folders each ship their own records, and whose plan also covers a repository beside the workspace, without its drafts:

```yaml
_schema: horai:configuration@1
plan: planning
roots: [., {path: ../tool-repo, exclude: [drafts]}]
exclude: [archive, templates]
timezone: Europe/Paris
```

## Day and Moment of a Command

Every command that reads a point in time takes its day from the option `--date` and its moment from the option `--at`. The option `--date` holds a day in ISO 8601. The option `--at` holds either a time of day, such as `14:00` or `14:00:30`, or a moment in ISO 8601, such as `2026-12-31T14:00+01:00`:

- a time of day falls on the day of `--date`, or on today without `--date`;
- a moment fixes its own day, and must fall on the day of `--date` when both options are given;
- a time of day, or a moment without an offset, takes the time zone of the configuration.

The commands that compute values and the commands that record a mark or an event read the two options differently:

| Commands | Point in time without `--at` | `--date` without `--at` |
| --- | --- | --- |
| `check`, `list` and `report time` compute values | the end of the day of `--date`, today by default, or now when now comes first | accepted |
| `start`, `stop` and the commands of events record a mark or an event | today: a mark takes the current moment, to the minute, and an event states its day alone | refused with the status 2, since the current moment falls on today |

An event states its moment `at` only when the command is given `--at`.

## Key of a Record

Each command that names a record takes its key, the identifier of the record. An identifier is unique in the plan, so the key names one record of any repository that the plan covers. The command ends with the status 2 when its key names no record, and when the record that it names is excluded, because the record fails its schema or shares its identifier with another record. The command `horai check` names the defect of an excluded record.

## Writes

A command that writes changes only its own files, and keeps the rest of each file byte for byte. The command reads each file once, then refuses the write, and ends with the status 2, on each of these conditions that applies to the file:

- the file changed, or was created, since the command read it;
- the new content would fail the schema of the file;
- the new content would not read back as the content read with the new entry or the new event appended;
- the new content would change the file beyond one contiguous insertion, as it would for a clock file or an inbox whose list `entries` is not its last key.

When a command has already written an event before a refused write, its message names the events already written.

## Exit Statuses

| Status | Meaning |
| ------ | ------- |
| 0 | The command succeeded. |
| 1 | `check` found at least one error. |
| 2 | The command line or the configuration is wrong, a key names no record that the command accepts, the record refuses the event, or a write is refused. The message names the cause. |

## Commands

### `check`

The check validates every record of the plan against the schema of its format, then checks the files, the references between records, the life of each record and the clock log. When a record fails its schema, or when several records hold its identifier, the check reports an error and excludes the record from every computation. Each reference to such a record draws the warning `reference/excluded` instead of `reference/unresolved`. A file in a format of `planning`, or in a retired format, is not read, and draws a warning. The check reports the warning `yaml/not-portable` when a reader of YAML 1.1 or of YAML 1.2 reads a plain key or value as another value. The warning names the quoted form, such as `'on'` for the plain key `on`, since YAML 1.1 reads the plain `on` as the boolean true.

The files are checked for their form and their place, and the breach of each of these rules is an error:

- each file holds a mapping in a format known to `horai`;
- each file of the central folder declares the format of its place in the [file layout](../specification/file-layout.md);
- each record of a central format lies in the central folder;
- each store of actions bears the name `actions_file` of the configuration;
- each clock file bears the name of its month.

Each repository that holds records also has an identity, which names its records. When the identity cannot be derived, the check reports an error. When neither the remote origin of the repository nor the name of its folder is a repository identifier, the check reports a warning.

The references are checked in every position that names a record: the entries of `depends_on`, the fields `serves` and `derived_from`, the parties, the members, and the `milestone` of each work package. A reference that resolves to no record draws a warning, and so does a `serves` that names a record of another family. Each of these findings is an error:

- a cycle of dependencies or of sources;
- a source that is not a deliverable;
- a party or a member that the settings do not declare;
- a milestone that the roadmap of the served record does not hold.

The life of each record is checked against its events. A warning marks each of these findings:

- a recurring task whose rule resolves to no period, or whose completion states no day;
- a record that meets its condition of completion without a closing event;
- a task whose first event `started` falls after its first session;
- an event dated earlier than the event before it;
- a sent request whose wait cannot be read, and a completed task whose review awaits its acceptance;
- an open task whose assignee has left the team.

The dates of a request that break the order of its exchange are an error. In the clock log, the check warns on each `stop` that closes no running span, and on each `start` whose target is neither a task nor a work package.

```sh
horai check [--format text|json] [--date DATE] [--at TIME|MOMENT]
```

| Option | Description | Default |
| ------ | ----------- | ------- |
| `--format` | Format of the report. | `text` |
| `--date`, `--at` | Day and moment of the computation, as the section [Day and Moment of a Command](#day-and-moment-of-a-command) states. | the end of today, or now when now comes first |

The day decides whether a recurring task has reopened, and the moment decides whether an assignee has left the team. The status of every other record is its last event, on every day.

The text report gives one line per issue, with its severity, its rule, the file and the record concerned, then the count of errors and of warnings. The JSON report gives the list of the issues, each with the keys `rule`, `message`, `path`, `record` and `severity`. Only an error sets the exit status 1.

### `list`

The list gives the open tasks of the plan that meet its filters. A task is open when its status on the day is neither `completed` nor `dropped`, so a recurring task that its rule opened again is listed with the status `reopened`. The command requires a filter, or the option `--all`, which replaces the filters and lists every open task.

```sh
horai list [FOLDER] [--due DATE] [--waiting] [--format text|json] [--date DATE] [--at TIME|MOMENT]
horai list --all [--format text|json] [--date DATE] [--at TIME|MOMENT]
```

| Option | Description | Default |
| ------ | ----------- | ------- |
| `FOLDER` | Folder, relative to the current folder, under which the file of the task lies. | none |
| `--due` | Day on or before which the `deadline.due_by` or the `intended_by` of the task falls. | none |
| `--waiting` | The task awaits a response: it waits for the answer to its request, or depends on a wait that has not received its answer, or on an open task of its work package that awaits a response. | off |
| `--all` | Every open task, in place of the filters. | off |
| `--format` | Format of the list. | `text` |

A task is listed when it meets every filter given. The command ends with the status 2 on three conditions: no filter and no option `--all`, the option `--all` with a filter, and a folder that does not exist. The tasks of the archive are never listed.

The text list gives one line per task: its key, its status, its action or its question, and its file, relative to the root, in parentheses. The lines follow the files. Within one file, the tasks of the work packages come first, then the loose tasks, each group in the order of the file. The JSON list holds one object per task, with the keys `key`, `status`, `action` and `file`. An empty list prints nothing in text, and `[]` in JSON.

### `report time`

The report sums the time spent over a period of days, per task, per parent, per target output or per day. A span counts on the days over which it runs, split at each midnight in the time zone of its start, and a running span counts up to the moment of the command.

```sh
horai report time [--from DATE] [--to DATE] [--by task|parent|output|day] [--format text|json] [--date DATE] [--at TIME|MOMENT]
```

| Option | Description | Default |
| ------ | ----------- | ------- |
| `--from` | First day of the period, included. | the Monday of the week that holds the day of the command |
| `--to` | Last day of the period, included. | the Sunday of that week |
| `--by` | Grouping of the rows. | `task` |
| `--format` | Format of the report. | `text` |

The command ends with the status 2 when the day of `--to` falls before the day of `--from`.

The text report opens with its period and its grouping. One row follows per task, parent, target output or day, in the order of the labels, with its time in hours and minutes, such as `2h05`. In the grouping by task, a task whose request holds a review shows its time of verification in a column of its own. That time sums the spans on the task from the day on which the wait of its request received its answer. After the rows, three lines give the rest of the time:

- `no task`, `no parent` or `no output`, when not zero: the time that the grouping assigns to no row, such as the time on a work package without a task, or on a loose task without a parent;
- `unresolved`, when not zero: the time of the clock entries whose target names no task and no work package;
- `total`: the time of every span over the period.

The JSON report holds the keys `from`, `to` and `by`, the list `rows` of objects with the keys `key` and `time`, and `verification` in the grouping by task, then the keys `none`, `unresolved` and `total`. Each duration is written in ISO 8601, such as `PT2H5M`.

### `capture`

The capture records work that arises during a block, for the week planning to sort. The words of the command form one line of text, joined by single spaces, which the command appends to the inbox of the central folder, `capture/inbox.yml`. The command creates the inbox when it is absent, and prints the path of the inbox relative to the root. The command never writes the ideas file: the week planning fills that file from the inbox.

```sh
horai capture WORD...
```

### `start`

The start mark records that work begins on a task, or on a work package for work without a task. Starting a task stops the running task, and starting the task already running changes nothing.

```sh
horai start KEY [--date DATE] [--at TIME|MOMENT]
```

Before its mark, the command appends to the record that it starts:

- the event `reopened`, dated on the day on which the rule opened the task, to a recurring task that its rule opened again;
- the event `started`, with the day and the moment of the mark, to a task or a work package that has no event `started`.

A task of the archive receives no event. The mark is appended to the clock file of its month, `log/clock/<month>.yml`, which is created when absent. The command prints one line per write, such as `started write-common (plan/TODO.yml)` for the event and `started write-common (log/clock/2026-12.yml)` for the mark.

The command ends with the status 2 on three conditions of its key:

- the key names no task and no work package, as the key of an appointment does;
- the task or the work package is completed or dropped on the day of the mark;
- the record lies in another repository that has no identity, which no clock entry can name.

### `stop`

The stop mark records that work ends on the running task, and the command prints `stopped` with the key of that task. Without a running task, the command prints `no task is running` and changes nothing. The mark is appended to the clock file of its month, as a start mark is.

```sh
horai stop [--date DATE] [--at TIME|MOMENT]
```

### Commands of events

Each command of events appends one event, named by the verb of the command, to the record that its key names. The event states its day, and its moment when the command is given `--at`. The event states no actor, since an event without an actor has the user as its actor. A recurring task that its rule opened again first receives the event `reopened`, dated on the day on which the rule opened it. The command prints one line per event, with the event, the key and the file, such as `completed write-common (plan/TODO.yml)`.

Each of the eight commands below also takes the options `--date` and `--at`:

```sh
horai complete KEY
horai drop KEY [--reason TEXT]
horai release KEY
horai retire KEY --reason TEXT
horai pause KEY
horai resume KEY
horai acknowledge KEY --as understood|needs_clarification
horai delegate KEY --to user|KEY
```

Each command applies to the records whose schema admits its event:

| Command | Event | Records | Required option |
| --- | --- | --- | --- |
| `complete` | `completed` | a task, a work package, a one-shot deliverable, an endeavor record | none |
| `drop` | `dropped` | a task, a work package, a one-shot deliverable, an endeavor record | `--reason`, the cause of the drop, on every record but a task, which accepts it |
| `release` | `released` | a standing output: a standing deliverable or an asset | none |
| `retire` | `retired` | a standing output: a standing deliverable or an asset | `--reason`, the cause of the end of service |
| `pause` | `paused` | every record above | none |
| `resume` | `resumed` | every record above | none |
| `acknowledge` | `acknowledged` | a task | `--as`, the acknowledgement of a task by another author |
| `delegate` | `delegated` | a task | `--to`, the performer who receives the task: `user`, or the key of a member of the team or of a party, written `{member: KEY}` or `{party: KEY}` |

The command ends with the status 2, and writes nothing, on each of these conditions:

- the command does not apply to the record, and the message names the commands that apply to it;
- the record is completed, dropped or retired, for every command but `resume`;
- a required option is missing;
- the task of `complete` has a review that has not accepted its output, and the message names the test of the review;
- the key of `delegate --to` names no member of the team and no party, or names both.

### `info`

The diagnostic line gives the version of the package and the platform.

```sh
horai info
```
