"""
Resolution of the logical targets: which record a target designates, by the rule on references.

The target `{id}` names a record of the repository that holds the citing file, and the target
`{repository, id}` names a record of the repository that it states. A record of the key in another
repository does not resolve the target. The identifiers form one space across the families that a
target can name, the families `NAMED` of the loader and the families of the records known beyond
`tracking`, so that a key designates one record of the plan at most.

The point of extension of named records is an input of data: the records known beyond those of
`tracking`, each a `KnownRecord` with its family, its key, its repository and the day of its
completion. The default knows the records of the loaded plan and adds none; `planning` adds its own
records, such as the appointments. The index applies the rule on duplicate identifiers to that input
as the loader applies it to the files: every holder of a key that several records hold is excluded.

A target resolves to one of three answers. It finds a record; or its key is excluded, as the key of
an invalid record or of a duplicate; or no record of its key lies in the repository that it names.
An intermediate output, which has no record of its own, resolves to the task that creates it.
Whether a field admits the family of the record found is a check of `horai check`.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from datetime import date
from enum import StrEnum
from types import MappingProxyType
from typing import TypeAlias

from anagraphe_read import Target

from .formats import NAMED, Family
from .loader import LoadedPlan
from .records.outputs import Asset, Deliverable, EndeavorRecord
from .records.work import Dependency, Overhead, Serves, Task, Wait, WorkPackage

TrackedRecord: TypeAlias = Task | WorkPackage | Wait | Deliverable | Asset | EndeavorRecord
"""A record of `tracking` that a logical target can name."""


@dataclass(frozen=True)
class KnownRecord:
    """A record known beyond those of `tracking`, which `planning` supplies, such as an
    appointment."""

    family: str
    """The family of the record, as `planning` names it."""
    key: str
    """The identifier of the record, unique in the plan."""
    repository: str | None
    """The identifier of the repository that holds the record; None when it has no identity."""
    completed_on: date | None = None
    """The day on which the record was completed; None while it is not completed."""


@dataclass(frozen=True)
class Named:
    """A record that a logical target designates, with its family and its repository."""

    family: str
    """The family of the record: a `Family` of `tracking`, or a family of a known record."""
    key: str
    """The identifier of the record."""
    repository: str | None
    """The identifier of the repository that holds the record; None when it has no identity."""
    record: TrackedRecord | None = None
    """The record of `tracking`; for an intermediate output, the task that creates it, whose
    completion completes the output; None for a known record."""
    completed_on: date | None = None
    """For a known record, the day of its completion, as the input states it."""


class Status(StrEnum):
    """The answer of the resolution of a target."""

    FOUND = "found"
    """The target designates one record."""
    EXCLUDED = "excluded"
    """The key of the target is excluded: an invalid record or a duplicate holds it."""
    MISSING = "missing"
    """No record of the key of the target lies in the repository that the target names."""


@dataclass(frozen=True)
class Resolution:
    """The answer of the resolution of one logical target."""

    target: Target
    """The target as written."""
    repository: str | None
    """The repository in which the target names its record: the repository that it states, else
    the repository of the citing file."""
    status: Status
    """Whether the target designates a record, an excluded key or no record."""
    named: Named | None = None
    """For `FOUND`, the record designated."""


class NameIndex:
    """The records that a logical target can name in a plan, each under its key.

    Parameters
    ----------
    loaded : LoadedPlan
        The loaded plan, whose origins give the repository of each record and whose excluded keys
        resolve to `EXCLUDED`.
    known : Iterable[KnownRecord]
        The records known beyond those of `tracking`; none by default.

    Examples
    --------
    >>> from horai.tracking.loader import Origin
    >>> from horai.tracking.records.plan import Plan
    >>> plan = Plan(waits={"reply": Wait(key="reply", expects="A reply")})
    >>> loaded = LoadedPlan(plan, {(Family.WAIT, "reply"): Origin("plan/TODO.yml", "vault")})
    >>> index = NameIndex(loaded, [KnownRecord("appointment", "lab-meeting", "vault")])
    >>> index.resolve(Target(id="reply"), "vault").status
    <Status.FOUND: 'found'>
    >>> index.resolve(Target(id="reply"), "lab-notes").status
    <Status.MISSING: 'missing'>
    >>> index.resolve(Target(id="lab-meeting"), "vault").named.family
    'appointment'
    """

    def __init__(self, loaded: LoadedPlan, known: Iterable[KnownRecord] = ()) -> None:
        holders: dict[str, list[Named]] = {}
        for named in (*_tracked(loaded), *(_known(record) for record in known)):
            holders.setdefault(named.key, []).append(named)
        self.shared: Mapping[str, tuple[Named, ...]] = MappingProxyType(
            {key: tuple(held) for key, held in holders.items() if len(held) > 1}
        )
        """The keys that several records hold once the known records join those of `tracking`,
        each with its holders; every holder is excluded."""
        self.excluded: frozenset[str] = frozenset(
            {key for family, key in loaded.excluded if family in NAMED} | set(self.shared)
        )
        """The keys that resolve to `EXCLUDED`: those of the families `NAMED` that the loader
        excluded, and those that several records hold."""
        self.records: Mapping[str, Named] = MappingProxyType(
            {key: held[0] for key, held in holders.items() if key not in self.excluded}
        )
        """The record that each key designates, for the keys that are not excluded."""

    def resolve(self, target: Target, repository: str | None) -> Resolution:
        """Return the record that `target` designates, cited from a file of `repository`.

        Parameters
        ----------
        target : Target
            The logical target as written.
        repository : str | None
            The identifier of the repository that holds the citing file; None when that repository
            has no identity, so that `{id}` names a record of a repository without identity.
        """
        searched = target.normalized(repository).repository
        if target.id is None:
            return Resolution(target, searched, Status.MISSING)
        if target.id in self.excluded:
            return Resolution(target, searched, Status.EXCLUDED)
        named = self.records.get(target.id)
        if named is None or named.repository != searched:
            return Resolution(target, searched, Status.MISSING)
        return Resolution(target, searched, Status.FOUND, named)

    def resolve_serves(
        self, serves: Serves | None, repository: str | None
    ) -> Overhead | Resolution | None:
        """Resolve the field `serves` of a task, of a work package or of an endeavor record.

        The constant `overhead` is returned as it is, and an absent value gives None.
        """
        if serves is None or isinstance(serves, Overhead):
            return serves
        return self.resolve(serves, repository)

    def resolve_dependencies(
        self, depends_on: Sequence[Dependency], repository: str | None
    ) -> tuple[Resolution, ...]:
        """Resolve the target `on` of each entry of a field `depends_on`, in the order of the
        entries."""
        return tuple(self.resolve(entry.on, repository) for entry in depends_on)


def _tracked(loaded: LoadedPlan) -> list[Named]:
    """Return the records of `tracking` that a target can name, with the intermediate outputs."""
    plan = loaded.plan
    families: list[tuple[Family, Mapping[str, TrackedRecord]]] = [
        (Family.WORK_PACKAGE, plan.work_packages),
        (Family.TASK, plan.tasks),
        (Family.TASK, {k: t for wp in plan.work_packages.values() for k, t in wp.tasks.items()}),
        (Family.WAIT, plan.waits),
        (Family.ARCHIVED_TASK, plan.archive),
        (Family.DELIVERABLE, plan.deliverables),
        (Family.ASSET, plan.assets),
        (Family.ENDEAVOR, plan.endeavors),
    ]
    found: list[Named] = []
    for family, records in families:
        for key, record in records.items():
            found.append(Named(family, key, loaded.repository(family, key), record))
            if not isinstance(record, Task) or record.creates is None:
                continue
            output = record.creates.id
            if output is not None and (Family.INTERMEDIATE_OUTPUT, output) in loaded.origins:
                repository = loaded.repository(Family.INTERMEDIATE_OUTPUT, output)
                found.append(Named(Family.INTERMEDIATE_OUTPUT, output, repository, record))
    return found


def _known(record: KnownRecord) -> Named:
    """Return a known record as a record that a target can name."""
    return Named(record.family, record.key, record.repository, None, record.completed_on)
