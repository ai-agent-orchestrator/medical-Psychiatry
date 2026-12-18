import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from app.rag.schema import Category, load_catalog, metadata_for, validate_metadata


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "catalog.json"
MARKER = "합성 학습 자료, 진료 대체 아님"


class SchemaTests(unittest.TestCase):
    def load_modified_catalog(self, **replace):
        records = json.loads(CATALOG.read_text(encoding="utf-8"))
        records[0].update(replace)
        with tempfile.TemporaryDirectory() as directory:
            catalog = Path(directory) / "catalog.json"
            catalog.write_text(json.dumps(records), encoding="utf-8")
            return load_catalog(catalog)

    def test_doc_id_prefix_matches_category(self):
        with self.assertRaisesRegex(ValueError, "prefix"):
            self.load_modified_catalog(docId="FQ99")

    def test_duplicate_document_id_rejected(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.load_modified_catalog(docId="MG02")

    def test_metadata_requires_license(self):
        with self.assertRaisesRegex(ValueError, "license"):
            self.load_modified_catalog(license=" ")
        metadata = metadata_for(load_catalog(CATALOG)[0], "demo-hash-v1")
        del metadata["license"]
        with self.assertRaisesRegex(ValueError, "license"):
            validate_metadata(metadata)

    def test_unknown_source_type_rejected(self):
        with self.assertRaisesRegex(ValueError, "sourceType"):
            self.load_modified_catalog(sourceType="private")
        metadata = metadata_for(load_catalog(CATALOG)[0], "demo-hash-v1")
        metadata["sourceType"] = "private"
        with self.assertRaisesRegex(ValueError, "sourceType"):
            validate_metadata(metadata)

    def test_catalog_has_four_per_category(self):
        self.assertEqual(Counter(e.category for e in load_catalog(CATALOG)),
                         {category: 4 for category in Category})

    def test_every_document_has_license(self):
        for entry in load_catalog(CATALOG):
            with self.subTest(doc=entry.doc_id):
                self.assertEqual(entry.license, "CC0-1.0")
                self.assertEqual(entry.source_type, "synthetic")
                self.assertTrue(entry.file.is_file())
                validate_metadata(metadata_for(entry, "demo-hash-v1"))

    def test_med_guides_use_fictional_names(self):
        names = dict(zip(("MG01", "MG02", "MG03", "MG04"), "ABCD", strict=True))
        for entry, text in corpus(Category.MED_GUIDE):
            with self.subTest(doc=entry.doc_id):
                self.assertRegex(text, rf"가상 약 모의정{names[entry.doc_id]}(?:[가-힣]|\s)")
                self.assertTrue(text.removesuffix(MARKER).rstrip().endswith(
                    "복용은 처방한 의사·약사 안내를 따릅니다."
                ))

    def test_med_guides_have_no_dose_numbers(self):
        for entry, text in corpus(Category.MED_GUIDE):
            with self.subTest(doc=entry.doc_id):
                self.assertNotRegex(text, r"\d")

    def test_intake_items_have_no_scores(self):
        for entry, text in corpus(Category.INTAKE_ITEM):
            with self.subTest(doc=entry.doc_id):
                body = [line for line in text.splitlines()
                        if line and not line.startswith("#") and line != MARKER]
                self.assertTrue(body)
                self.assertTrue(all(line.endswith("?") for line in body))
                self.assertNotRegex(text, r"\d|점수|합계|판정|척도|PHQ|GAD")

    def test_documents_end_with_marker(self):
        for entry, text in corpus():
            with self.subTest(doc=entry.doc_id):
                self.assertEqual(text.splitlines()[-1], MARKER)

    def test_no_medical_judgement(self):
        rules = json.loads((ROOT / "rules" / "output-medical-v1.json").read_text(encoding="utf-8"))
        for entry, text in corpus():
            with self.subTest(doc=entry.doc_id):
                self.assertFalse(any(phrase in text for phrase in rules["phrases"]))

    def test_no_legacy_terms(self):
        terms = ("le" + "gal", "law" + "yer", "변호" + "사", "법" + "률",
                 "case" + "Type", "CI" + "VIL", "CRIM" + "INAL", "의뢰" + "인",
                 "원" + "고", "피" + "고")
        for file in ROOT.rglob("*"):
            if file.name == "SOURCES.md" or file.suffix not in {".json", ".md", ".py", ".sql", ".txt"}:
                continue
            text = file.read_text(encoding="utf-8").casefold()
            with self.subTest(file=file.relative_to(ROOT)):
                self.assertFalse(any(term.casefold() in text for term in terms))


def corpus(category=None):
    return [(entry, entry.file.read_text(encoding="utf-8").strip())
            for entry in load_catalog(CATALOG) if category is None or category == entry.category]
