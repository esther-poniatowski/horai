"""
The command `capture`, which appends one entry to the inbox of the central folder.

The words of the command form one line of text, joined by single spaces. The command writes the
inbox alone: the ideas file receives its entries at the week planning, which empties the inbox.
"""

from __future__ import annotations

from pathlib import Path

import typer

from ..tracking.io.capture_writer import append_inbox_entry
from ..tracking.io.writing import WriteRefused
from . import CONFIG_OPTION, ROOT_OPTION, app, configure, fail, shown


@app.command("capture")
def cli_capture(
    words: list[str] = typer.Argument(..., help="The words of the entry, joined by spaces."),
    root: Path | None = ROOT_OPTION,
    config: Path | None = CONFIG_OPTION,
) -> None:
    """Append one line to the inbox, for work that arises during a block."""
    configuration = configure(root, config)
    try:
        path = append_inbox_entry(configuration.plan, " ".join(words))
    except WriteRefused as error:
        raise fail(str(error)) from error
    typer.echo(shown(path, configuration))
