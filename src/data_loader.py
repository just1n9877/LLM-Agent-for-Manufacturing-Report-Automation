import csv
from pathlib import Path


REQUIRED_FIELDS = [
    "date",
    "batch_id",
    "machine_id",
    "operator",
    "temperature",
    "pressure",
    "dimension",
    "defect_type",
    "yield_rate",
]


def load_quality_data(file_path):
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Input CSV not found: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        _validate_fields(reader.fieldnames)
        return [_normalize_row(row) for row in reader]


def _validate_fields(fieldnames):
    missing = [field for field in REQUIRED_FIELDS if field not in (fieldnames or [])]
    if missing:
        raise ValueError(f"Missing required CSV fields: {', '.join(missing)}")


def _normalize_row(row):
    normalized = dict(row)
    for field in ["temperature", "pressure", "dimension", "yield_rate"]:
        normalized[field] = float(normalized[field])
    return normalized
