# LLM Agent for Manufacturing Report Automation

Lightweight command-line MVP for manufacturing quality daily report automation.

The workflow is intentionally simple:

```text
CSV input -> data analysis -> anomaly summary -> English daily report -> action items
```

No RAG, MCP, multi-agent orchestration, database, or frontend is included in this version.

## Features

- Reads manufacturing quality CSV data.
- Calculates total records, average yield, machine-level yield, machine defects, dimension mean/std, Cp, and Cpk.
- Identifies low-yield machines, high-defect batches, and major defect types.
- Generates an English Markdown daily report.
- Produces rule-based action items.
- Keeps a small interface placeholder for future OpenAI or DeepSeek integration.

## Project Structure

```text
.
├── app.py
├── sample_data/
│   └── manufacturing_quality_sample.csv
├── src/
│   ├── data_loader.py
│   ├── quality_analyzer.py
│   └── report_generator.py
└── reports/
```

## Usage

```bash
python app.py --input sample_data/manufacturing_quality_sample.csv
```

Output:

```text
reports/manufacturing_quality_report.md
```

Optional process settings:

```bash
python app.py --input sample_data/manufacturing_quality_sample.csv --dimension-lsl 49.5 --dimension-usl 50.5 --low-yield-threshold 0.97
```

## Data Source

This project uses the simulated manufacturing quality dataset generated from my SPC-based Process Capability Analysis project as a sample input.

The goal of this project is not to rebuild the SPC pipeline, but to automate the interpretation and reporting workflow for manufacturing quality data.

## Future API Integration

`src/report_generator.py` includes a `ReportLLMClient` placeholder. Later, it can be implemented with OpenAI, DeepSeek, or another LLM provider while keeping the analysis pipeline unchanged.
