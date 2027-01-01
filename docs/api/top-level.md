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
next : Apply the selection rule and print the candidates, in tiers.
view week : Print the view of the current week.
start : Mark the start of work on a task.
stop : Mark the stop of work.
stages : Create the milestones of the stages that the active deliverables have reached.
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

<a id="horai.cli.cli_next"></a>

### horai.cli.cli_next(stream=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>, day=<typer.models.OptionInfo object>)

Apply the selection rule and print the candidates, in tiers.

<a id="horai.cli.cli_view_week"></a>

### horai.cli.cli_view_week(root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>, day=<typer.models.OptionInfo object>)

Print the view of the current week.

<a id="horai.cli.cli_start"></a>

### horai.cli.cli_start(task=<typer.models.ArgumentInfo object>, at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Mark the start of work on a task; the task under way stops.

<a id="horai.cli.cli_stop"></a>

### horai.cli.cli_stop(at=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Mark the stop of work on the task under way.

<a id="horai.cli.cli_info"></a>

### horai.cli.cli_info()

Display version and platform diagnostics.

<a id="horai.cli.main_callback"></a>

### horai.cli.main_callback(version=<typer.models.OptionInfo object>)

Organize tasks, priorities and schedules from the YAML records of a plan.

<a id="horai.cli.cli_stages"></a>

### horai.cli.cli_stages(deliverable=<typer.models.OptionInfo object>, stream=<typer.models.OptionInfo object>, into=<typer.models.OptionInfo object>, dry_run=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>)

Create the milestones of the stages that the active deliverables have reached.

<a id="module-horai.issues"></a>

<a id="issues"></a>

## Issues

Issues: the defects that horai check reports in the records of a plan.

An issue names the rule that it breaks, the file and the record concerned, and a message. Its
severity decides the exit status of the check: an error fails it, a warning does not.

<a id="horai.issues.Severity"></a>

### *class* horai.issues.Severity

Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum)

Severity of an issue.

<a id="horai.issues.Severity.ERROR"></a>

#### ERROR *= 'error'*

<a id="horai.issues.Severity.WARNING"></a>

#### WARNING *= 'warning'*

<a id="horai.issues.Issue"></a>

### *class* horai.issues.Issue(rule, message, path='', record='', severity=Severity.ERROR)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

One defect found in the records of a plan.

<a id="horai.issues.Issue.rule"></a>

#### rule *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Identifier of the broken rule, in the form `area/kind`, such as `schema/invalid`.

<a id="horai.issues.Issue.message"></a>

#### message *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Statement of the defect, naming the value at fault.

<a id="horai.issues.Issue.path"></a>

#### path *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= ''*

Path of the file concerned, relative to the plan; empty for a defect of the whole plan.

<a id="horai.issues.Issue.record"></a>

#### record *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= ''*

Identifier of the record or of the task concerned, when one is concerned.

<a id="horai.issues.Issue.severity"></a>

#### severity *: [Severity](#horai.issues.Severity)* *= 'error'*

Severity of the issue.

<a id="horai.issues.Issue.location"></a>

#### location()

Return the file and the record concerned, in the form `path#record`.
