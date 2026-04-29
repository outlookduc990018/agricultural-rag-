import unittest

from agri_mimo_rag.corpus import DocumentChunk
from agri_mimo_rag.retrieval import BM25Retriever


class BM25RetrieverTests(unittest.TestCase):
    def test_retrieves_agriculture_chunk_with_citation_metadata(self):
        chunks = [
            DocumentChunk(
                chunk_id="rice.md#0",
                source="rice.md",
                title="Rice Diseases",
                text="Rice blast causes spindle-shaped lesions on leaves and neck blast at heading.",
            ),
            DocumentChunk(
                chunk_id="soil.md#0",
                source="soil.md",
                title="Soil Fertility",
                text="Soil organic matter improves water retention and nutrient buffering.",
            ),
        ]

        retriever = BM25Retriever(chunks)
        results = retriever.search("rice blast leaf lesions", top_k=1)

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].chunk.chunk_id, "rice.md#0")
        self.assertGreater(results[0].score, 0)
        self.assertIn("Rice blast", results[0].chunk.text)


if __name__ == "__main__":
    unittest.main()
