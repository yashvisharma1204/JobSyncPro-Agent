# JobSyncPro-Agent

\<p align="center">
&#x20; \<img src="[https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExb2phaXk3cnZtaXhqeGpsamZrMHgwdmVkaDF2NG5jcnUwMDl3NnJkayZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/m25IBu3naOxZJWTP4a/giphy.gif](https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExb2phaXk3cnZtaXhqeGpsamZrMHgwdmVkaDF2NG5jcnUwMDl3NnJkayZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/m25IBu3naOxZJWTP4a/giphy.gif)" width="360" alt="Giving AI agents power"/>
\</p>

\<p align="center">   \<strong>Give an agent a skill. Give it a resume. Let it reason.\</strong> \</p>

\<p align="center">   Evidence-driven resume evaluation, powered by reusable agent skills. \</p>

---

## What is this?

JobSyncPro-Agent is a reusable AI agent skill that evaluates a candidate's resume against a target job description.

Instead of relying on keyword matching or producing arbitrary compatibility scores, it guides an AI agent through a structured evaluation process:

- Extract relevant information from resumes.
- Break job descriptions into individual requirements.
- Map resume evidence against each requirement.
- Distinguish demonstrated experience from keyword-only mentions.
- Identify strengths, gaps, and ambiguities.
- Generate actionable, evidence-backed resume feedback.

The goal is simple: **make resume evaluation transparent, structured, and explainable.**

## How it works

```text
       Resume + Job Description
                 |
                 v
        Resume Text Extraction
                 |
                 v
       Requirement Identification
                 |
                 v
        Evidence Mapping
                 |
                 v
       Qualitative Evaluation
                 |
                 v
       Structured JSON Report
                 |
                 v
          Schema Validation
```

The skill provides the instructions and evaluation framework. The AI agent performs the contextual reasoning, while Python utilities handle reusable processing and output validation.

## Key features

| Feature                    | Description                                                                       |
| -------------------------- | --------------------------------------------------------------------------------- |
| Requirement-level analysis | Evaluates individual job requirements instead of relying on broad keyword overlap |
| Evidence mapping           | Connects resume excerpts to specific requirements                                 |
| Evidence classification    | Identifies strong, partial, keyword-only, missing, or unclear evidence            |
| Transparent assessment     | Produces qualitative alignment labels with supporting rationale                   |
| Resume feedback            | Suggests truthful, evidence-based improvements                                    |
| Structured output          | Generates JSON conforming to a defined schema                                     |
| Validation                 | Checks generated reports against the output schema                                |

## Evidence classification

Every criterion receives one of five evidence statuses:

- `strong` — Clear evidence of relevant experience or capability.
- `partial` — Some relevant evidence, but incomplete demonstration.
- `keyword_only` — A skill or term is mentioned without meaningful supporting context.
- `not_found` — No supporting evidence appears in the supplied resume.
- `unclear` — Available information is ambiguous.

An absence of evidence is not treated as proof of an absence of ability.

## Project structure

```text
JobSyncPro-Agent/
│
├── SKILL.md
│
├── references/
│   ├── evaluation_rubric.md
│   ├── scoring_methodology.md
│   └── output_schema.json
│
├── scripts/
│   ├── extract_resume.py
│   └── validate_output.py
│
├── examples/
│   └── sample_evaluation.json
│
├── tests/
│   ├── fixtures/
│   ├── test_extract_resume.py
│   └── test_validate_output.py
│
├── requirements.txt
└── README.md
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/yashvisharma1204/JobSyncPro-Agent.git
cd JobSyncPro-Agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows (Git Bash)**

```bash
source .venv/Scripts/activate
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Use the skill

Provide the agent with:

1. The instructions in `SKILL.md`.
2. The evaluation rubric and scoring methodology.
3. A candidate's resume.
4. The target job description.

The agent uses these resources to produce a structured evaluation report.

### 5. Validate the output

Save the generated JSON report and run:

```bash
python scripts/validate_output.py path/to/output.json
```

## Running tests

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

The tests cover resume text extraction and JSON schema validation.

## Design principles

- **Evidence over keywords:** A mention is not the same as demonstrated experience.
- **Transparency over arbitrary scores:** Assessments should explain their reasoning.
- **No fabricated qualifications:** Recommendations must remain grounded in the supplied resume.
- **Privacy-conscious evaluation:** Work only with information supplied for the task.
- **Separation of concerns:** Let the agent reason and let deterministic utilities handle repeatable processing.

## Limitations

- Resume extraction supports the formats implemented by the extraction utility; OCR for scanned documents is not included.
- Evaluation quality depends on the information provided by the user and the reasoning capabilities of the agent.
- The tool provides decision support, not automated hiring decisions.
- It does not establish a candidate's actual ability solely from their resume.

## Roadmap

- [ ] Expand adversarial and edge-case evaluation fixtures.
- [ ] Test prompt-injection resistance in resume and job-description inputs.
- [ ] Improve extraction quality across resume formats.
- [ ] Add more comprehensive evaluation tests.
- [ ] Explore agent-independent evaluation and benchmarking.

## Built with

Python · JSON Schema · AI Agent Skills

---

\<p align="center">   \<strong>Less keyword matching. More evidence. Better reasoning.\</strong> \</p>

\<p align="center">   Made with curiosity and a little agent-powered chaos. \</p>
