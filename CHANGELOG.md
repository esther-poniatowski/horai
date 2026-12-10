# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- The configuration of Kleisis moves from `specs/schema-resources.yml` to `config/kleisis.yml`, of format `kleisis:configuration@1`, where Kleisis finds it.
- The configuration of Kleisis declares Ekphrasis as a dependency, since Ekphrasis owns the keyword `x-kind` that the schemas use.
