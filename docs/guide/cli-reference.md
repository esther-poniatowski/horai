# CLI Reference

The commands of `horai` read the YAML records of one plan, check them, and print what the method computes from them. Only the commands `start` and `stop` write, and they write only clock entries. The plan is assumed to follow the [file layout](../specification/file-layout.md).

## Global Options

Every command is invoked on the plan that the configuration names:

```sh
horai [OPTIONS] COMMAND [ARGS]
```

| Option | Description |
| ------ | ----------- |
| `--version`, `-v` | Display the version and exit. |
| `--help` | Display the help message and exit. |

The commands that read a plan accept three common options:

| Option | Description | Default |
| ------ | ----------- | ------- |
| `--root`, `-r` | Folder from which the configuration file is searched, and against which its paths are resolved. | the environment variable `HORAI_ROOT`, then the nearest folder, from the current one upwards, holding `horai.yml` at one of its places, then the current folder |
| `--config`, `-c` | Configuration file at any path. | the environment variable `HORAI_CONFIG`, then `horai.yml` at one of its places: the root, its subfolder `.config/`, or its subfolder `config/` |
| `--date` | Day of the computation, in ISO 8601; `check` combines it with its option `--at`, and `start` and `stop` take the moment `--at` instead. | today, in the time zone of the configuration |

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

## Exit Statuses

| Status | Meaning |
| ------ | ------- |
| 0 | The command succeeded. |
| 1 | `check` found at least one error. |
| 2 | The command line or the configuration is wrong, or a named task or stream does not exist. |

## Commands

### `check`

The check validates every record of the plan against the schema of its format, then checks the files, the references between records, the life of each record and the clock log. When a record fails its schema, or when several records hold its identifier, the check reports an error and excludes the record from every computation. Each reference to such a record draws the warning `reference/excluded` instead of `reference/unresolved`. A file in a format of `planning`, or in a retired format, is not read, and draws a warning.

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
| `--at` | Moment of the computation: a time of day, such as `14:00`, on the day of `--date`, or a moment in ISO 8601, which fixes its own day. A full moment must fall on the day of `--date` when both are given, and a moment without an offset takes the time zone of the configuration. | the end of the day, or now when now comes first |

The day decides whether a recurring task has reopened, and the moment decides whether an assignee has left the team. The status of every other record is its last event, on every day.

The text report gives one line per issue, with its severity, its rule, the file and the record concerned, then the count of errors and of warnings. The JSON report gives the list of the issues, each with the keys `rule`, `message`, `path`, `record` and `severity`. Only an error sets the exit status 1.

### `next`

The command applies the selection rule to the tasks committed for the current week, and prints the candidates in tiers. Candidates of one tier are tied by the rule, and the choice among them is left to the agent.

```sh
horai next [--stream STREAM] [--date DATE]
```

| Option | Description | Default |
| ------ | ----------- | ------- |
| `--stream` | Stream of the current block. | the stream of the block of the week that holds the current moment |

While an item is marked non-negotiable, the candidates are its own tasks, and the stream is ignored. The notes under the tiers state why an item was excluded, such as a consumed budget awaiting its checkpoint decision.

### `view week`

The week view prints the calendar of the current week, which is the typical week changed by the departures of the week, then the committed tasks grouped by stream, with the remaining work of each item, the loose tasks, the marks of the day read from the log of days, and the state of each request, then the follow-ups and the fallbacks due, the time spent against each reserve per week, and the running task.

```sh
horai view week [--date DATE]
```

### `start`

The start mark records that work begins on a task, on a milestone or a question for work without a task, or on an appointment, for attending it. Starting a task stops the running task; starting the task already running changes nothing.

```sh
horai start TASK [--at MOMENT]
```

| Option | Description | Default |
| ------ | ----------- | ------- |
| `--at` | Moment of the mark, in ISO 8601; without an offset, the time zone of the configuration applies. | now |

The mark is appended to the clock file of its month, `log/clock/<month>.yml`, which is created when absent.

### `stop`

The stop mark records that work ends on the running task. Without a running task, the command changes nothing.

```sh
horai stop [--at MOMENT]
```

### `stages`

The command creates the milestone of each stage that an active deliverable has reached and that no milestone holds, as the [round planning](../procedures/round-planning.md) requires at a change of phase. Each milestone is named `<deliverable>-<stage>`, takes the predictability of its stage, or else that of the type, and is appended under its key to the milestones of the store of actions of the folder of its deliverable.

```sh
horai stages [--deliverable ID] [--stream STREAM] [--into FOLDER] [--dry-run]
```

| Option | Description | Default |
| ------ | ----------- | ------- |
| `--deliverable` | Identifier of the one deliverable to examine. | every active deliverable |
| `--stream` | Stream of the milestones whose deliverable has no stream shared by its milestones. | the stream shared by the milestones of the deliverable |
| `--into` | Folder whose store of actions receives the new milestones. | the folder of the deliverable; `plan/` for a deliverable of the central folder |
| `--dry-run` | List the missing stages without writing. | off |

The rest of the store is left as written. A deliverable whose milestones share no stream, without `--stream`, ends the command with the status 2.

### `info`

The diagnostic line gives the version of the package and the platform.

```sh
horai info
```
