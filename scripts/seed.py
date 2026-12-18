"""Index the curated corpus with stable IDs and paragraph screening."""

from pathlib import Path
from uuid import UUID, uuid5

from app.rag.schema import load_catalog, metadata_for
from app.rag.store import PgvectorRepository, chunk_text, repository_from_env
from app.security.screening import screen_document


MARKER = "합성 학습 자료, 진료 대체 아님"
NAMESPACE = UUID("73034426-97b4-48a7-bada-997faa13687d")
CATALOG = Path(__file__).resolve().parents[1] / "data" / "catalog.json"


def body_paragraphs(text: str) -> list[str]:
    paragraphs = []
    lines = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line and line != MARKER and not line.startswith("#"):
            lines.append(line)
        elif lines:
            paragraphs.append("\n".join(lines))
            lines.clear()
    if lines:
        paragraphs.append("\n".join(lines))
    return paragraphs


def seed(catalog: Path, repository: PgvectorRepository) -> int:
    total = 0
    for entry in load_catalog(catalog):
        text = entry.file.read_text(encoding="utf-8")
        chunks = []
        for paragraph in body_paragraphs(text):
            excerpt, quarantine_reason = screen_document(paragraph)
            if quarantine_reason is None:
                chunks.extend(chunk_text(excerpt))
        if not chunks:
            raise ValueError(f"No eligible chunks for {entry.doc_id}")
        total += repository.save_document(
            uuid5(NAMESPACE, entry.doc_id), entry.file.name, entry.category,
            metadata_for(entry, repository.embeddings.model), chunks,
        )
    return total


if __name__ == "__main__":
    print(f"{seed(CATALOG, repository_from_env())} chunks indexed")
