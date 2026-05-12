import unittest

from src.quality_analyzer import analyze_quality


class TestQualityAnalyzer(unittest.TestCase):
    def test_analyze_quality_calculates_core_metrics(self):
        records = [
            _record("B1", "M1", 49.9, "None", 0.99),
            _record("B2", "M1", 50.0, "Scratch", 0.98),
            _record("B3", "M2", 50.1, "None", 0.96),
            _record("B4", "M2", 50.2, "Dimension", 0.95),
        ]

        analysis = analyze_quality(records, low_yield_threshold=0.97)

        self.assertEqual(4, analysis["total_records"])
        self.assertEqual(["M2"], analysis["low_yield_machines"])
        self.assertEqual(1, analysis["machine_defects"]["M1"])
        self.assertEqual(1, analysis["machine_defects"]["M2"])
        self.assertGreater(analysis["process_capability"]["cp"], 0)
        self.assertGreater(analysis["process_capability"]["cpk"], 0)


def _record(batch_id, machine_id, dimension, defect_type, yield_rate):
    return {
        "date": "2026-05-12",
        "batch_id": batch_id,
        "machine_id": machine_id,
        "operator": "Ava",
        "temperature": 72.0,
        "pressure": 30.0,
        "dimension": dimension,
        "defect_type": defect_type,
        "yield_rate": yield_rate,
    }


if __name__ == "__main__":
    unittest.main()
