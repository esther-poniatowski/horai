# Command-Line Conventions

<!-- Shared conventions of the command-line interfaces of the tools built from this template. -->

The tools of the workspace name their options after the role that each option plays, and resolve their root, their configuration and their paths in one way, so that every tool behaves predictably. A tool keeps a name of its own only for a concept that belongs to its domain, and that name must not reuse a name reserved below. Each rule below states the principle that selects it.

## Reserved Options

| Option | Role |
| --- | --- |
| `-r`, `--root PATH` | Folder from which the tool finds its configuration file and resolves the paths written in that file. |
| `-c`, `--config PATH` | Configuration file of the tool. |
| `-o`, `--output PATH` | One output file. Without it, a text output is written to the standard output. |
| `--output-dir PATH` | Folder that receives several output files. |
| `--format {text,json,sarif}` | Format of a report. A tool offers the formats it can write; no tool offers a standalone `--json`. |
| `--dry-run` | Show what the command would change, write nothing, and exit with status 0. |
| `--check` | Write nothing, and exit with status 1 when something would change, for a check in continuous integration. |
| `--force` | Allow the command to overwrite or delete a file that it cannot regenerate. |
| `--yes` | Answer yes to every confirmation. |
| `-v`, `--version` | Print the version of the tool. |
| `--verbose` / `-q`, `--quiet` | Raise or lower the amount of output. `--verbose` has no short form. |

## Exit Statuses

| Status | Meaning |
| --- | --- |
| 0 | The command succeeded. |
| 1 | A check or a validation found a problem, or the researcher declined a confirmation. |
| 2 | The command line or the configuration is wrong. |
| 3 | The environment prevented the command: an unreachable service, a missing prerequisite, a held lock. |

A tool may give a status above 3 to a failure of its own, such as a held lock or an internal error, and its documentation lists each such status.

*Principle.* A script must tell a command to correct (status 2) from an environment to repair before a new attempt (status 3). A declined confirmation leaves the requested action undone, so a command chained after it with `&&` must not run.

## Root and Configuration File

A tool resolves its root and locates its configuration file through [Hodegos](https://github.com/esther-poniatowski/hodegos). The [specification of Hodegos](https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md) fixes three rules:

- the order of the sources of the root;
- the places of the configuration file: the root, `.config/` and `config/`;
- the errors of a discovery.

A configuration file kept anywhere else is named with `--config`.

A tool declares its convention once, in its own code:

- its name;
- the extensions of its file;
- whether it stacks one file per folder.

Hodegos leaves one rule to the tool. Without any configuration file, the tool runs on its built-in defaults, unless it needs a value that no default supplies. A file named by `--config` and absent is an error.

*Principle.* One implementation of the discovery, with its conformance cases, keeps every tool consistent, where a rule restated in each tool drifts.

## File Formats

A file whose format is defined by a tool or by the workspace declares that format in the key `_schema`, as its first key:

```yaml
_schema: ktisma:configuration@2
```

- **Identifier.** The value has the form `<owner>:<type>@<major>`. The owner names the tool or the workspace that the file serves. The type of the configuration file of a tool is `configuration`.
- **Version.** The major number rises with every change of the published schema of the format, an added optional key included, since a published schema file is never rewritten (section "Names of Schema Files"). A tool may read the files of several majors.
- **Reading.** A tool compares the whole value with the identifiers that it supports. It stops with status 2 when the key is absent or holds another value, and the message names the expected value. A tool that stacks one file per folder requires the key in the outermost file only.
- **Scope.** A format fixed by an outside standard keeps its own marker, such as the `version` of SARIF, or `$schema` in a JSON Schema document. A field that distinguishes the variants of one format, such as `kind`, is kept beside `_schema`.

*Principle.* The identifier states the format from the content of the file, so a reader identifies the file wherever it is stored, and a tool rejects the file of another tool by its type.

### Names of Schema Files

A schema file that binds a contract, and every support file that such a file reaches through `$ref`, carries a version number in its name:

```text
<unit>.v<N>[.<role>].schema.<ext>
```

- **Contract file.** The unit is the type of the identifier that the file fixes in its `_schema` const, and N is the major of that identifier. The file whose const is `ktisma:configuration@2` is named `configuration.v2.schema.yaml`.
- **Support file.** A file without `_schema` carries a counter of its own, which starts at 1. The one support unit that a tool shares among its contracts is named `common.v<g>`, such as `common.v1.schema.yaml` of Obelos.
- **Role.** A role separates two files of one unit and one version, and follows the version segment: `declaration.v1.base.schema.yaml`.
- **Separator.** The version segment opens with `.v`, never with `-v`.
- **Immutability.** A published numbered file is never renamed, moved or rewritten. A new major adds a file beside the files of the former majors.
- **Identifier of the file.** A file renamed to this form takes a new `$id` whose last segment is its new name, in the form of its former `$id`, and every consumer of the former `$id` or path is updated in the same session.
- **Exclusions.** The schema of an index type keeps its name, since Anagraphe names an index type after the last segment of its `$id`. A retained compatibility file keeps its published name.
- **Check.** Kleisis checks the names of the owned schemas of a repository when the configuration of that repository sets the key `schemas.file_name`. The check is off by default.

*Principle.* One `$id` must denote one content across commits. Kleisis rejects two files that declare one `$id`, or one shared contract, with different bytes. A file that keeps its name, and therefore its `$id`, while its content changes thus fails every closure that meets two commits of its tool. A name that holds the version also lets a reader find the file of a contract identifier without opening a file.

## Paths

- A path given on the command line is relative to the current folder.
- A path written in a configuration file is relative to the root.

*Principle.* A shell completes a path from the current folder, so a path typed on the command line must be read from there. A path written in a configuration file must not depend on the place of that file, so that the file moves between the places that Hodegos searches without an edit.

## Writing Files

- A command overwrites, without `--force`, the files that it derives and can regenerate, such as a built document or a generated index.
- A command does not overwrite or delete a file that it cannot regenerate, such as a source, a file written by the researcher, or a scaffolded file that the researcher may have edited. Without `--force`, it stops with an error that names the file.
- A command that deletes or changes files outside its outputs asks for a confirmation on a terminal. `--yes` answers the confirmation. Without a terminal and without `--yes`, the command stops with an error.

*Principle.* Regenerating a derived file loses nothing, whereas overwriting any other file may lose work. A command run by a script must never wait for an answer that no one will give.

## Generated Files

A tool writes two kinds of file that no researcher authors, and gives each kind its own folder below the root:

| Kind | Examples | Default folder |
| --- | --- | --- |
| Result, read by the researcher or by continuous integration | report, check log, built document | `build/<tool>/` |
| State, read by the tool alone | cache, fetched copy, lock, transaction journal, backup | `.<tool>/` |

- **Configuration.** The configuration file of the tool can change each default folder, and an option of the command line may override it. A folder written in the configuration file is relative to the root, as every path of that file.
- **Ignore rules.** A repository excludes `build/` and each `.<tool>/` from version control.

*Exceptions.* Four constructions keep another place:

- the build that a tool writes for each document, in a folder beside the source of the document, such as `.ktisma_build/` of Ktisma, and the finished document that the tool routes from it: the researcher reads the log of a document where the document lies, and the routing rules of the configuration place the finished document. The name of the folder and the routes remain configurable;
- a receipt or an ownership marker that describes a set of files and changes with them, such as the installation receipt of Kataskeue in `.obsidian/` or the marker `.eutaxis-owned.json` of an installed skill: it lies beside the files it describes, since the tool replaces both in one step;
- a temporary file that a tool renames over its target after writing, which lies beside the target, since a rename replaces a file atomically only within one file system. The tool deletes it when the write fails;
- state that belongs to the user rather than to a project, such as the commands installed by Eutaxis, which lies in `~/.<tool>/`.

*Principle.* Results remain visible, under one folder that one ignore rule excludes and that can always be deleted. State remains hidden, in one folder per tool, so that a listing of the root shows only what the researcher works on, and deleting the folder of one tool resets that tool alone.

## Renaming an Option

The tools serve consumers that the researcher controls. A renamed option, environment variable or configuration file therefore loses its former name in the same change, and every consumer is updated in the same session. A consumer that pins an earlier release keeps the former name until its pin is raised.
