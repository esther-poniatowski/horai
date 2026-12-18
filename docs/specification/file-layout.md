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

A plan is a set of YAML files, whose fields are documented in the record notes. The records that describe the agent sit in one central folder, at the paths below. The records of the hierarchy may also sit beside what they concern, in any folder under the roots that the configuration declares, and are found by their key `_schema`, as the decision on [distributed records](../adr/distributed-records.md) states. The paths below are then their default places. The folder `settings/` holds the settings of a plan, which are rewritten when the situation changes. The other folders hold records, which accumulate: `plan/`, `calendar/`, `capture/` and `log/`, as the decision on [settings, profiles and records](../adr/settings-and-profiles.md) states.

| Path | Record | Schema |
| --- | --- | --- |
| `horai.yml`, by default | configuration of the tool: the central folder of the plan, the roots under which records are found, and the time zone | `horai:configuration@1` |
| `settings/domain-profile.yml` | the [domain profile](domain-profile-record.md) of the plan: its additions to the default domain profile shipped with `horai`, and its overrides | `horai:domain-profile@1` |
| `settings/agent-settings.yml` | the [agent settings](agent-settings-record.md): the roles, the aims with their criteria, the buckets, the worth, the energy, the overrides of the parameters and the enabled mechanisms | `horai:agent-settings@1` |
| `settings/parties.yml` | the [parties](party-record.md): each declared party, with an identifier, a name, a kind, and optionally its relations and response modes | `horai:parties@1` |
| `plan/team.yml` | the [team](team-record.md): the members of the plan | `horai:team@1` |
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

- **Configuration file.** The configuration of the tool is read from `horai.yml` at the root of the plan, in its subfolder `.config/`, or in its subfolder `config/`, as the [conventions of the command line](../internals/cli-conventions.md) state; two places holding the file are an error. Any other path is given by the option `--config`, or by the environment variable `HORAI_CONFIG`, which the plugin sets from its settings.
- **One record per file, one store per folder.** Each file is a mapping whose first key is `_schema`. The entries of a file are the value of a key of that mapping: a mapping keyed by identifier for the records that bear one, a list for the others, such as the entries of the clock log. The log of plannings is a mapping keyed by date and by cycle, as the [log record](log-record.md) states. The form of each file in Ekphrasis is generated from the schema of its type. A folder keeps all its actions in one store, a file named by the configuration key `actions_file`, `TODO.yml` by default, the same in every folder; `check` reports a store under another name.
- **Suffixes.** A record found in a folder of the plan or under a root lies in a file ending in `.yml` or `.yaml`. Two files of one type and one name, such as `thesis.yml` and `thesis.yaml`, are reported by `check`. The files with a fixed name in the table above, in `settings/` and `capture/`, are read under that name alone, in `.yml`. The store of actions is read under the name that `actions_file` states, and `horai.yml` ends in `.yml`.
- **Identifiers.** An identifier is a slug, fixed at creation and unique in the plan; `check` reports a duplicate. A deliverable, an asset, an endeavor record and an iteration are named by their file. The work packages, the tasks and the waits of a store, the tasks of the archive, the deliverable types, the parties and the members are keyed by their identifiers. The name of the store therefore says nothing of its content, and YAML refuses a duplicate key within one file. The appointments keep their field `id` in a list, since one appointment held on several weekdays repeats its identifier.
- **References.** A field that refers to another record holds the identifier of that record, in the form of a logical target of [Anagraphe](https://github.com/esther-poniatowski/anagraphe), with the repository omitted inside one plan. Anagraphe checks these references and makes them navigable.
- **Dates and durations.** Dates follow ISO 8601 (`2026-11-13`), timestamps carry their offset (`2026-11-13T09:02+01:00`), and durations follow ISO 8601 (`PT4H`, `PT1H30M`).
- **Computed fields are not stored.** A field of the kind *computed* is derived on each read, and no file holds it. The time spent on each task is derived from the clock entries in this way.
- **Logs per month.** The entries of each kind are split by month, so that a log file stays short. The log of indicators is split by year, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states.
- **Unknown record types.** A file under a root whose key `_schema` names a type of horai that the tool does not know is reported by `check`, and is not read.
- **Views are not files.** The views are shown by the plugin, and printed by the command line on demand; no view is written into the plan.

## Example

A store of actions holds its work packages under `work_packages`, its loose tasks under `tasks` and its waits under `waits`. The example holds a loose task, committed by the week planning of 2026-11-09, and a wait that no request opens. The field `in` of an event names the entry of the log of plannings as `<date>/<cycle>`, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states.

```yaml
_schema: horai:actions@1
tasks:
  chapter-3-exercises:
    action: Work the exercises of chapter 3
    activity: training
    author: user
    assignee: user
    risk: {level: medium, reason: the chapter may need a prerequisite}
    events:
      - {event: created, on: 2026-11-06, by: user}
      - {event: committed, on: 2026-11-09, by: user, in: 2026-11-09/week}
      - {event: started, on: 2026-11-12, by: user}
waits:
  dataset-release:
    party: consortium
    expects: Release of the public dataset
    follow_up_on: 2026-12-01
```
