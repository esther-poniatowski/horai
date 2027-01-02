"""Tests of the portable form of YAML: a plain scalar reads alike under every reader, and `horai
check` warns on a plain scalar that readers read apart."""

from __future__ import annotations

from pathlib import Path

import pytest

from horai.tracking.io.yaml_loader import reads_alike

from .cli_support import copy_plan_a, run


@pytest.mark.parametrize(
    ("text", "alike"),
    [
        pytest.param("Call Ana", True, id="text"),
        pytest.param("2026-12-01", True, id="day-in-iso-form"),
        pytest.param("2026-12-31T10:00+01:00", True, id="moment-of-horai"),
        pytest.param("2026-12-31 10:00:00", False, id="moment-not-in-iso-form"),
        pytest.param("on", False, id="boolean-of-yaml-1.1"),
        pytest.param("Off", False, id="boolean-capitalized"),
        pytest.param("yes", False, id="yes"),
        pytest.param("y", False, id="boolean-of-the-type-repository"),
        pytest.param("10:00", False, id="sexagesimal"),
        pytest.param("017", False, id="leading-zero"),
        pytest.param("0x1F", True, id="hexadecimal"),
        pytest.param(".inf", True, id="infinity"),
        pytest.param("true", True, id="boolean-of-every-reader"),
        pytest.param("12", True, id="decimal"),
        pytest.param(".", True, id="path-of-the-root"),
        pytest.param("-.5", False, id="sign-before-the-point"),
    ],
)
def test_plain_scalar_reads_alike_only_when_every_reader_gives_it_one_value(
    text: str, alike: bool
) -> None:
    """A plain scalar reads alike when a reader of YAML 1.1 and a reader of YAML 1.2 give it one
    value, as the YAML scalars specification of Anagraphe states, a valid day or moment in ISO form
    excepted."""
    assert reads_alike(text) is alike


STORE = "_schema: horai:actions@1\ntasks:\n  check-form:\n    action: Check the form\n    events:\n"


@pytest.mark.parametrize(
    ("event", "scalars"),
    [
        pytest.param("{event: created, on: 2026-12-01}", ["on"], id="bare-key"),
        pytest.param("{event: created, 'on': 2026-12-01}", [], id="quoted-key"),
        pytest.param("{event: dropped, reason: no}", ["no"], id="bare-value"),
        pytest.param("{event: created, 'on': 2026-12-01, at: 10:00}", ["10:00"], id="hour"),
    ],
)
def test_check_warns_on_each_plain_scalar_that_readers_read_apart(
    tmp_path: Path, event: str, scalars: list[str]
) -> None:
    """A plain key or value that YAML 1.1 or YAML 1.2 reads as another value draws one warning on
    its file, which names its quoted form; the quoted form draws none."""
    plan = copy_plan_a(tmp_path)
    (plan / "notes").mkdir()
    (plan / "notes" / "TODO.yml").write_text(STORE + f"      - {event}\n", encoding="utf-8")
    result = run(plan, "check")
    warnings = [line for line in result.stdout.splitlines() if "yaml/not-portable" in line]
    assert [line.split(" ")[2] for line in warnings] == ["notes/TODO.yml:"] * len(scalars)
    for line, value in zip(warnings, scalars):
        assert f"the plain scalar {value} " in line
        assert line.endswith(f"write it '{value}'")
