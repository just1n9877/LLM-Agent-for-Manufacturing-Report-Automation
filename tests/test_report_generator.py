import unittest

from src.report_generator import ManufacturingReportGenerator


class FakeLLMClient:
    def generate(self, prompt):
        return "LLM-generated manufacturing report with Cpk interpretation and action items."


class TestReportGenerator(unittest.TestCase):
    def test_rule_based_report_contains_required_sections(self):
        report = ManufacturingReportGenerator().generate_report(_analysis())

        self.assertIn("Executive Summary", report)
        self.assertIn("Action Items", report)
        self.assertIn("Cpk", report)

    def test_llm_mode_uses_client_when_available(self):
        report = ManufacturingReportGenerator(llm_client=FakeLLMClient()).generate_report(
            _analysis(),
            use_llm=True,
        )

        self.assertIn("Generation mode: LLM", report)
        self.assertIn("LLM-generated manufacturing report", report)

    def test_llm_mode_falls_back_without_client(self):
        report = ManufacturingReportGenerator().generate_report(_analysis(), use_llm=True)

        self.assertIn("Generation mode: Rule-based", report)
        self.assertIn("LLM fallback", report)


def _analysis():
    return {
        "total_records": 4,
        "average_yield": 0.97,
        "machine_yield": {"M1": 0.98, "M2": 0.96},
        "machine_defects": {"M1": 1, "M2": 2},
        "machine_dimension_stats": {
            "M1": {"mean": 50.0, "std": 0.1},
            "M2": {"mean": 50.2, "std": 0.2},
        },
        "process_capability": {"cp": 1.2, "cpk": 1.0, "mean": 50.1, "std": 0.15},
        "low_yield_machines": ["M2"],
        "high_defect_batches": ["B2"],
        "major_defect_types": [("Scratch", 2)],
        "thresholds": {
            "low_yield_threshold": 0.97,
            "dimension_lsl": 49.5,
            "dimension_usl": 50.5,
        },
    }


if __name__ == "__main__":
    unittest.main()
