"""Catalog and metadata contract for the public document corpus."""

import json
import re
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path


SCHEMA_VERSION = "psych-doc-v1"


class Category(StrEnum):
    MED_GUIDE = "MED_GUIDE"
    INTAKE_ITEM = "INTAKE_ITEM"
    HEALTH_FAQ = "HEALTH_FAQ"


DOC_ID = re.compile(r"(MG|IN|FQ)[0-9]{2}")
PREFIX = {Category.MED_GUIDE: "MG", Category.INTAKE_ITEM: "IN", Category.HEALTH_FAQ: "FQ"}
REQUIRED = ("schemaVersion", "docId", "title", "sourceType", "sourceName",
            "sourceVersion", "license", "language", "embeddingModel")
SOURCE_TYPES = frozenset({"synthetic", "public"})


@dataclass(frozen=True)
class CatalogEntry:
    doc_id: str
    category: Category
    title: str
    source_type: str
    source_name: str
    source_version: str
    license: str
    file: Path


def _required_text(record: dict, key: str) -> str:
    value = record.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be a nonempty string")
    return value


def load_catalog(path: Path) -> tuple[CatalogEntry, ...]:
    records = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(records, list):
        raise ValueError("Catalog must be an array")
    directory = path.resolve().parent
    seen = set()
    entries = []
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("Catalog entries must be objects")
        category = Category(_required_text(record, "category"))
        doc_id = _required_text(record, "docId")
        match = DOC_ID.fullmatch(doc_id)
        if match is None or match[1] != PREFIX[category]:
            raise ValueError("docId prefix must match category")
        if doc_id in seen:
            raise ValueError(f"Duplicate document ID: {doc_id}")
        seen.add(doc_id)
        source_type = _required_text(record, "sourceType")
        if source_type not in SOURCE_TYPES:
            raise ValueError("Unknown sourceType")
        relative_file = Path(_required_text(record, "file"))
        file = (directory / relative_file).resolve()
        if relative_file.is_absolute() or not file.is_relative_to(directory) or file.suffix != ".md":
            raise ValueError("Expected a Markdown file within the catalog directory")
        entries.append(CatalogEntry(
            doc_id, category, _required_text(record, "title"), source_type,
            _required_text(record, "sourceName"), _required_text(record, "sourceVersion"),
            _required_text(record, "license"), file,
        ))
    return tuple(entries)


def validate_metadata(metadata: dict) -> dict:
    if not isinstance(metadata, dict):
        raise ValueError("Metadata must be an object")
    for key in REQUIRED:
        _required_text(metadata, key)
    if metadata["schemaVersion"] != SCHEMA_VERSION:
        raise ValueError("Unknown schemaVersion")
    if DOC_ID.fullmatch(metadata["docId"]) is None:
        raise ValueError("Invalid docId")
    if metadata["sourceType"] not in SOURCE_TYPES:
        raise ValueError("Unknown sourceType")
    return metadata


def metadata_for(entry: CatalogEntry, embedding_model: str) -> dict:
    return validate_metadata({
        "schemaVersion": SCHEMA_VERSION,
        "docId": entry.doc_id,
        "title": entry.title,
        "sourceType": entry.source_type,
        "sourceName": entry.source_name,
        "sourceVersion": entry.source_version,
        "license": entry.license,
        "language": "ko",
        "embeddingModel": embedding_model,
    })
