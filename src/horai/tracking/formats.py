"""
The formats of the records of `tracking`, and the families of the records that they hold.

Each format is named by the identifier that the key `_schema` of a file states. The central folder
of a plan holds some formats at fixed places, and the formats of the hierarchy may lie in any
folder under the roots. A record is named in a plan by its family and its key. The loader, the
writers, the checks and the computed values read this vocabulary here.
"""

from __future__ import annotations

from collections.abc import Mapping
from enum import StrEnum
from types import MappingProxyType

ACTIONS = "horai:actions@1"
DELIVERABLE = "horai:deliverable@1"
ASSET = "horai:asset@1"
ENDEAVOR = "horai:endeavor@1"
CLOCK_LOG = "horai:clock-log@1"
PARTIES = "horai:parties@1"
TEAM = "horai:team@1"
INBOX = "horai:inbox@1"
IDEAS = "horai:ideas@1"
ARCHIVE = "horai:archive@1"

CENTRAL_FILES: Mapping[str, str] = MappingProxyType(
    {
        "settings/parties.yml": PARTIES,
        "settings/team.yml": TEAM,
        "capture/inbox.yml": INBOX,
        "capture/ideas.yml": IDEAS,
        "capture/archive.yml": ARCHIVE,
    }
)
"""The files of a fixed name of the central folder, each read under that name alone."""

CENTRAL_FOLDERS: Mapping[str, str] = MappingProxyType(
    {
        "plan/deliverables": DELIVERABLE,
        "plan/assets": ASSET,
        "plan/endeavors": ENDEAVOR,
        "log/clock": CLOCK_LOG,
    }
)
"""The folders of the central folder whose files hold one format each."""

DISTRIBUTED = frozenset({ACTIONS, DELIVERABLE, ASSET, ENDEAVOR})
"""The formats of the records of the hierarchy, which may lie in any folder under the roots."""


class Family(StrEnum):
    """The family of a record, which together with its key names the record in a plan."""

    WORK_PACKAGE = "work-package"
    TASK = "task"
    """A task of a work package or a loose task of a store."""
    WAIT = "wait"
    ARCHIVED_TASK = "archived-task"
    DELIVERABLE = "deliverable"
    ASSET = "asset"
    ENDEAVOR = "endeavor"
    PARTY = "party"
    MEMBER = "member"
    INBOX = "inbox"
    IDEAS = "ideas"
    CLOCK_LOG = "clock-log"
    """A clock log, keyed by its month."""
    INTERMEDIATE_OUTPUT = "intermediate-output"
    """An intermediate output, keyed by the `id` of the field `creates` of its producing task; it
    has no record of its own."""


NAMED = frozenset(
    {
        Family.WORK_PACKAGE,
        Family.TASK,
        Family.WAIT,
        Family.ARCHIVED_TASK,
        Family.DELIVERABLE,
        Family.ASSET,
        Family.ENDEAVOR,
        Family.INTERMEDIATE_OUTPUT,
    }
)
"""The families of `tracking` that a logical target can name, which share one space of keys, by the
rule on duplicate identifiers. The members, the parties and the milestones of a roadmap stay
outside, since a field names them through their map or their roadmap."""


KEYED: Mapping[str, Mapping[str, Family]] = MappingProxyType(
    {
        ACTIONS: MappingProxyType(
            {"work_packages": Family.WORK_PACKAGE, "tasks": Family.TASK, "waits": Family.WAIT}
        ),
        ARCHIVE: MappingProxyType({"tasks": Family.ARCHIVED_TASK}),
        PARTIES: MappingProxyType({"parties": Family.PARTY}),
        TEAM: MappingProxyType({"members": Family.MEMBER}),
    }
)
"""The keyed mappings at the top of each format, each with the family of its entries, whose invalid
entries are excluded alone.

The tasks of a work package belong to the entry of their work package, so that a defect of one of
them excludes the whole work package.
"""
