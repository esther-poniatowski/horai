# horai

![Maintenance](https://img.shields.io/maintenance/yes/2026)
[![Last Commit](https://img.shields.io/github/last-commit/esther-poniatowski/horai)](https://github.com/esther-poniatowski/horai/commits/main)
[![Python](https://img.shields.io/badge/python-%E2%89%A53.12-blue)](https://www.python.org/)
[![License: GPL](https://img.shields.io/badge/License-GPL--3.0-yellow.svg)](https://opensource.org/licenses/GPL-3.0)

Organizes tasks, priorities and schedules across the time scales of complex projects.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Quick Start](#quick-start)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [Acknowledgments](#acknowledgments)
- [License](#license)

## Overview

Horai records the tasks of complex projects, their priorities and their organization, and plans them across nested time horizons, by the method stated in [docs/](docs/_index.md). A plan is a folder of YAML records, which remain editable by hand and may be kept under version control.

> [!NOTE]
> The current increment reads and checks a plan, records the events of its records and the time spent through start and stop marks, lists the open tasks, and reports the time spent. The selection of the next task and the view of the week are withdrawn until the planning part of horai is implemented.

---

## Features

- [x] **Checked records:** each file of a plan is validated against its schema, and the references between records are checked.
- [ ] **Selection of the next task:** the selection rule orders the committed tasks, and reports ties; withdrawn until the planning part is implemented.
- [ ] **View of the week:** the calendar, the committed tasks with the remaining work of each item, and the follow-ups due; withdrawn until the planning part is implemented.
- [x] **Events of the records:** the completion, the drop, the pause, the release, the retirement, the acknowledgement and the delegation of a record, each appended to its file by its command.
- [x] **Time spent:** start and stop marks, from which the time spent is reported per task, parent, target output or day.
- [x] **Listing and capture:** the open tasks under a folder, due by a date or awaiting a response, and the capture of work that arises during a block into the inbox.
- [ ] **Planning sessions:** the week planning, which sorts the inbox and commits the tasks of the week, the round planning and the checkpoint decisions, written by the tool.
- [ ] **Obsidian plugin:** live views and forms over the same records.

---

## Quick Start

### CLI

The commands below, run from the folder of a plan, cover one day of work:

1. `check` checks the records;
2. `list` gives the open tasks of one folder;
3. `start` and `stop` mark the work on a task;
4. `complete` records that the task is completed;
5. `report time` sums the time spent over the current week.

The six lines below run these steps in order:

```sh
horai check
horai list projects/
horai start fit-gating-model
horai stop
horai complete fit-gating-model
horai report time
```

The options and exit statuses of every command are listed in the [CLI reference](docs/guide/cli-reference.md).

### Application Programming Interface

```python
import horai

horai.info()
```

---

## Documentation

| Guide | Content |
| ----- | ------- |
| [Installation](docs/guide/installation.md) | Prerequisites, setup through pip or from source |
| [Usage](docs/guide/usage.md) | Workflows and detailed examples |
| [CLI Reference](docs/guide/cli-reference.md) | Full command registry and options |
| [Configuration](docs/guide/configuration.md) | Configuration files, environment variables, precedence |
| [Architecture](docs/internals/architecture.md) | Design strategy, module organization, layers |
| [Plan of work](TODO.md) | Increments, their steps and their state |

Full API documentation and rendered guides are also available at [esther-poniatowski.github.io/horai](https://esther-poniatowski.github.io/horai/).

---

## Contributing

Contribution guidelines are described in [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Acknowledgments

### Authors

**Author**: @esther-poniatowski

For academic use, the GitHub "Cite this repository" feature generates citations in various formats. The [citation metadata](CITATION.cff) file is also available.

### Third-Party Dependencies

- **[Typer](https://typer.tiangolo.com/)** -- Command-line interface.
- **[Hodegos](https://github.com/esther-poniatowski/hodegos)** -- Root of a plan and places of `horai.yml`.

---

## License

This project is licensed under the terms of the [GNU General Public License v3.0](LICENSE).
