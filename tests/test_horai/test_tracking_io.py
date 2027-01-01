"""Tests of the input and output of `tracking`: the schema set and the resolution of the
configuration."""

from __future__ import annotations

from pathlib import Path

import pytest

from horai.tracking.io.config import ConfigurationError, RecordRoot, resolve_configuration
from horai.tracking.io.schemas import SchemaSet


@pytest.fixture(name="plan_folder")
def fixture_plan_folder(tmp_path: Path) -> Path:
    """An empty folder of a plan with its folder `plan/`, in which a test writes a configuration."""
    target = tmp_path / "plan"
    (target / "plan").mkdir(parents=True)
    return target


def test_every_record_type_has_a_schema(schemas: SchemaSet) -> None:
    """The package ships a schema for each format of `tracking`, and for no other format."""
    expected = {
        "actions",
        "archive",
        "asset",
        "clock-log",
        "configuration",
        "deliverable",
        "endeavor",
        "ideas",
        "inbox",
        "parties",
        "team",
    }
    assert set(schemas.types()) == {f"horai:{name}@1" for name in expected}


def test_configuration_defaults_to_the_current_folder(plan_folder: Path) -> None:
    """Without a configuration file, the current folder is the root and the plan."""
    configuration = resolve_configuration(None, None, {}, plan_folder)
    assert configuration.plan == plan_folder.resolve() and configuration.path is None


def test_configuration_file_found_from_a_subfolder(plan_folder: Path) -> None:
    """From a subfolder, the configuration file of the root is found and read."""
    (plan_folder / "horai.yml").write_text(
        "_schema: horai:configuration@1\ntimezone: Europe/Paris\n"
    )
    configuration = resolve_configuration(None, None, {}, plan_folder / "plan" / "milestones")
    assert (
        configuration.root == plan_folder.resolve()
        and str(configuration.timezone) == "Europe/Paris"
    )


def test_two_configuration_files_compete(plan_folder: Path) -> None:
    """Two places of the root that each hold a configuration file are an error."""
    (plan_folder / "horai.yml").write_text("_schema: horai:configuration@1\n")
    _configuration(plan_folder, "config")
    with pytest.raises(ConfigurationError, match="two places hold a configuration"):
        resolve_configuration(None, None, {}, plan_folder)


def _configuration(root: Path, place: str) -> Path:
    """Write a configuration that names a time zone in the folder `place` of `root`."""
    path = root / place / "horai.yml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("_schema: horai:configuration@1\ntimezone: Europe/Paris\n")
    return path


@pytest.mark.parametrize("place", [".", ".config", "config"])
def test_each_place_of_hodegos_is_searched(plan_folder: Path, place: str) -> None:
    """The root, its `.config/` and its `config/` each hold the configuration file."""
    path = _configuration(plan_folder, place)
    configuration = resolve_configuration(None, None, {}, plan_folder / "plan")
    assert configuration.root == plan_folder.resolve() and configuration.path == path
    assert str(configuration.timezone) == "Europe/Paris"


def test_file_in_another_folder_is_not_searched(plan_folder: Path) -> None:
    """A configuration file outside the three places is not found."""
    _configuration(plan_folder, "settings")
    configuration = resolve_configuration(None, None, {}, plan_folder)
    assert configuration.path is None and configuration.root == plan_folder.resolve()


def test_file_in_another_folder_is_reached_by_its_name(plan_folder: Path) -> None:
    """`--config` and `HORAI_CONFIG` reach a configuration file outside the three places alike."""
    path = _configuration(plan_folder, "settings")
    relative = Path("settings/horai.yml")
    by_option = resolve_configuration(None, relative, {}, plan_folder)
    variables = {"HORAI_ROOT": str(plan_folder), "HORAI_CONFIG": str(path)}
    by_variables = resolve_configuration(None, None, variables, plan_folder / "plan")
    assert by_option == by_variables
    assert by_option.path == path and by_option.root == plan_folder.resolve()


def test_options_prevail_over_the_variables(plan_folder: Path, tmp_path: Path) -> None:
    """`--root` and `--config` prevail over `HORAI_ROOT` and `HORAI_CONFIG`."""
    path = _configuration(plan_folder, "settings")
    variables = {"HORAI_ROOT": str(tmp_path), "HORAI_CONFIG": str(tmp_path / "absent.yml")}
    configuration = resolve_configuration(plan_folder, path, variables, tmp_path)
    assert configuration.root == plan_folder.resolve() and configuration.path == path


def test_configuration_at_an_arbitrary_path(plan_folder: Path, tmp_path: Path) -> None:
    """A configuration file at any path, named by option or by variable, names the plan."""
    custom = tmp_path / "elsewhere" / "settings.yml"
    custom.parent.mkdir()
    custom.write_text(f"_schema: horai:configuration@1\nplan: {plan_folder}\n")
    by_option = resolve_configuration(None, custom, {}, tmp_path)
    by_variable = resolve_configuration(None, None, {"HORAI_CONFIG": str(custom)}, tmp_path)
    assert by_option.plan == by_variable.plan == plan_folder.resolve()


@pytest.mark.parametrize(
    "content",
    [
        "_schema: other:configuration@1\n",
        "_schema: horai:configuration@1\nbogus: 1\n",
        "_schema: horai:configuration@1\ntimezone: Mars/Olympus\n",
    ],
)
def test_invalid_configuration_is_an_error(plan_folder: Path, content: str) -> None:
    """A configuration of another format, with an unknown key or an unknown zone, is an error."""
    (plan_folder / "horai.yml").write_text(content)
    with pytest.raises(ConfigurationError):
        resolve_configuration(None, None, {}, plan_folder)


def test_named_configuration_must_exist(plan_folder: Path) -> None:
    """An absent file named by `--config` or `HORAI_CONFIG` is an error that names its source."""
    with pytest.raises(ConfigurationError, match="not found.*named by --config"):
        resolve_configuration(None, plan_folder / "absent.yml", {}, plan_folder)
    with pytest.raises(ConfigurationError, match="not found.*named by HORAI_CONFIG"):
        resolve_configuration(None, None, {"HORAI_CONFIG": "absent.yml"}, plan_folder)


# --- Roots of the records ---------------------------------------------------------------------


def _workspace(plan_folder: Path) -> Path:
    """A workspace holding the plan as its central folder, beside a folder `lexicon`."""
    workspace = plan_folder.parent / "workspace"
    plan_folder.rename(workspace)
    (workspace / "lexicon").mkdir()
    return workspace


STORE = """_schema: horai:actions@1
tasks:
  {key}:
    action: Do the work of {key}
    events: [{{event: created, 'on': 2026-12-01}}]
"""


def _current_workspace(tmp_path: Path, stores: dict[str, str]) -> Path:
    """A workspace that is its own central folder, in the formats that the schemas still hold,
    with one store per folder of `stores`, each holding one task under the key that it names."""
    workspace = (tmp_path / "workspace").resolve()
    workspace.mkdir()
    for folder, key in stores.items():
        (workspace / folder).mkdir(parents=True, exist_ok=True)
        (workspace / folder / "TODO.yml").write_text(STORE.format(key=key))
    return workspace


def test_configuration_without_roots_reads_the_root_of_the_plan(tmp_path: Path) -> None:
    """Without the key `roots`, with or without a configuration file, the root of the plan is the
    one root of the records."""
    workspace = _current_workspace(tmp_path, {"lexicon": "glossary-skeleton"})
    for content in (None, "_schema: horai:configuration@1\nexclude: [archive]\n"):
        if content is not None:
            (workspace / "horai.yml").write_text(content)
        configuration = resolve_configuration(None, None, {}, workspace)
        assert configuration.record_roots == (RecordRoot(workspace),)


def test_configuration_declares_the_roots(plan_folder: Path) -> None:
    """The roots and the exclusions of the configuration resolve from the root of the plan."""
    workspace = _workspace(plan_folder)
    (workspace / "horai.yml").write_text(
        "_schema: horai:configuration@1\nroots: [lexicon]\nexclude: [archive]\n"
    )
    configuration = resolve_configuration(None, None, {}, workspace)
    assert configuration.exclude == ("archive",)
    assert configuration.record_roots == (RecordRoot((workspace / "lexicon").resolve()),)


def test_root_states_its_own_exclusions(plan_folder: Path) -> None:
    """An entry of `roots` may be a mapping `{path, exclude}`, whose patterns belong to it."""
    workspace = _workspace(plan_folder)
    (workspace / "horai.yml").write_text(
        "_schema: horai:configuration@1\nexclude: [archive]\n"
        "roots: [., {path: lexicon, exclude: [drafts, old/notes]}]\n"
    )
    configuration = resolve_configuration(None, None, {}, workspace)
    assert configuration.record_roots == (
        RecordRoot(workspace.resolve()),
        RecordRoot((workspace / "lexicon").resolve(), ("drafts", "old/notes")),
    )
    assert configuration.exclude == ("archive",)


def test_missing_root_is_kept_and_marked_missing(plan_folder: Path) -> None:
    """A root absent on the machine is no error: the configuration keeps it, marked missing."""
    workspace = _workspace(plan_folder)
    (workspace / "horai.yml").write_text(
        "_schema: horai:configuration@1\nroots: [lexicon, ../absent]\n"
    )
    configuration = resolve_configuration(None, None, {}, workspace)
    assert configuration.record_roots[1] == RecordRoot(
        (workspace.parent / "absent").resolve(), missing=True
    )
    assert configuration.record_roots[0] == RecordRoot((workspace / "lexicon").resolve())


def test_roots_resolve_from_the_root_of_the_plan(plan_folder: Path) -> None:
    """From another folder, `HORAI_ROOT` reaches the plan, and its roots resolve from that root."""
    workspace = _workspace(plan_folder)
    _configuration(workspace, "config").write_text(
        "_schema: horai:configuration@1\nroots: [., lexicon]\n"
    )
    elsewhere = workspace / "lexicon"
    configuration = resolve_configuration(None, None, {"HORAI_ROOT": str(workspace)}, elsewhere)
    assert [root.path for root in configuration.record_roots] == [
        workspace.resolve(),
        elsewhere.resolve(),
    ]


@pytest.mark.parametrize(
    "roots",
    ["[TODO.yml]", "[{path: lexicon, excluded: [drafts]}]", "[{exclude: [drafts]}]"],
)
def test_invalid_root_is_an_error(plan_folder: Path, roots: str) -> None:
    """A root that names a file, or a mapping outside `{path, exclude}`, is an error."""
    workspace = _workspace(plan_folder)
    (workspace / "TODO.yml").write_text("")
    (workspace / "horai.yml").write_text(f"_schema: horai:configuration@1\nroots: {roots}\n")
    with pytest.raises(ConfigurationError):
        resolve_configuration(None, None, {}, workspace)


def test_empty_list_of_roots_is_an_error(tmp_path: Path) -> None:
    """`roots: []` states no root, so that the central folder lies under none: an error."""
    workspace = _current_workspace(tmp_path, {})
    (workspace / "horai.yml").write_text("_schema: horai:configuration@1\nroots: []\n")
    with pytest.raises(ConfigurationError, match="should be non-empty"):
        resolve_configuration(None, None, {}, workspace)
