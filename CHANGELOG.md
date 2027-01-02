# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Fixed

- The records in `.yaml` are read as those in `.yml`, in the folders of the plan and under the roots, in one order sorted by path. They were skipped without a message. Therefore, `check` may report defects in files that it formerly ignored. A file with a fixed name, such as `settings/parties.yml`, is still read in `.yml` alone.
- `check` reports a second file of one type and one name as `identifier/duplicate`, such as `thesis.yml` beside `thesis.yaml`, or two deliverables of one name in two folders. The last file read replaced the others without a message.

### Changed

- **Breaking:** `horai` reads and writes YAML by the [YAML scalars specification](https://github.com/esther-poniatowski/anagraphe/blob/main/docs/specification/yaml-scalars.md) of Anagraphe, through `anagraphe-read` 0.22.1. The loader reads a file by the core schema of YAML 1.2: `0o17` reads as the integer 15, `0x1F` as the integer 31, and `.inf` and `.nan` as floats, in place of strings. A file holding an explicit tag outside the core schema, or an anchor whose name holds a character other than a letter, a digit, `-` or `_`, is unreadable. Each writer quotes a key or a value that a reader of YAML 1.1 reads as another value, such as `'on'` and `'y'`, and `check` warns on such a plain scalar under `yaml/not-portable`.
- Each schema file carries the major of its contract in its name, as `<contract>.v<N>.schema.yml`: each of the eighteen contract files takes the segment `.v1`, as `actions.schema.yml` becomes `actions.v1.schema.yml`, and the shared definitions move from `common.schema.yml` to `common.v1.schema.yml`. The `$id` of each schema, such as `urn:horai:schema:actions:1`, and each contract identifier stay unchanged, so a consumer that names a schema by its `$id` or a contract by its identifier needs no change; a consumer that names a file by its path follows the new name.
- **Breaking:** Hodegos locates the root of a command and the file `horai.yml`, as its [specification](https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md) states. The file lies at the root, in its subfolder `.config/`, or in its subfolder `config/`, and two places holding it are an error. `config/tools/horai.yml` is no longer read: move it to `config/`, or name it from the root with `horai check --config config/tools/horai.yml`, and from any other folder with `horai check --root <root> --config <root>/config/tools/horai.yml`. Each command that reads a plan takes the same options, and the variables `HORAI_ROOT` and `HORAI_CONFIG` replace them for every command. Without these options, a file left in `config/tools/` is ignored, and the built-in defaults apply.
- **Breaking:** `horai` requires Hodegos. pip finds Hodegos on no index, so a consumer that installs `horai` through pip also names Hodegos at a commit, as the [installation guide](docs/guide/installation.md) shows.
- The development environment pins Kleisis at the commit that requires Hodegos by a version range, since the former commit fixed another commit of Hodegos.
- The configuration of Kleisis moves from `specs/schema-resources.yml` to `config/kleisis.yml`, of format `kleisis:configuration@1`, where Kleisis finds it.
- The configuration of Kleisis declares Ekphrasis as a dependency, since Ekphrasis owns the keyword `x-kind` that the schemas use.
