# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- **Breaking:** Hodegos locates the root of a command and the file `horai.yml`, as its [specification](https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md) states. The file lies at the root, in its subfolder `.config/`, or in its subfolder `config/`, and two places holding it are an error. `config/tools/horai.yml` is no longer read: move it to `config/`, or name it from the root with `horai check --config config/tools/horai.yml`, and from any other folder with `horai check --root <root> --config <root>/config/tools/horai.yml`. Each command that reads a plan takes the same options, and the variables `HORAI_ROOT` and `HORAI_CONFIG` replace them for every command. When the only file lies in `config/tools/`, the command stops with the status 2 and names these options, instead of applying the built-in defaults.
- **Breaking:** `horai` requires Hodegos. pip finds Hodegos on no index, so a consumer that installs `horai` through pip also names Hodegos at a commit, as the [installation guide](docs/guide/installation.md) shows.
- The development environment pins Kleisis at the commit that requires Hodegos by a version range, since the former commit fixed another commit of Hodegos.
- The configuration of Kleisis moves from `specs/schema-resources.yml` to `config/kleisis.yml`, of format `kleisis:configuration@1`, where Kleisis finds it.
- The configuration of Kleisis declares Ekphrasis as a dependency, since Ekphrasis owns the keyword `x-kind` that the schemas use.
