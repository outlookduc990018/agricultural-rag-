import unittest

from agri_mimo_rag.agents.experiment_report import build_experiment_report
from agri_mimo_rag.agents.pest_diagnosis import diagnose_pest_or_disease


class AgentTests(unittest.TestCase):
    def test_experiment_report_has_expected_sections(self):
        report = build_experiment_report(
            crop="wheat",
            objective="compare nitrogen split application strategies",
            treatments=["baseline", "split nitrogen"],
            observations=["split nitrogen increased tiller number", "lodging risk stayed low"],
        )

        self.assertIn("Objective", report)
        self.assertIn("split nitrogen", report)
        self.assertIn("Next Steps", report)

    def test_pest_diagnosis_ranks_likely_issue(self):
        diagnosis = diagnose_pest_or_disease(
            crop="rice",
            symptoms="spindle shaped lesions on leaves after humid nights",
            field_context="dense canopy and recent rainfall",
        )

        self.assertEqual(diagnosis[0].name, "Rice blast")
        self.assertGreater(diagnosis[0].score, 0)
        self.assertIn("humid", " ".join(diagnosis[0].matched_signals))


if __name__ == "__main__":
    unittest.main()
