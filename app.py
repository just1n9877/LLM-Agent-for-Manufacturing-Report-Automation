import argparse
from pathlib import Path

from src.data_loader import load_quality_data
from src.quality_analyzer import analyze_quality
from src.report_generator import RuleBasedReportGenerator, save_report


def parse_args():
    parser = argparse.ArgumentParser(description="Generate a manufacturing quality daily report.")
    parser.add_argument("--input", required=True, help="Path to the manufacturing quality CSV file.")
    parser.add_argument(
        "--output",
        default="reports/manufacturing_quality_report.md",
        help="Path for the generated Markdown report.",
    )
    parser.add_argument("--dimension-lsl", type=float, default=49.5, help="Lower specification limit.")
    parser.add_argument("--dimension-usl", type=float, default=50.5, help="Upper specification limit.")
    parser.add_argument("--low-yield-threshold", type=float, default=0.97, help="Low yield threshold.")
    return parser.parse_args()


def main():
    args = parse_args()
    records = load_quality_data(args.input)
    analysis = analyze_quality(
        records,
        spec_limits={
            "dimension_lsl": args.dimension_lsl,
            "dimension_usl": args.dimension_usl,
        },
        low_yield_threshold=args.low_yield_threshold,
    )
    report = RuleBasedReportGenerator().generate_report(analysis)
    output_path = Path(args.output)
    save_report(report, output_path)
    print(f"Report generated: {output_path}")


if __name__ == "__main__":
    main()
