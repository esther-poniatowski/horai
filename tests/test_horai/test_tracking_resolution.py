"""Tests of the resolution of the logical targets of `serves` and `depends_on`, on plans A and E."""

from __future__ import annotations

import shutil
from datetime import date
from pathlib import Path

import pytest
from anagraphe_read import Target

from horai.tracking.io.config import resolve_configuration
from horai.tracking.io.schemas import SchemaSet
from horai.tracking.issues import Issue
from horai.tracking.formats import NAMED, Family
from horai.tracking.loader import LoadedPlan, Origin, load_plan
from horai.tracking.records.plan import Plan
from horai.tracking.records.work import Overhead, Task, Wait
from horai.tracking.resolution import KnownRecord, NameIndex, Resolution, Status

PLANS = Path(__file__).parents[1] / "fixtures" / "plans"


def _load(root: Path, schemas: SchemaSet) -> tuple[LoadedPlan, list[Issue]]:
    return load_plan(resolve_configuration(root, None, {}, root), schemas)


def _plan_a(tmp_path: Path) -> Path:
    """Copy plan A beside an empty folder `repo1`, the second root of its configuration."""
    target = tmp_path / "tracking"
    shutil.copytree(PLANS / "tracking", target)
    (tmp_path / "repo1").mkdir()
    return target


def _plan_e(tmp_path: Path) -> Path:
    """Copy plan E, and return its vault, which holds the configuration."""
    shutil.copytree(PLANS / "repositories", tmp_path / "repositories")
    return tmp_path / "repositories" / "vault"


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _found(resolution: Resolution | Overhead | None) -> tuple[str, str, str | None]:
    """Return the family, the key and the repository of the record found."""
    assert isinstance(resolution, Resolution) and resolution.status is Status.FOUND
    assert resolution.named is not None
    return resolution.named.family, resolution.named.key, resolution.named.repository


# --- Plan E: targets within and across repositories ---------------------------------------------


def test_target_of_the_citing_repository_resolves(tmp_path: Path, schemas: SchemaSet) -> None:
    """`{id}` names a record of the repository that holds the citing file."""
    loaded, issues = _load(_plan_e(tmp_path), schemas)
    assert issues == []
    index = NameIndex(loaded)
    endeavor = loaded.plan.endeavors["tool-release"]
    serves = index.resolve_serves(
        endeavor.serves, loaded.repository(Family.ENDEAVOR, "tool-release")
    )
    assert _found(serves) == (Family.ASSET, "analysis-tool", "tool-repo")
    package = loaded.plan.work_packages["survey-draft"]
    serves = index.resolve_serves(
        package.serves, loaded.repository(Family.WORK_PACKAGE, "survey-draft")
    )
    assert _found(serves) == (Family.DELIVERABLE, "survey-article", "lab-notes")


def test_target_across_repositories_resolves(tmp_path: Path, schemas: SchemaSet) -> None:
    """`{repository, id}` names a record of the repository that it states."""
    loaded, _ = _load(_plan_e(tmp_path), schemas)
    task = loaded.plan.tasks["benchmark-tool"]
    (resolution,) = NameIndex(loaded).resolve_dependencies(
        task.depends_on, loaded.repository(Family.TASK, "benchmark-tool")
    )
    assert resolution.repository == "lab-notes"
    assert _found(resolution) == (Family.TASK, "outline-survey", "lab-notes")
    assert resolution.named is not None and resolution.named.record is not None
    assert (
        resolution.named.record == loaded.plan.work_packages["survey-draft"].tasks["outline-survey"]
    )


def test_target_whose_record_lies_in_another_repository_is_missing(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """`{id}` cited from the vault does not reach the deliverable of `lab-notes`, nor does a
    `{repository, id}` that names the wrong repository."""
    vault = _plan_e(tmp_path)
    _write(
        vault / "notes" / "TODO.yml",
        "_schema: horai:actions@1\ntasks:\n  cite-survey:\n    action: Cite the survey\n"
        "    serves: {id: survey-article}\n"
        "    depends_on:\n      - {'on': {repository: tool-repo, id: outline-survey}}\n"
        "      - {'on': {repository: lab-notes, id: outline-survey}}\n"
        "    events: [{event: created, 'on': 2026-12-10}]\n",
    )
    loaded, issues = _load(vault, schemas)
    assert issues == []
    task = loaded.plan.tasks["cite-survey"]
    index = NameIndex(loaded)
    repository = loaded.repository(Family.TASK, "cite-survey")
    assert repository == "vault"
    serves = index.resolve_serves(task.serves, repository)
    assert serves == Resolution(Target(id="survey-article"), "vault", Status.MISSING)
    wrong, right = index.resolve_dependencies(task.depends_on, repository)
    assert (wrong.status, wrong.repository) == (Status.MISSING, "tool-repo")
    assert _found(right) == (Family.TASK, "outline-survey", "lab-notes")


def test_serves_overhead_is_kept_apart(tmp_path: Path, schemas: SchemaSet) -> None:
    """The constant `overhead` is no target, and an absent `serves` gives no answer."""
    loaded, _ = _load(_plan_e(tmp_path), schemas)
    index = NameIndex(loaded)
    task = loaded.plan.tasks["plan-the-week"]
    assert index.resolve_serves(task.serves, "vault") is Overhead.OVERHEAD
    assert index.resolve_serves(None, "vault") is None


# --- Plan A: excluded keys, intermediate outputs and known records ------------------------------


def test_excluded_key_resolves_to_excluded(tmp_path: Path, schemas: SchemaSet) -> None:
    """A wait that shares the key of the work package `horai-schemas` excludes both, so the
    dependency of `request-data` on that key is excluded, not missing."""
    root = _plan_a(tmp_path)
    _write(
        root / "notes" / "TODO.yml",
        "_schema: horai:actions@1\nwaits:\n  horai-schemas:\n    expects: The schemas\n",
    )
    loaded, _ = _load(root, schemas)
    task = loaded.plan.tasks["request-data"]
    index = NameIndex(loaded)
    (resolution,) = index.resolve_dependencies(
        task.depends_on, loaded.repository(Family.TASK, "request-data")
    )
    assert (resolution.status, resolution.named) == (Status.EXCLUDED, None)
    assert "horai-schemas" in index.excluded and "horai-schemas" not in index.records
    (other,) = index.resolve_dependencies(
        loaded.plan.tasks["request-data"].depends_on, "another-repository"
    )
    assert other.status is Status.EXCLUDED


def test_intermediate_output_resolves_to_its_producing_task(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """`{id: conditional-form}` names the output of `choose-dialect`, and the result holds that
    task."""
    loaded, issues = _load(_plan_a(tmp_path), schemas)
    assert issues == []
    package = loaded.plan.work_packages["horai-schemas"]
    repository = loaded.repository(Family.TASK, "write-common")
    (resolution,) = NameIndex(loaded).resolve_dependencies(
        package.tasks["write-common"].depends_on, repository
    )
    assert _found(resolution) == (Family.INTERMEDIATE_OUTPUT, "conditional-form", repository)
    assert resolution.named is not None
    assert resolution.named.record is package.tasks["choose-dialect"]


def test_known_record_resolves_with_its_completion(tmp_path: Path, schemas: SchemaSet) -> None:
    """A record supplied beyond `tracking` resolves like a record of the plan, in its repository."""
    loaded, _ = _load(_plan_a(tmp_path), schemas)
    repository = loaded.repository(Family.TASK, "request-data")
    meeting = KnownRecord("appointment", "lab-meeting", repository, date(2026, 12, 18))
    index = NameIndex(loaded, [meeting])
    resolution = index.resolve(Target(id="lab-meeting"), repository)
    assert _found(resolution) == ("appointment", "lab-meeting", repository)
    assert resolution.named is not None
    assert (resolution.named.record, resolution.named.completed_on) == (None, date(2026, 12, 18))
    assert NameIndex(loaded).resolve(Target(id="lab-meeting"), repository).status is Status.MISSING


def test_known_record_that_shares_a_key_excludes_every_holder(
    tmp_path: Path, schemas: SchemaSet
) -> None:
    """A known record of the key of a wait excludes both, and two known records of one key
    exclude each other."""
    loaded, _ = _load(_plan_a(tmp_path), schemas)
    repository = loaded.repository(Family.WAIT, "dataset-reply")
    known = [
        KnownRecord("appointment", "dataset-reply", repository),
        KnownRecord("appointment", "seminar", repository),
        KnownRecord("cycle", "seminar", repository),
    ]
    index = NameIndex(loaded, known)
    assert index.resolve(Target(id="dataset-reply"), repository).status is Status.EXCLUDED
    assert index.resolve(Target(id="seminar"), repository).status is Status.EXCLUDED
    assert {key: len(held) for key, held in index.shared.items()} == {
        "dataset-reply": 2,
        "seminar": 2,
    }
    assert _found(index.resolve(Target(id="dataset-release"), repository))[0] == Family.WAIT


@pytest.mark.parametrize(
    ("citing", "found"),
    [(None, True), ("vault", False)],
    ids=["citing-without-identity", "citing-with-identity"],
)
def test_target_from_a_repository_without_identity(citing: str | None, found: bool) -> None:
    """`{id}` cited from a file without identity names a record that has no identity either."""
    plan = Plan(waits={"reply": Wait(key="reply", expects="A reply")}, tasks={})
    loaded = LoadedPlan(plan, {(Family.WAIT, "reply"): Origin("plan/TODO.yml", None)})
    resolution = NameIndex(loaded).resolve(Target(id="reply"), citing)
    assert (resolution.status is Status.FOUND) is found
    assert NameIndex(loaded).resolve(Target("vault", "reply"), None).status is Status.MISSING


def test_every_family_of_a_target_is_indexed(tmp_path: Path, schemas: SchemaSet) -> None:
    """Each record of plan A that a target can name resolves from its own repository, with its
    family, and no other record does."""
    loaded, _ = _load(_plan_a(tmp_path), schemas)
    index = NameIndex(loaded)
    named = {(family, key) for family, key in loaded.origins if family in NAMED}
    assert {(item.family, item.key) for item in index.records.values()} == named
    for family, key in named:
        assert _found(index.resolve(Target(id=key), loaded.repository(family, key)))[:2] == (
            family,
            key,
        )
    archived = index.records["old-reading"]
    assert archived.family == Family.ARCHIVED_TASK and isinstance(archived.record, Task)
