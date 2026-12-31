"""
The JSON Schemas of the records, shipped as package data.

Each record type has one schema file in ``horai/data/schemas``, and the definitions shared by
several types live in ``common.v1.schema.yml``. The schemas are the contract of the record formats:
horai validates every file against them, and Ekphrasis builds its forms from them. A logical target
references the resource ``addressing.v1`` of Anagraphe by its absolute ``$id``; `anagraphe-read`
ships that resource, which the registry of the validators holds beside the schemas of horai.
"""

from __future__ import annotations

from collections.abc import Iterator
from importlib.resources import files
from typing import Any

from anagraphe_read import ADDRESSING_ID, addressing_schema
from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import ValidationError
from referencing import Registry
from referencing.jsonschema import DRAFT202012

from .yaml_loader import load_yaml


class SchemaSet:
    """The validators of every record type, keyed by the value of `_schema`.

    Examples
    --------
    >>> schemas = SchemaSet.load()
    >>> "horai:actions@1" in schemas.types()
    True
    """

    def __init__(self, documents: dict[str, dict[str, Any]]) -> None:
        resources = [(doc["$id"], DRAFT202012.create_resource(doc)) for doc in documents.values()]
        resources.append((ADDRESSING_ID, DRAFT202012.create_resource(addressing_schema())))
        registry: Registry = Registry().with_resources(resources)
        self._validators: dict[str, Draft202012Validator] = {}
        for name, document in documents.items():
            if name.partition(".v")[0] == "common":
                continue
            constant = document["properties"]["_schema"]["const"]
            self._validators[constant] = Draft202012Validator(
                document, registry=registry, format_checker=FormatChecker()
            )

    @classmethod
    def load(cls) -> SchemaSet:
        """Load the schema files shipped with the package."""
        documents = {}
        for entry in files("horai").joinpath("data", "schemas").iterdir():
            if entry.name.endswith(".schema.yml"):
                documents[entry.name.removesuffix(".schema.yml")] = load_yaml(
                    entry.read_text(encoding="utf-8")
                )
        return cls(documents)

    def types(self) -> list[str]:
        """Return the identifiers of the record types, such as ``horai:actions@1``."""
        return sorted(self._validators)

    def errors(self, schema_id: str, data: Any) -> Iterator[str]:
        """Yield one message per violation of the schema `schema_id` by `data`.

        Each message starts with the path of the value at fault, such as ``tasks/0/budget``. A
        violated `pattern` or `format` is stated by the description of its schema, and a violated
        `not` by the description of the negated schema, when the schema holds one.
        """
        validator = self._validators[schema_id]
        leaves = [leaf for error in validator.iter_errors(data) for leaf in _closest(error)]
        for error in sorted(leaves, key=lambda e: list(map(str, e.absolute_path))):
            location = "/".join(str(part) for part in error.absolute_path) or "(root)"
            description = (
                error.schema.get("description") if isinstance(error.schema, dict) else None
            )
            negated = error.validator_value if error.validator == "not" else None
            if error.validator in ("pattern", "format") and description:
                yield f"{location}: {error.instance!r} is not {description}"
            elif isinstance(negated, dict) and negated.get("description"):
                yield f"{location}: {negated["description"]}"
            else:
                yield f"{location}: {error.message}"


def _closest(error: ValidationError) -> list[ValidationError]:
    """Return the violations to report for `error`.

    A value that matches none of the alternatives of a `oneOf`, such as the variants of a task, is
    reported by the violations of the alternative that it comes closest to: the alternative with
    the fewest violations, each unexpected key counting as one, the first one on a tie. Any other
    error is reported as it stands.
    """
    if error.validator != "oneOf" or not error.context:
        return [error]
    branches: dict[int, list[ValidationError]] = {}
    for sub in error.context:
        branches.setdefault(int(sub.relative_schema_path[0]), []).append(sub)
    closest = min(branches.values(), key=lambda subs: sum(_weight(sub) for sub in subs))
    return [leaf for sub in closest for leaf in _closest(sub)]


def _weight(error: ValidationError) -> int:
    """Count the violations that `error` states: one per unexpected key, else one."""
    if error.validator == "additionalProperties" and isinstance(error.instance, dict):
        declared = error.schema.get("properties", {}) if isinstance(error.schema, dict) else {}
        return max(1, sum(1 for key in error.instance if key not in declared))
    return 1
