"""Tests of the event `started` that `start` appends, and of the moment of the marks."""

from __future__ import annotations

from pathlib import Path

import pytest

from .cli_support import changed, copy_plan_a, edit, freeze, run, snapshot

TODO = Path("plan") / "TODO.yml"
CLOCK = Path("log") / "clock" / "2026-12.yml"
CHOOSE_DIALECT_LAST = (
    "          - {event: acknowledged, 'on': 2026-12-29, by: user, as: understood}\n"
)


@pytest.fixture(name="plan")
def fixture_plan(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A copy of plan A, on which every command reads 2026-12-31 at noon as the current moment."""
    freeze(monkeypatch)
    return copy_plan_a(tmp_path)


def test_first_start_appends_started_then_the_clock_entry(plan: Path) -> None:
    """The first start of `choose-dialect`, which has no event `started`, appends `started` with
    the day and the moment to the task, then the clock entry; a later start writes the entry alone,
    and the plan still passes `check`."""
    first = run(plan, "start", "choose-dialect", "--at", "09:00")
    assert first.exit_code == 0, first.stderr
    assert first.stdout == (
        "started choose-dialect (plan/TODO.yml)\nstarted choose-dialect (log/clock/2026-12.yml)\n"
    )
    started = "          - {event: started, 'on': 2026-12-31, at: 2026-12-31T09:00+01:00}\n"
    assert CHOOSE_DIALECT_LAST + started in (plan / TODO).read_text()
    assert run(plan, "stop", "--at", "10:00").exit_code == 0
    events = (plan / TODO).read_text()
    second = run(plan, "start", "choose-dialect", "--at", "11:00")
    assert second.stdout == "started choose-dialect (log/clock/2026-12.yml)\n"
    assert (plan / TODO).read_text() == events
    assert (
        (plan / CLOCK)
        .read_text()
        .endswith(
            "  - {at: 2026-12-31T09:00+01:00, event: start, task: {id: choose-dialect}}\n"
            "  - {at: 2026-12-31T10:00+01:00, event: stop}\n"
            "  - {at: 2026-12-31T11:00+01:00, event: start, task: {id: choose-dialect}}\n"
        )
    )
    checked = run(plan, "check", "--date", "2026-12-31")
    assert checked.exit_code == 0 and "0 error(s), 2 warning(s)" in checked.stdout


def test_start_of_a_started_task_writes_no_event(plan: Path) -> None:
    """`write-common`, started by the coder, receives no second `started`."""
    before = snapshot(plan)
    result = run(plan, "start", "write-common")
    assert result.exit_code == 0, result.stderr
    assert changed(before, snapshot(plan)) == {str(CLOCK)}


def test_start_without_at_takes_the_current_minute(plan: Path) -> None:
    """Without `--at`, the mark and the event `started` take the current moment to the minute."""
    assert run(plan, "start", "ctx-exploration").exit_code == 0
    assert (
        "      - {event: started, 'on': 2026-12-31, at: 2026-12-31T12:00+01:00}\n"
        in (plan / TODO).read_text()
    )
    assert (
        (plan / CLOCK)
        .read_text()
        .endswith("  - {at: 2026-12-31T12:00+01:00, event: start, task: {id: ctx-exploration}}\n")
    )


@pytest.mark.parametrize(
    ("options", "entry"),
    [
        (["--date", "2026-12-30", "--at", "09:00"], "2026-12-30T09:00+01:00"),
        (["--at", "2026-12-30T08:30+01:00"], "2026-12-30T08:30+01:00"),
    ],
    ids=["time-of-the-day", "full-moment"],
)
def test_mark_takes_the_moment_of_its_options(plan: Path, options: list[str], entry: str) -> None:
    """A time of day combines with `--date`, and a full moment fixes its own day."""
    result = run(plan, "start", "choose-dialect", *options)
    assert result.exit_code == 0, result.stderr
    assert (
        (plan / CLOCK)
        .read_text()
        .endswith(f"  - {{at: {entry}, event: start, task: {{id: choose-dialect}}}}\n")
    )


@pytest.mark.parametrize("command", [["start", "choose-dialect"], ["stop"]])
def test_mark_refuses_a_date_without_a_moment(plan: Path, command: list[str]) -> None:
    """A mark takes the current moment, so `--date` alone exits with 2 and writes nothing."""
    before = snapshot(plan)
    result = run(plan, *command, "--date", "2026-12-30")
    assert result.exit_code == 2 and "--date needs --at" in result.stderr
    assert snapshot(plan) == before


def test_refused_clock_entry_names_the_event_already_written(plan: Path) -> None:
    """The event `started` is written before the clock entry: when the clock log refuses the
    entry, the message says that `started` was written."""
    path = plan / CLOCK
    path.write_text(path.read_text() + "  - {at: 2026-12-30T10:00+01:00, event: pause}\n")
    result = run(plan, "start", "choose-dialect", "--at", "09:00")
    assert result.exit_code == 2
    assert "already written: started choose-dialect (plan/TODO.yml)" in result.stderr
    assert "- {event: started, 'on': 2026-12-31" in (plan / TODO).read_text()


def test_start_of_a_reopened_recurring_task_records_the_reopening(plan: Path) -> None:
    """The rule `week` opened `week-planning` again on 2026-12-28: without `reopened` in the file,
    `start` appends `reopened` on that day, then `started`, then the clock entry."""
    edit(plan / TODO, "      - {event: reopened, 'on': 2026-12-28}\n", "")
    result = run(plan, "start", "week-planning", "--at", "09:00")
    assert result.exit_code == 0, result.stderr
    assert (
        "      - {event: completed, 'on': 2026-12-21}\n"
        "      - {event: reopened, 'on': 2026-12-28}\n"
        "      - {event: started, 'on': 2026-12-31, at: 2026-12-31T09:00+01:00}\n"
    ) in (plan / TODO).read_text()


def test_start_of_a_paused_task_is_accepted(plan: Path) -> None:
    """A paused task may be started: the start ends the pause in practice, and `resume` records it
    when the user wishes."""
    assert run(plan, "pause", "choose-dialect").exit_code == 0
    result = run(plan, "start", "choose-dialect", "--at", "13:00")
    assert result.exit_code == 0, result.stderr


def test_start_of_a_task_of_the_archive_writes_the_clock_entry_alone(plan: Path) -> None:
    """The archive keeps its tasks unchanged: the start of `old-reading` appends the clock entry,
    and no event."""
    before = snapshot(plan)
    result = run(plan, "start", "old-reading", "--at", "09:00")
    assert result.exit_code == 0, result.stderr
    assert changed(before, snapshot(plan)) == {str(CLOCK)}
