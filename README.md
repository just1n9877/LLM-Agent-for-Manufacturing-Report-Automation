# LLM Agent for Manufacturing Report Automation

Lightweight command-line MVP for manufacturing quality daily report automation.

## Apple MDE Relevance

Apple MDE work depends on fast, practical interpretation of yield, defect, and process capability data during line bring-up and sustaining manufacturing. This project turns manufacturing quality CSV data into a concise engineering report that highlights low-yield machines, defect drivers, Cp/Cpk risk, and action items.

## Workflow Preview

The workflow is intentionally simple:

```text
CSV input -> data analysis -> anomaly summary -> English daily report -> action items
```

No RAG, MCP, multi-agent orchestration, database, or frontend is included in this version.

## Report Preview

The generated report summarizes 5,000 production records with 96.91% average yield, Cp 1.116, Cpk 1.044, low-yield machines M2/M3/M4, and Scratch as the top defect type. The full output is committed at `reports/manufacturing_quality_report.md`.

## Features

- Reads manufacturing quality CSV data.
- Calculates total records, average yield, machine-level yield, machine defects, dimension mean/std, Cp, and Cpk.
- Identifies low-yield machines, high-defect batches, and major defect types.
- Generates an English Markdown daily report.
- Produces practical manufacturing action items.
- Supports optional LLM report generation with OpenAI-compatible clients.
- Falls back to deterministic rule-based reporting if no API key is available.

## Project Structure

```text
.
|-- app.py
|-- requirements.txt
|-- sample_data/
|   `-- manufacturing_quality_sample.csv
|-- src/
|   |-- data_loader.py
|   |-- llm_client.py
|   |-- prompts.py
|   |-- quality_analyzer.py
|   `-- report_generator.py
|-- tests/
|   |-- test_data_loader.py
|   |-- test_quality_analyzer.py
|   `-- test_report_generator.py
`-- reports/
    `-- manufacturing_quality_report.md
```

## Requirements

Python 3.10+

The default rule-based mode uses only the Python standard library.

Optional LLM mode uses:

```bash
pip install -r requirements.txt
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

## LLM Mode

By default, this project uses a deterministic rule-based report generator.

If an API key is provided, the same analysis result can be passed to an LLM client to generate a more natural English manufacturing report.

```bash
python app.py --input sample_data/manufacturing_quality_sample.csv --use-llm
```

Create a `.env` file for OpenAI:

```text
LLM_PROVIDER=openai
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o-mini
```

Or for DeepSeek:

```text
LLM_PROVIDER=deepseek
DEEPSEEK_API_KEY=your_deepseek_api_key
DEEPSEEK_MODEL=deepseek-chat
DEEPSEEK_BASE_URL=https://api.deepseek.com
```

If `--use-llm` is passed but no API key is available, the app automatically falls back to the rule-based report.

## Prompt Template

The manufacturing report prompt is defined in `src/prompts.py`.

This keeps prompt engineering separate from report rendering and makes the project easier to extend later.

## Relationship with My Manufacturing Portfolio

This project is the reporting automation layer of my manufacturing analytics portfolio.

- SPC Project: generates and analyzes manufacturing process data.
- Defect Detection Project: classifies industrial surface defects using computer vision.
- LLM Report Agent: summarizes manufacturing quality metrics and generates English reports/action items.

Together, these projects demonstrate a workflow from quality data analysis to automated engineering reporting.

## Data Source

This project uses the simulated manufacturing quality dataset generated from my SPC-based Process Capability Analysis project as a sample input.

The goal of this project is not to rebuild the SPC pipeline, but to automate the interpretation and reporting workflow for manufacturing quality data.

## Tests

```bash
python -m unittest discover -s tests
```
