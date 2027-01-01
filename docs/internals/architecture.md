# Architecture

The package `horai` reads the YAML records of a plan and validates them against their schemas. From these records, the package computes the values of the recorded work, such as the status of a task, its readiness and the time spent, and it checks the records. This note states how the package is divided, so that a change finds its single place.

The decision on [tracking and planning](../adr/tracking-and-planning.md) divides the package into two subpackages, `tracking` and `planning`, of which `planning` imports `tracking` and never the reverse. The package holds `tracking` alone until `planning` is implemented. The command line imports `tracking`, and a test asserts that no module of `tracking` imports a module of `horai` outside `tracking`.

## Layers

The subpackage `horai.tracking` is divided into seven layers. Each layer imports only the layers listed before it, and the computed values also import one another. Therefore, the records never depend on files, and no computation depends on the command line.

| Layer | Modules of `tracking/` | Responsibility |
| --- | --- | --- |
| Notations and issues | `time.py`, `issues.py` | the ISO 8601 notations, and the issue reported by a check with the text report of the issues |
| Records | `records/` | the typed records of a plan, built from validated data |
| Files | `io/yaml_loader.py`, `io/schemas.py`, `io/config.py`, `io/clock_writer.py` | the reading of YAML, the validation against the schemas, the resolution of the configuration, and the appending of clock entries |
| Loading | `loader.py` | the loading of the files of a plan into its records, with the file and the repository of each record |
| Resolution and placement | `recurrence.py`, `resolution.py`, `placement.py` | the reopening of a recurring task, the resolution of a logical target, and the place of each task in its work package, its family and the repository of its file |
| Computed values | `status.py`, `performers.py`, `readiness.py`, `target_output.py`, `time_spent.py` | the values that `tracking` computes from the records, given an explicit day or moment |
| Checks | `checks/` | the checks of the records: the references between records in `references.py`, the life of the records in `life.py`, the clock in `clock.py`, their shared inputs in `context.py`, and their composition in `__init__.py` |

The command line, `cli.py`, holds the commands, their options and their exit statuses, and imports only `horai` and `horai.tracking`.

## Schemas

The JSON Schema of each record type is a YAML file of `src/horai/data/schemas/`, shipped as package data. The definitions shared by several types, such as the identifier, the duration and the task, are written once in `common.v1.schema.yml`, which the other schemas reference by its identifier. The schemas are the contract of the record formats: Ekphrasis builds its forms from the same files.

## Loading

The loader reads the central folder at the places of the file layout. The loader then finds every other file of the central folder and of the roots of the configuration by its key `_schema`. Outside the places of the central folder, the loader reads a file only when its first key is `_schema` with a value of the owner `horai`. Therefore, the loader parses no other YAML record of a workspace. The loader reads each file in two steps, and excludes a file that fails either step:

1. the YAML reader keeps dates, hours and durations as strings, and resolves only the scalar types of the YAML 1.2 core schema;
2. the content must satisfy the schema that its key `_schema` names.

A record whose format belongs to the central folder, found in another folder, is an error `placement/central`, and the loader does not read its file. The loader names in a warning each file of a format of `planning` or of a retired format. The loader reports as an error each file of another format of `horai` that it does not know. The loader reads neither kind of file. A root missing on the machine draws a warning, and the other roots are read. The function `is_excluded` of `io/config.py` decides whether a path lies under a pattern of `exclude`, global or of its root.

A defect located in one entry of a keyed mapping, such as a task of a store, excludes that entry alone. When several records hold one key, every holder is excluded. The loader records the key of every excluded record in `LoadedPlan.excluded`, and a check reports a reference to it as excluded rather than missing.

## Computations

Each computed value and each check receives the loaded plan and an explicit day or moment. No computed value and no check reads the system clock, the environment or a file. Therefore, a test builds the plan that each of them receives, and two runs on one input give the same result. The docstring of each module cites the rules that the module implements.

## Writing

The clock writer `io/clock_writer.py` is the only module that writes the files of a plan. The clock writer appends one line to the list `entries` of the clock file of the month, and creates that file when the month has no clock file. The clock writer refuses a file whose list `entries` is not the last key, so that it never rewrites a file whose layout the user changed. The clock writer parses its result back before it replaces the file through a temporary file in the same folder. The rest of the file, comments included, keeps its text.
