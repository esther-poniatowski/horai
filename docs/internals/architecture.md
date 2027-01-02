# Architecture

The package `horai` reads the YAML records of a plan and validates them against their schemas. From these records, the package computes the values of the recorded work, such as the status of a task, its readiness and the time spent, and it checks the records. This note states how the package is divided, so that a change finds its single place.

The decision on [tracking and planning](../adr/tracking-and-planning.md) divides the package into two subpackages, `tracking` and `planning`, of which `planning` imports `tracking` and never the reverse. The package holds `tracking` alone until `planning` is implemented. The command line imports `tracking`, and a test asserts that no module of `tracking` imports a module of `horai` outside `tracking`.

## Layers

The subpackage `horai.tracking` is divided into seven layers. Each layer imports only the layers listed before it, and the computed values also import one another. Therefore, the records never depend on files, and no computation depends on the command line.

| Layer | Modules of `tracking/` | Responsibility |
| --- | --- | --- |
| Notations and issues | `time.py`, `issues.py` | the ISO 8601 notations, and the issue reported by a check with the text report of the issues |
| Records and formats | `records/`, `formats.py` | the typed records of a plan, built from validated data, and the formats of the files with the family of each record |
| Files | `io/yaml_loader.py`, `io/schemas.py`, `io/config.py`, `io/writing.py`, `io/clock_writer.py`, `io/capture_writer.py`, `io/event_writer.py` | the reading of YAML, the validation against the schemas, the resolution of the configuration, and the writers of the clock entries, of the entries of the inbox and of the events |
| Loading | `loader.py` | the loading of the files of a plan into its records, with the file and the repository of each record |
| Resolution and placement | `recurrence.py`, `resolution.py`, `placement.py` | the reopening of a recurring task, the resolution of a logical target, and the place of each task in its work package, its family and the repository of its file |
| Computed values | `status.py`, `performers.py`, `readiness.py`, `target_output.py`, `time_spent.py` | the values that `tracking` computes from the records, given an explicit day or moment |
| Checks | `checks/` | the checks of the records: the references between records in `references.py`, the life of the records in `life.py`, the clock in `clock.py`, their shared inputs in `context.py`, and their composition in `__init__.py` |

The command line, the package `cli/`, holds the commands, their options and their exit statuses, and imports only `horai` and `horai.tracking`. Its `__init__.py` holds the application, the shared options, the rules of the day and the moment of a command, `check` and `info`. Four modules hold the other commands:

- `marks.py` holds the marks `start` and `stop`;
- `events.py` holds the eight commands of events;
- `capture.py` holds the command `capture`;
- `reports.py` holds the commands `list` and `report time`, with their text and JSON forms.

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

Three writers of `io/` write the files of a plan: the marks call the clock writer, the commands of events call the event writer, and `capture` calls the writer of the inbox. The module `io/writing.py` holds the steps that the three writers share. A writer reads the bytes of its file once, and validates its new content against the schema that the key `_schema` of the file names. Immediately before the rename, the writer reads the file again, and refuses to write when the file changed since its first read. Then the new content replaces the file through a temporary file in the same folder. The writer removes that temporary file on every failure. The temporary file takes the permissions of the file that it replaces. A new file takes the permissions that the umask of the process grants to every file that the process creates.

The [YAML scalars specification](https://github.com/esther-poniatowski/anagraphe/blob/main/docs/specification/yaml-scalars.md) of Anagraphe owns the rule of reading and the rule of writing, and `anagraphe_read` implements both. The loader reads each file by the core schema of YAML 1.2. A writer writes a key or a value plain only when the core schema gives it the value of each source of YAML 1.1, the type repository and PyYAML. Otherwise, the writer quotes it. A valid day or moment in the form of ISO 8601 is exempt. The key `on` fails this test, so each writer writes it as `'on'`. The module `io/yaml_loader.py` imports `load_yaml`, `reads_alike` and `scalar` from `anagraphe_read`. The event writer writes each string of a new event through `scalar`, as in a flow collection. The writer of the inbox writes each entry through `scalar` as the item of a block list, so a comma stays plain. The clock writer writes its moments and its events in fixed forms that pass the test, and the target of a task in the form that `anagraphe_read` writes. When the loader reads a file, it applies the same test to every plain scalar of the file. The command `horai check` reports each failure as the warning `yaml/not-portable`.

The clock writer `io/clock_writer.py` and the writer of the capture files `io/capture_writer.py` append one line to the list `entries` of their file, and create the file when it is absent. Each refuses a file whose list `entries` is not the last key, so that the rest of the file, comments included, keeps its text.

The writer of events `io/event_writer.py` appends one event to the list `events` of a task, a work package or a record of output. The writer rewrites the file through `ruamel.yaml` in round trip, with the indentation of the file. The writer refuses a rewrite that changes a line of the file beyond the insertion of the event, or whose content does not read back as the former content with the event appended.
