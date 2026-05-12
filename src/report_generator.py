from datetime import datetime

from src.prompts import build_manufacturing_report_prompt


class ManufacturingReportGenerator:
    def __init__(self, llm_client=None):
        self.llm_client = llm_client
        self.llm_error = None

    def generate_report(self, analysis, use_llm=False):
        self.llm_error = None
        prompt = build_manufacturing_report_prompt(analysis)
        llm_report = self._llm_report(prompt) if use_llm else None
        summary = llm_report or self._rule_based_summary(analysis)
        action_items = self._action_items(analysis)
        mode = "LLM" if llm_report else "Rule-based"
        header = [
            "# Manufacturing Quality Daily Report",
            "",
            f"Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Generation mode: {mode}",
        ]
        if self.llm_error:
            header.append(_llm_fallback_note(self.llm_error))

        return "\n".join(
            header
            + [
                "",
                "## Executive Summary",
                "",
                summary,
                "",
                "## Key Metrics",
                "",
                f"- Total records: {analysis['total_records']}",
                f"- Average yield rate: {_pct(analysis['average_yield'])}",
                f"- Dimension LSL / USL: {analysis['thresholds']['dimension_lsl']} / {analysis['thresholds']['dimension_usl']}",
                f"- Cp: {analysis['process_capability']['cp']}",
                f"- Cpk: {analysis['process_capability']['cpk']}",
                "",
                "## Machine Yield",
                "",
                _machine_yield_table(analysis),
                "",
                "## Defect Summary",
                "",
                _defect_summary(analysis),
                "",
                "## Dimension Stability",
                "",
                _dimension_table(analysis),
                "",
                "## Anomaly Summary",
                "",
                _anomaly_summary(analysis),
                "",
                "## Action Items",
                "",
                "\n".join(f"- {item}" for item in action_items),
                "",
                "## LLM Prompt Template",
                "",
                "```text",
                prompt,
                "```",
                "",
            ]
        )

    def _llm_report(self, prompt):
        if not self.llm_client:
            self.llm_error = "No API key was found in .env or environment variables."
            return None
        try:
            return self.llm_client.generate(prompt)
        except Exception as error:
            self.llm_error = str(error)
            return None

    def _rule_based_summary(self, analysis):
        low_yield = analysis["low_yield_machines"]
        cpk = analysis["process_capability"]["cpk"]
        defect_types = analysis["major_defect_types"]

        sentences = [
            f"The production dataset contains {analysis['total_records']} records with an average yield rate of {_pct(analysis['average_yield'])}.",
            f"The overall process capability is Cp {analysis['process_capability']['cp']} and Cpk {cpk}.",
        ]
        if low_yield:
            sentences.append(f"Machines {', '.join(low_yield)} are below the configured yield threshold.")
        else:
            sentences.append("No machine is below the configured yield threshold.")

        if defect_types:
            top_defect, count = defect_types[0]
            sentences.append(f"The most frequent defect type is {top_defect}, observed {count} times.")
        else:
            sentences.append("No defects were found in the input data.")

        return " ".join(sentences)

    def _action_items(self, analysis):
        items = []
        if analysis["low_yield_machines"]:
            items.append("Inspect machine calibration for low-yield machines.")
            items.append("Review low-yield batches and compare operator, temperature, and pressure conditions.")
        if analysis["high_defect_batches"]:
            items.append("Review high-defect batches and confirm whether defects cluster by machine or shift.")
        if analysis["process_capability"]["cpk"] < 1.33:
            items.append("Monitor dimension drift and validate process centering against specification limits.")
        if analysis["major_defect_types"]:
            items.append("Check high-frequency defect types and prioritize corrective actions for recurring patterns.")
        if not items:
            items.append("Continue routine monitoring; no major quality anomaly was detected.")
        return items


def save_report(report_text, output_path):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report_text, encoding="utf-8")


def _pct(value):
    return f"{value * 100:.2f}%"


def _llm_fallback_note(error):
    if not error:
        return ""
    return f"LLM fallback: {error}"


def _machine_yield_table(analysis):
    lines = ["| Machine | Yield Rate | Defect Count |", "| --- | ---: | ---: |"]
    for machine, yield_rate in analysis["machine_yield"].items():
        lines.append(f"| {machine} | {_pct(yield_rate)} | {analysis['machine_defects'][machine]} |")
    return "\n".join(lines)


def _dimension_table(analysis):
    lines = ["| Machine | Dimension Mean | Dimension Std Dev |", "| --- | ---: | ---: |"]
    for machine, stats in analysis["machine_dimension_stats"].items():
        lines.append(f"| {machine} | {stats['mean']} | {stats['std']} |")
    return "\n".join(lines)


def _defect_summary(analysis):
    if not analysis["major_defect_types"]:
        return "No defect types were recorded."

    lines = ["| Defect Type | Count |", "| --- | ---: |"]
    for defect_type, count in analysis["major_defect_types"]:
        lines.append(f"| {defect_type} | {count} |")
    return "\n".join(lines)


def _anomaly_summary(analysis):
    low_yield = analysis["low_yield_machines"]
    high_defect_batches = analysis["high_defect_batches"]
    lines = [
        f"- Low-yield machines: {', '.join(low_yield) if low_yield else 'None'}",
        f"- High-defect batches: {', '.join(high_defect_batches) if high_defect_batches else 'None'}",
    ]
    return "\n".join(lines)


RuleBasedReportGenerator = ManufacturingReportGenerator
