import unittest

from agri_mimo_rag.corpus import DocumentChunk
from agri_mimo_rag.rag import AgriRagAssistant
from agri_mimo_rag.retrieval import BM25Retriever


class AgriRagAssistantTests(unittest.TestCase):
    def test_answer_includes_grounded_citations(self):
        chunks = [
            DocumentChunk(
                chunk_id="maize.md#0",
                source="maize.md",
                title="Maize Nutrient Management",
                text="Maize nitrogen deficiency usually appears as V-shaped yellowing from the leaf tip.",
            ),
            DocumentChunk(
                chunk_id="cotton.md#0",
                source="cotton.md",
                title="Cotton Pest Notes",
                text="Cotton aphids cluster on tender shoots and secrete honeydew.",
            ),
        ]
        assistant = AgriRagAssistant(BM25Retriever(chunks))

        response = assistant.answer("How can I identify maize nitrogen deficiency?", top_k=2)

        self.assertIn("V-shaped yellowing", response.answer)
        self.assertEqual(response.citations[0].source, "maize.md")
        self.assertIn("maize.md#0", response.context)


if __name__ == "__main__":
    unittest.main()
