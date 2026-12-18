import json
import os
import unittest

from app.rag.schema import Category, load_catalog
from app.rag.store import TOP_K
from tests.test_schema import CATALOG, ROOT
from tests.test_store import DatabaseFixture


EVALUATION = ROOT / "data/eval.json"


def load_evaluation():
    return json.loads(EVALUATION.read_text(encoding="utf-8"))


class EvaluationContractTests(unittest.TestCase):
    def test_questions_have_valid_references(self):
        cases = load_evaluation()
        self.assertEqual(len(cases), 12)
        self.assertEqual(len({case["questionId"] for case in cases}), 12)
        catalog = {entry.doc_id: entry.category for entry in load_catalog(CATALOG)}
        for case in cases:
            with self.subTest(question=case["questionId"]):
                self.assertTrue(case["query"].strip())
                self.assertTrue(case["expectedDocIds"])
                for doc_id in case["expectedDocIds"]:
                    self.assertEqual(catalog[doc_id], Category(case["category"]))


class EvaluationTests(DatabaseFixture):
    def test_eval_top_k_hits(self):
        cases = load_evaluation()
        misses = []
        for case in cases:
            # Global Top-K prevents a four-document category from making the hit test automatic.
            rows = self.repository.search(None, case["query"])
            self.assertEqual(len(rows), TOP_K)
            doc_ids = {row["metadata"]["docId"] for row in rows}
            if doc_ids.isdisjoint(case["expectedDocIds"]):
                misses.append(case["questionId"])
        hits = len(cases) - len(misses)
        minimum = int(os.environ.get("RAG_EVAL_MIN_HITS", "10"))
        self.assertTrue(1 <= minimum <= len(cases))
        self.assertGreaterEqual(hits, minimum, f"{hits}/{len(cases)} hits; misses: {misses}")

    def test_eval_category_filter(self):
        for case in load_evaluation():
            category = Category(case["category"])
            with self.subTest(question=case["questionId"]):
                rows = self.repository.search(category, case["query"])
                self.assertEqual(len(rows), 4)
                self.assertTrue(all(row["category"] == category for row in rows))
