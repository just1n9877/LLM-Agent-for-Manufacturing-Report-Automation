import json


MANUFACTURING_REPORT_PROMPT = """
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
{metrics}
"""


def build_manufacturing_report_prompt(analysis):
    metrics = json.dumps(analysis, indent=2, ensure_ascii=False)
    return MANUFACTURING_REPORT_PROMPT.format(metrics=metrics)
