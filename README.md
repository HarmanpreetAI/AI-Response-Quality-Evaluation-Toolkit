# AI Response Quality Evaluation and Automated Data Annotation Toolkit

## Project overview

This toolkit implements a structured process for comparing two candidate answers to the same prompt. Each response is scored against a weighted rubric, and the comparison is recorded with a preferred-answer label, an issue category and an evaluator rationale.

The included dataset contains 18 synthetic cases. Selected general-knowledge examples use India-based context. The responses and annotations are illustrative portfolio data rather than outputs from a deployed AI model or a client dataset.

## Evaluation rubric

| Dimension | Weight |
|---|---:|
| Factual accuracy | 30% |
| Instruction following | 25% |
| Completeness | 20% |
| Clarity and usefulness | 15% |
| Evidence and uncertainty | 10% |

Each dimension is scored from 1 to 5. The weighted total is calculated on a 100-point scale.

## Project files

- `project_report.docx` — methodology, implementation, results, limitations and conclusion.
- `evaluation_dataset.csv` — 18 annotated paired-response cases.
- `evaluation_workbook.xlsx` — evaluation records, scoring rubric and summary dashboard.
- `evaluate_responses.py` — score calculation and dataset consistency checks.
- `validation_output.txt` — output from the completed validation run.

## Execution environment

Python 3.8 or later is sufficient. The evaluation script uses only the Python standard library.

From the project directory, run:

```bash
python evaluate_responses.py
```

A successful run prints the case-level scores, summary statistics and a validation confirmation.

## Scope

The dataset is synthetic and designed to demonstrate the evaluation workflow. Its summary scores describe only the included examples and should not be interpreted as a general assessment of any commercial AI model.
