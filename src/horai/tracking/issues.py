"""
Issues: the defects that `horai check` reports in the records of a plan.

An issue names the rule that it breaks, the file and the record concerned, and a message. Its
severity decides the exit status of the check: an error fails it, a warning does not. The
text report of the check writes one line per issue, then a count by severity.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from enum import StrEnum


class Severity(StrEnum):
    """Severity of an issue."""

    ERROR = "error"
    WARNING = "warning"


@dataclass(frozen=True)
class Issue:
    """One defect found in the records of a plan."""

    rule: str
    """Identifier of the broken rule, in the form ``area/kind``, such as ``schema/invalid``."""
    message: str
    """Statement of the defect, naming the value at fault."""
    path: str = ""
    """Path of the file concerned, relative to the plan; empty for a defect of the whole plan."""
    record: str = ""
    """Identifier of the record or of the task concerned, when one is concerned."""
    severity: Severity = Severity.ERROR
    """Severity of the issue."""

    def location(self) -> str:
        """Return the file and the record concerned, in the form ``path#record``."""
        return self.path + (f"#{self.record}" if self.record else "")


def render_issues(issues: Sequence[Issue]) -> str:
    """Write one line per issue, then a count by severity."""
    lines = [
        f"{issue.severity} {issue.rule} {issue.location()}: {issue.message}" for issue in issues
    ]
    errors = sum(issue.severity == "error" for issue in issues)
    lines.append(f"{errors} error(s), {len(issues) - errors} warning(s)")
    return "\n".join(lines)
