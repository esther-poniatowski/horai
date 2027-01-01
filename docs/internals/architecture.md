# Architecture

The package `horai` reads the YAML records of a plan, validates them against their schemas, and computes from them what the method defines: the state of each task, the time spent, the remaining work, the selection of the next task, and the views. This note states how the package is divided, so that a change finds its single place.

> [!WARNING] Division to come
> This note describes the code that the command line runs. The decision on [tracking and planning](../adr/tracking-and-planning.md) divides the package into two subpackages. The subpackage `horai.tracking` already holds the parts of `tracking`:
>
> - the records, in the folder `tracking/records/`;
> - the loader, in the module `tracking/loader.py`;
> - the reopening of a recurring task, in the module `tracking/recurrence.py`;
> - the resolution of a target, in the module `tracking/resolution.py`;
> - the placement of each task in its work package, its family and the repository of its file, in the module `tracking/placement.py`;
> - the computed values, in the modules `status.py`, `readiness.py`, `target_output.py`, `time_spent.py` and `performers.py` of `tracking/`;
> - the checks, in the folder `tracking/checks/`: the references between records in `references.py`, the life of the records in `life.py`, the clock in `clock.py`, and their shared inputs in `context.py`.
>
> The function `check_tracking` composes the loader and the checks of `tracking`, and the command `check` reads that composition. The other commands read the layers below, and this note changes as each of them moves to `tracking`.

## Layers

The package is divided into five layers. Each layer imports only the layers listed before it, so that the rules of the method never depend on files, on the clock or on the command line.

| Layer | Modules | Responsibility |
| --- | --- | --- |
| Domain | `domain/time.py`, `domain/records.py`, `issues.py` | the ISO 8601 notations, the typed records of a plan, and the issue reported by a check |
| Input and output | `io/yaml_loader.py`, `io/schemas.py`, `io/config.py`, `io/loader.py`, `io/clock_writer.py`, `io/actions_writer.py` | the reading of YAML, the validation against the schemas, the resolution of the configuration, the loading of a plan, the appending of clock entries, and the appending of the milestones of stages |
| Rules | `rules/state.py`, `rules/time_spent.py`, `rules/budgets.py`, `rules/selection.py`, `rules/calendar.py`, `rules/checks.py`, `rules/calendar_checks.py`, `rules/stages.py` | pure computations on a loaded plan, given an explicit day or moment |
| Rendering | `render/text.py` | the text of the reports and of the views |
| Command line | `cli.py` | the commands, their options and their exit statuses |

## Schemas

The JSON Schema of each record type is a YAML file of `src/horai/data/schemas/`, shipped as package data. The definitions shared by several types, such as the identifier, the duration and the task, are written once in `common.v1.schema.yml`, which the other schemas reference by its identifier. The schemas are the contract of the record formats: Ekphrasis builds its forms from the same files.

## Loading

A plan is loaded in three steps, and a file that fails one of them is excluded:

1. the YAML reader keeps dates, hours and durations as strings, and resolves only the scalar types of the YAML 1.2 core schema;
2. the key `_schema` must name the type that the folder of the file expects, and the content must satisfy that schema;
3. the name of the file must agree with the layout: a slug for a titled record, the month for a log or for the dates of a month.

The central folder is read at the paths of the layout. A root missing on the machine draws a warning, and the other roots are read. Both loaders call one function of `io/config.py` to decide whether a path lies under a pattern of `exclude`, global or of its root. Under the roots that the configuration declares, a file is read only when its first lines name a schema of `horai`, so that the other YAML records of a workspace are not parsed. A record of the hierarchy found there is loaded as if it sat in its default folder; a central record found there is reported as misplaced.

A file under a root whose key `_schema` names a type of horai that the tool does not know is reported, and is not read.

The identifier of an excluded file joins the set `Plan.excluded`. A check reports a reference to it as excluded rather than missing, and a computation that needs it reports itself undefined.

## Rules

Each rule receives the plan and an explicit day, or the spans of work computed from the clock entries. The calendar of a date is computed once, in `rules/calendar.py`, from the typical week, the departures of the date and the absences, and the week view, the command `next` and the checks read it there. No rule reads the clock, the environment or a file, so each rule is tested on a constructed plan. The commitment state, the remaining work and the selection follow the kernel notes cited in the docstrings of their modules. The selection returns tiers of tied candidates and never breaks a tie.

## Writing

Two modules write the files of a plan. Each writer parses its result back, then replaces the file through a temporary file in the same folder. The clock writer `io/clock_writer.py` appends one line to the list `entries` of the clock file of the month. The clock writer refuses a file whose list `entries` is not the last key, so that it never rewrites a file whose layout the user changed. The actions writer `io/actions_writer.py` appends the milestone of a stage to the mapping `milestones` of a store of actions, and creates that mapping when the store lacks it. The rest of the store keeps its text, comments included.
