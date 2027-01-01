"""Tests of `capture`, which appends one line to the inbox of the central folder."""

from __future__ import annotations

from pathlib import Path

import pytest

from .cli_support import changed, copy_plan_a, run, snapshot

INBOX = Path("capture") / "inbox.yml"


@pytest.fixture(name="plan")
def fixture_plan(tmp_path: Path) -> Path:
    """A copy of plan A."""
    return copy_plan_a(tmp_path)


def test_capture_joins_its_words_into_one_entry_of_the_inbox(plan: Path) -> None:
    """The words form one entry, joined by single spaces and quoted where YAML needs it, and the
    command prints the path of the inbox; the ideas file is left as written."""
    before = snapshot(plan)
    result = run(plan, "capture", "Call", "the editor:", "now")
    assert result.exit_code == 0, result.stderr
    assert result.stdout == "capture/inbox.yml\n"
    assert (plan / INBOX).read_text() == (
        "_schema: horai:inbox@1\nentries:\n  - Answer the mail of the editor\n"
        "  - 'Call the editor: now'\n"
    )
    assert changed(before, snapshot(plan)) == {str(INBOX)}


def test_capture_without_words_is_an_error_of_the_command_line(plan: Path) -> None:
    """An entry needs at least one word."""
    assert run(plan, "capture").exit_code == 2


def test_capture_refused_by_the_writer_exits_two(plan: Path) -> None:
    """An inbox whose last key is not `entries` exits with 2, and is left as written."""
    path = plan / INBOX
    path.write_text("entries:\n  - Answer the mail of the editor\n_schema: horai:inbox@1\n")
    before = path.read_text()
    result = run(plan, "capture", "Call", "the", "editor")
    assert result.exit_code == 2 and "inbox.yml" in result.stderr
    assert path.read_text() == before
