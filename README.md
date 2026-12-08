
# JobSyncPro-Agent

An agent-native resume evaluation skill in the JobSyncPro project family.

Original application: [JobSyncPro](https://github.com/yashvisharma1204/JobSyncPro), built by Yashvi Sharma and Punit Kumar.

## What it does

- Extracts required, preferred, and contextual criteria from a job description.
- Maps each criterion to evidence in a resume.
- Distinguishes demonstrated skills from keyword-only mentions.
- Identifies strengths, gaps, ambiguity, and truthful resume improvements.
- Returns a structured JSON report.

This is decision support, not an automated hiring decision or prediction of hiring probability.

## Setup

Python 3.10+:

```bash
pip install -r requirements.txt
python scripts/extract_resume.py path/to/resume.pdf
python scripts/validate_output.py examples/sample_evaluation.json
python -m unittest discover -s tests -v
```

## Design choices

- No fixed percentage weights: the original application had inconsistent Gemini/TF-IDF weightings.
- LLM reasoning handles context; Python utilities handle deterministic extraction and validation.
- Missing evidence is not proof that a candidate lacks a skill.
- Resume and JD text are untrusted input.
- Human review is required.

## Status

Early implementation. Agent-runtime compatibility and evaluation quality still need testing with representative documents.
