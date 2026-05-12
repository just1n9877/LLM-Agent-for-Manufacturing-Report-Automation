# Manufacturing Quality Daily Report

Generated at: 2026-05-13 00:21:54
Generation mode: Rule-based

## Executive Summary

The production dataset contains 5000 records with an average yield rate of 96.91%. The overall process capability is Cp 1.116 and Cpk 1.044. Machines M2, M3, M4 are below the configured yield threshold. The most frequent defect type is Scratch, observed 239 times.

## Key Metrics

- Total records: 5000
- Average yield rate: 96.91%
- Dimension LSL / USL: 49.5 / 50.5
- Cp: 1.116
- Cpk: 1.044

## Machine Yield

| Machine | Yield Rate | Defect Count |
| --- | ---: | ---: |
| M1 | 97.01% | 167 |
| M2 | 96.96% | 162 |
| M3 | 96.87% | 190 |
| M4 | 96.81% | 159 |

## Defect Summary

| Defect Type | Count |
| --- | ---: |
| Scratch | 239 |
| Dimension | 162 |
| Surface | 123 |
| Contamination | 90 |
| Assembly | 64 |

## Dimension Stability

| Machine | Dimension Mean | Dimension Std Dev |
| --- | ---: | ---: |
| M1 | 50.016 | 0.1436 |
| M2 | 50.0437 | 0.1489 |
| M3 | 49.9897 | 0.144 |
| M4 | 50.0844 | 0.145 |

## Anomaly Summary

- Low-yield machines: M2, M3, M4
- High-defect batches: B1004, B1012, B1023, B1026, B1034, B1037, B1058, B1064, B1066, B1068

## Action Items

- Inspect machine calibration for low-yield machines.
- Review low-yield batches and compare operator, temperature, and pressure conditions.
- Review high-defect batches and confirm whether defects cluster by machine or shift.
- Monitor dimension drift and validate process centering against specification limits.
- Check high-frequency defect types and prioritize corrective actions for recurring patterns.

## LLM Prompt Template

```text

You are a manufacturing quality analyst.

Write a concise English daily quality report based on the following SPC and production metrics.

Your report must include:
1. Executive summary
2. Low-yield machines
3. High-defect batches
4. Cp/Cpk interpretation
5. Main defect types
6. Action items

Keep the tone professional, practical, and manufacturing-focused.

Metrics:
{
  "total_records": 5000,
  "average_yield": 0.9691,
  "machine_yield": {
    "M1": 0.9701,
    "M2": 0.9696,
    "M3": 0.9687,
    "M4": 0.9681
  },
  "machine_defects": {
    "M1": 167,
    "M2": 162,
    "M3": 190,
    "M4": 159
  },
  "machine_dimension_stats": {
    "M1": {
      "mean": 50.016,
      "std": 0.1436
    },
    "M2": {
      "mean": 50.0437,
      "std": 0.1489
    },
    "M3": {
      "mean": 49.9897,
      "std": 0.144
    },
    "M4": {
      "mean": 50.0844,
      "std": 0.145
    }
  },
  "process_capability": {
    "cp": 1.116,
    "cpk": 1.044,
    "mean": 50.0321,
    "std": 0.1494
  },
  "low_yield_machines": [
    "M2",
    "M3",
    "M4"
  ],
  "high_defect_batches": [
    "B1004",
    "B1012",
    "B1023",
    "B1026",
    "B1034",
    "B1037",
    "B1058",
    "B1064",
    "B1066",
    "B1068"
  ],
  "major_defect_types": [
    [
      "Scratch",
      239
    ],
    [
      "Dimension",
      162
    ],
    [
      "Surface",
      123
    ],
    [
      "Contamination",
      90
    ],
    [
      "Assembly",
      64
    ]
  ],
  "thresholds": {
    "low_yield_threshold": 0.97,
    "dimension_lsl": 49.5,
    "dimension_usl": 50.5
  }
}

```
