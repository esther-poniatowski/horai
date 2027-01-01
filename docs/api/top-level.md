<a id="top-level"></a>

# Top-level

Package entry point and modules outside any subpackage.

<a id="horai"></a>

## horai

<a id="horai.info"></a>

### horai.info()

Format diagnostic information on package and platform.

<a id="module-horai.cli"></a>

<a id="command-line"></a>

## Command Line

Command-line interface of horai.

<a id="commands"></a>

### Commands

check : Validate the files of a plan and the references between its records.
start : Mark the start of work on a task, or on a work package for work without a task.
stop : Mark the stop of work.
info : Print diagnostic information.

The options `--root` and `--config` and the exit statuses follow the conventions of the command
line of the workspace: 0 on success, 1 when a check finds a problem, 2 for a wrong command line or
configuration.

<a id="horai.cli.ReportFormat"></a>

### *class* horai.cli.ReportFormat

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

Formats of the report of check.

<a id="horai.cli.ReportFormat.TEXT"></a>

#### TEXT *= 'text'*

<a id="horai.cli.ReportFormat.JSON"></a>

#### JSON *= 'json'*

<a id="horai.cli.cli_check"></a>

### horai.cli.cli_check(root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>, day=<typer.models.OptionInfo object>, at=<typer.models.OptionInfo object>, report=<typer.models.OptionInfo object>)

Validate the files of the plan and the references between its records.

<a id="horai.cli.cli_start"></a>

### horai.cli.cli_start(task=<typer.models.ArgumentInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Mark the start of work on a task, or on a work package for work without a task; the task
under way stops.

<a id="horai.cli.cli_stop"></a>

### horai.cli.cli_stop(at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Mark the stop of work on the task under way.

<a id="horai.cli.cli_info"></a>

### horai.cli.cli_info()

Display version and platform diagnostics.

<a id="horai.cli.main_callback"></a>

### horai.cli.main_callback(version=<typer.models.OptionInfo object>)

Organize tasks, priorities and schedules from the YAML records of a plan.
