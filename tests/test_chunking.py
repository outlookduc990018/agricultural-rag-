import unittest

from agri_mimo_rag.corpus import chunk_text


class ChunkTextTests(unittest.TestCase):
    def test_chunk_text_preserves_metadata_and_overlap(self):
        text = "\n\n".join(
            [
                "Wheat seedling blight is common in wet, cool fields.",
                "Healthy seed treatment and drainage reduce the risk.",
                "Nitrogen should be applied in split doses during tillering.",
            ]
        )

        chunks = chunk_text(
            text,
            source="wheat.md",
            title="Wheat Guide",
            chunk_size=12,
            overlap=3,
        )

        self.assertGreaterEqual(len(chunks), 2)
        self.assertEqual(chunks[0].source, "wheat.md")
        self.assertEqual(chunks[0].title, "Wheat Guide")
        self.assertEqual(chunks[0].chunk_id, "wheat.md#0")
        self.assertIn("Wheat", chunks[0].text)
        self.assertTrue(set(chunks[0].tokens[-3:]).intersection(chunks[1].tokens[:5]))


if __name__ == "__main__":
    unittest.main()
