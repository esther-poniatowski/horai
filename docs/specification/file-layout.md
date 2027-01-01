---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - File layout
  - Record formats
---
# File layout

> [!QUESTION] Goal: in which file is each record of a plan stored, and which conventions does every file follow?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

## Layout

A plan is the set of records under the roots declared by its configuration, as the decision on [tracking and planning](../adr/tracking-and-planning.md#^plan-place) states. A root may lie in a vault, which the plan has to itself or shares with the projects that its records concern, or in a Git repository outside that vault, which commits the records stored in it. The central folder of the plan is located under one root. When a configuration states no root, the root of the plan is its one root. A root missing on the machine, such as a repository not cloned there, draws a warning, and each command works on the other roots. The list `exclude` of the configuration applies to every root. A root may add its own `exclude`, read from that root, as the rule on [roots across repositories](../adr/tracking-and-planning.md#^roots) states.

The records lie in YAML files, and the record notes document their fields. The records that describe the agent are stored in one central folder, at the paths below. The records of the hierarchy may also be stored beside what they concern, in any folder under the roots that the configuration declares, and are found by their key `_schema`, as the decision on [distributed records](../adr/distributed-records.md) states. The paths below are then their default places. The folder `settings/` holds the settings of a plan, which are rewritten when the situation changes. The other folders hold records, which accumulate: `plan/`, `calendar/`, `capture/` and `log/`, as the decision on [settings, profiles and records](../adr/settings-and-profiles.md) states.

| Path | Record | Schema |
| --- | --- | --- |
| `horai.yml`, by default | configuration of the tool: the central folder of the plan, the roots under which records are found, the exclusions, and the time zone | `horai:configuration@1` |
| `settings/domain-profile.yml` | the [domain profile](domain-profile-record.md) of the plan: its additions to the default domain profile shipped with `horai`, and its overrides | `horai:domain-profile@1` |
| `settings/agent-settings.yml` | the [agent settings](agent-settings-record.md): the roles, the aims with their criteria, the buckets, the worth, the energy, the overrides of the parameters and the enabled mechanisms | `horai:agent-settings@1` |
| `settings/parties.yml` | the [parties](party-record.md): each declared party, with an identifier and a name, and optionally a kind, its relations and its response modes | `horai:parties@1` |
| `settings/team.yml` | the [team](team-record.md): the members of the plan | `horai:team@1` |
| `plan/deliverables/<id>.yml` | a [deliverable](level-records.md) | `horai:deliverable@1` |
| `plan/assets/<id>.yml` | an [asset](level-records.md); a released asset moves to `plan/deliverables/<id>.yml`, by the [release of an asset](../kernel/objects/output.md#^release) | `horai:asset@1` |
| `plan/endeavors/<id>.yml` | an [endeavor record](level-records.md#^endeavor-record) on one standing output, a standing deliverable or an asset, in place of `plan/investments/<id>.yml` | `horai:endeavor@1` |
| `plan/TODO.yml` | the store of actions of the central folder: the [work packages](level-records.md) with their tasks under `work_packages`, the [loose tasks](task-record.md) under `tasks`, and the [waits](task-record.md) under `waits`, each keyed by its identifier | `horai:actions@1` |
| `settings/typical-week.yml` | the [typical week](typical-week-record.md) | `horai:typical-week@1` |
| `calendar/iterations/<id>.yml` | an [iteration](calendar-record.md) of a declared cycle, such as a round, naming its cycle | `horai:iteration@1` |
| `calendar/dates/<month>.yml` | the [dates](calendar-record.md) of a month: the departures of single dates from the typical week, and the absences that start in the month | `horai:dates@1` |
| `capture/inbox.yml` | the [inbox](capture-record.md) | `horai:inbox@1` |
| `capture/ideas.yml` | the ideas file | `horai:ideas@1` |
| `capture/archive.yml` | the archive | `horai:archive@1` |
| `log/clock/<month>.yml` | the [clock entries](log-record.md) of one month | `horai:clock-log@1` |
| `log/plannings/<month>.yml` | the [log of plannings](log-record.md) of one month: the records that each planning commits, defers, delegates and drops, the choices of the agent among tied candidates, and, for a day planning, the tasks marked for the day and its main task | `horai:planning-log@1` |
| `log/decisions/<month>.yml` | the decision entries | `horai:decision-log@1` |
| `log/deviations/<month>.yml` | the deviation entries | `horai:deviation-log@1` |
| `log/requests/<month>.yml` | the request entries, under the option of reactive work | `horai:request-log@1` |
| `log/adjustments/<month>.yml` | the adjustment entries, under the option of imposed deadlines | `horai:adjustment-log@1` |
| `log/indicators/<year>.yml` | the [indicator entries](log-record.md#^indicator-entry) of one year: the values observed of the indicators declared by the standing outputs, the endeavors and the aims | `horai:indicator-log@1` |

## Conventions

- **Configuration file.** The configuration of the tool is read from `horai.yml` at the root of the plan, in its subfolder `.config/`, or in its subfolder `config/`, as the [conventions of the command line](../internals/cli-conventions.md) state; two places holding the file are an error. Any other path is given by the option `--config`, or by the environment variable `HORAI_CONFIG`, which the plugin sets from its settings. The relative paths written in the configuration resolve from the root of the plan, wherever the file lies among its three places, as these conventions state. Therefore, the variable `HORAI_ROOT`, set once to the root of the plan, lets a command run inside any repository reach the same plan. The decision on [tracking and planning](../adr/tracking-and-planning.md) states this consequence for a plan across repositories. The roots of the repositories are written relative to the root of the plan.
- **Folders.** The folder `settings/` holds the declarations of the context of the plan, and the folder `plan/` its recorded work and outputs. The key `_schema` of a record, not its folder, states the part that owns it, as the decision on [tracking and planning](../adr/tracking-and-planning.md#^folders) states.
- **One record per file, one store per folder.** Each file is a mapping whose first key is `_schema`. The entries of a file are the value of a key of that mapping: a mapping keyed by identifier for the records that bear one, a list for the others, such as the entries of the clock log. The log of plannings is a mapping keyed by date and by cycle, as the [log record](log-record.md) states. The form of each file in Ekphrasis is generated from the schema of its type. A folder keeps all its actions in one store, a file named by the configuration key `actions_file`, `TODO.yml` by default, the same in every folder; `check` reports a store under another name.
- **Suffixes.** A record found in a folder of the plan or under a root lies in a file ending in `.yml` or `.yaml`. Two files of one type and one name, such as `thesis.yml` and `thesis.yaml`, are reported by `check`. The files with a fixed name in the table above, in `settings/` and `capture/`, are read under that name alone, in `.yml`. The store of actions is read under the name that `actions_file` states, and `horai.yml` ends in `.yml`.
- **Identifiers.** An identifier is a slug, fixed at creation and unique in the plan; `check` reports every holder of a duplicate, and excludes each of them, by the rule on [duplicate identifiers](../adr/tracking-and-planning.md#^duplicates). A deliverable, an asset and an endeavor record state their identifier in the field `id`, by the rule on the [key of a record of output](../adr/tracking-and-planning.md#^output-key). The file of such a record takes that identifier as its name at creation, and a later rename of the file leaves the identifier unchanged. An iteration is named by its file. The work packages, the tasks and the waits of a store, the tasks of the archive, the deliverable types, the parties and the members are keyed by their identifiers. The name of the store therefore says nothing of its content, and YAML refuses a duplicate key within one file. The appointments keep their field `id` in a list, since one appointment held on several weekdays repeats its identifier.
- **References.** A field that names another record holds a logical target of [Anagraphe](https://github.com/esther-poniatowski/anagraphe), by the rule on [references](../adr/tracking-and-planning.md#^references). The target `{id}` names a record of the repository that holds the citing file, and the target `{repository, id}` names a record of another repository of the plan. `tracking` resolves both forms across the roots of the plan. The distribution `anagraphe-read` parses each target for `tracking`, and derives the identity of the repository of each root. Anagraphe checks a target once Anagraphe addresses the record that the target names. Anagraphe does not yet address the entries of a store, such as the tasks, the work packages and the waits. A field that names an entry of the settings keeps the form that the bullet "References" of the decision on [explicit names](../adr/explicit-names.md) states.
- **Dates and durations.** Dates follow ISO 8601 (`2026-11-13`), timestamps carry their offset (`2026-11-13T09:02+01:00`), and durations follow ISO 8601 (`PT4H`, `PT1H30M`).
- **Computed fields are not stored.** A field of the kind *computed* is derived on each read, and no file holds it. The time spent on each task is derived from the clock entries in this way.
- **Logs per month.** The entries of each kind are split by month, so that a log file remains short. The log of indicators is split by year, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states.
- **Types not read.** The first release reads only the types of `tracking`. That release reads no file of `planning` or of a retired type, such as the profile, the purpose, the holding, the cycle and the logs of reviews and of days. The command `horai check` names each such file in a warning. `tracking` recognizes these files by a list of their identifiers in its own data, so that it imports no module of `planning`. Any other `_schema` of `horai` is an error, and its file is not read, so that a mistyped identifier never hides a record of `tracking`. The consequence "Files of `planning` in the first release" of the decision on [tracking and planning](../adr/tracking-and-planning.md) states these rules.
- **Publication of the schemas.** No schema of `horai` is published before the first release of `tracking`, as the decision on [tracking and planning](../adr/tracking-and-planning.md) states. Until that release, the files of the major 1 may change. At that release, the files of each schema are frozen, and every later change of a schema adds a major, as the [conventions of the command line](../internals/cli-conventions.md) state. The first release publishes and freezes the schemas of `tracking` only.
- **Views are not files.** The views are shown by the plugin, and printed by the command line on demand; no view is written into the plan.

## Example

A store of actions holds its work packages under `work_packages`, its loose tasks under `tasks` and its waits under `waits`. The example holds a loose task, committed by the week planning of 2026-11-09, and a wait that no request opens. The task states no author and no assignee, since both follow from its events, by the rule on [performers](../adr/tracking-and-planning.md#^performers). The field `in` of an event names the entry of the log of plannings as `<date>/<cycle>`, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states. Each event holds its key `on` in the quoted form `'on'`, as the decision on [explicit names](../adr/explicit-names.md) states.

```yaml
_schema: horai:actions@1
tasks:
  chapter-3-exercises:
    action: Work the exercises of chapter 3
    activity: training
    risk: {level: medium, reason: the chapter may need a prerequisite}
    events:
      - {event: created, 'on': 2026-11-06, by: user}
      - {event: committed, 'on': 2026-11-09, by: user, in: 2026-11-09/week}
      - {event: started, 'on': 2026-11-12, by: user}
waits:
  dataset-release:
    party: consortium
    expects: Release of the public dataset
    follow_up_on: 2026-12-01
```
