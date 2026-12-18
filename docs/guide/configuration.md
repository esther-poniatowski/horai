# Configuration

## Config Directory

The `config/` directory of the repository of `horai` holds the settings of its development tools.
The configuration of a plan is described under "Application Settings" below.

### `config/tools/`

External tool settings, each in its native format:

| File | Tool |
| ---- | ---- |
| `black.toml` | Black (formatter) |
| `mypy.ini` | Mypy (type checker) |
| `pylintrc.ini` | Pylint (linter, production code) |
| `pylintrc_tests.ini` | Pylint (linter, test code) |
| `pyrightconfig.json` | Pyright (type checker) |
| `releaserc.toml` | Semantic Release |

### `config/dictionaries/`

Word lists for the CSpell spell-checker extension:

| File | Scope |
| ---- | ----- |
| `project.txt` | Project-specific names and concepts. |
| `python.txt` | Python names (functions, modules) and programming concepts. |
| `tools.txt` | Tool-specific names and project management concepts. |

## Application Settings

### Configuration File

The configuration of `horai` is the file `horai.yml`, whose keys are listed in the
[CLI reference](cli-reference.md). Without `--config` and `HORAI_CONFIG`,
[Hodegos](https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md)
searches three places of the root for this file:

- the root itself;
- its subfolder `.config/`;
- its subfolder `config/`.

Two places holding the file stop the command with an error that names both. When no place holds the
file, the built-in defaults apply. Every path written in the file is relative to the root.

A file kept in any other folder is named by `--config`, relative to the current folder. Without
`--root` and `HORAI_ROOT`, the root is then the current folder, unless the current folder or one of
its ancestors holds `horai.yml` at one of its places. From the root of the plan, a file kept in
`settings/` is named as follows:

```sh
horai check --config settings/horai.yml
```

From any other folder, the command names the root as well:

```sh
horai check --root ~/plan --config ~/plan/settings/horai.yml
```

The folder `config/tools/` was a place of the file in former versions. When `horai.yml` lies there
and at no accepted place, the command stops with the status 2, and its message gives the options
that name the file.

### Environment Variables

| Variable | Description | Default |
| -------- | ----------- | ------- |
| `HORAI_ROOT` | Root of the plan, relative to the current folder. | None |
| `HORAI_CONFIG` | Configuration file at any path, relative to the current folder. | None |

Set together, the two variables name a file kept in any folder once for every command.

### Precedence

Each option prevails over its variable, and each variable over the search:

1. `--root`, then `HORAI_ROOT`, then the nearest folder, from the current one upwards, holding
   `horai.yml` at one of its places, then the current folder;
2. `--config`, then `HORAI_CONFIG`, then the file at the one place of the root that holds it, then
   the built-in defaults.
