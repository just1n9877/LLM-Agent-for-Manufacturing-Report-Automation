from collections import Counter, defaultdict
from statistics import mean, stdev


DEFAULT_SPEC_LIMITS = {
    "dimension_lsl": 49.5,
    "dimension_usl": 50.5,
}


def analyze_quality(records, spec_limits=None, low_yield_threshold=0.97):
    spec = spec_limits or DEFAULT_SPEC_LIMITS
    dimensions = [row["dimension"] for row in records]

    machine_groups = _group_by(records, "machine_id")
    batch_groups = _group_by(records, "batch_id")
    defect_rows = [row for row in records if _has_defect(row["defect_type"])]

    machine_yield = {
        machine: round(mean(row["yield_rate"] for row in rows), 4)
        for machine, rows in sorted(machine_groups.items())
    }
    machine_defects = {
        machine: sum(1 for row in rows if _has_defect(row["defect_type"]))
        for machine, rows in sorted(machine_groups.items())
    }
    machine_dimension_stats = {
        machine: _dimension_stats([row["dimension"] for row in rows])
        for machine, rows in sorted(machine_groups.items())
    }
    batch_defects = {
        batch: sum(1 for row in rows if _has_defect(row["defect_type"]))
        for batch, rows in sorted(batch_groups.items())
    }
    defect_type_counts = Counter(row["defect_type"] for row in defect_rows)

    high_defect_batches = [
        batch
        for batch, count in sorted(batch_defects.items(), key=lambda item: (-item[1], item[0]))
        if count > 0
    ][:10]

    return {
        "total_records": len(records),
        "average_yield": round(mean(row["yield_rate"] for row in records), 4) if records else 0,
        "machine_yield": machine_yield,
        "machine_defects": machine_defects,
        "machine_dimension_stats": machine_dimension_stats,
        "process_capability": _process_capability(dimensions, spec["dimension_lsl"], spec["dimension_usl"]),
        "low_yield_machines": [
            machine for machine, value in machine_yield.items() if value < low_yield_threshold
        ],
        "high_defect_batches": high_defect_batches,
        "major_defect_types": defect_type_counts.most_common(5),
        "thresholds": {
            "low_yield_threshold": low_yield_threshold,
            "dimension_lsl": spec["dimension_lsl"],
            "dimension_usl": spec["dimension_usl"],
        },
    }


def _group_by(records, field):
    groups = defaultdict(list)
    for row in records:
        groups[row[field]].append(row)
    return groups


def _has_defect(defect_type):
    return defect_type.strip().lower() not in {"", "none", "nan"}


def _dimension_stats(values):
    return {
        "mean": round(mean(values), 4),
        "std": round(stdev(values), 4) if len(values) > 1 else 0,
    }


def _process_capability(values, lsl, usl):
    if len(values) < 2:
        return {"cp": 0, "cpk": 0, "mean": 0, "std": 0}

    dimension_mean = mean(values)
    dimension_std = stdev(values)
    if dimension_std == 0:
        return {
            "cp": 0,
            "cpk": 0,
            "mean": round(dimension_mean, 4),
            "std": 0,
        }

    cp = (usl - lsl) / (6 * dimension_std)
    cpu = (usl - dimension_mean) / (3 * dimension_std)
    cpl = (dimension_mean - lsl) / (3 * dimension_std)
    return {
        "cp": round(cp, 3),
        "cpk": round(min(cpu, cpl), 3),
        "mean": round(dimension_mean, 4),
        "std": round(dimension_std, 4),
    }
