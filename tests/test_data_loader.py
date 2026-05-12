import csv
import tempfile
import unittest
from pathlib import Path

from src.data_loader import REQUIRED_FIELDS, load_quality_data


class TestDataLoader(unittest.TestCase):
    def test_load_quality_data_normalizes_numeric_fields(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "quality.csv"
            with path.open("w", encoding="utf-8", newline="") as csv_file:
                writer = csv.DictWriter(csv_file, fieldnames=REQUIRED_FIELDS)
                writer.writeheader()
                writer.writerow(
                    {
                        "date": "2026-05-12",
                        "batch_id": "B1",
                        "machine_id": "M1",
                        "operator": "Ava",
                        "temperature": "72.5",
                        "pressure": "30.1",
                        "dimension": "50.02",
                        "defect_type": "None",
                        "yield_rate": "0.98",
                    }
                )

            rows = load_quality_data(path)

        self.assertEqual(1, len(rows))
        self.assertIsInstance(rows[0]["dimension"], float)
        self.assertEqual(0.98, rows[0]["yield_rate"])

    def test_missing_required_field_raises_error(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "quality.csv"
            path.write_text("date,batch_id\n2026-05-12,B1\n", encoding="utf-8")

            with self.assertRaises(ValueError):
                load_quality_data(path)


if __name__ == "__main__":
    unittest.main()
