
# Scoring Methodology

## Why there is no default percentage

The original JobSyncPro README described a 70% Gemini / 30% TF-IDF blend, while the inspected application implementation used 85% / 15%.

The prompt also contained internal category weights.

These are different scoring layers, and no documented calibration study was found.

JobSyncPro-Agent therefore avoids copying a precise-looking but inconsistent formula.

## Recommended process

1. Identify distinct JD criteria and their priority.
2. Map each criterion to resume evidence.
3. Assess evidence strength using the rubric.
4. Summarize evaluation dimensions with rationale.
5. Form a qualitative label based on the evidence pattern.
6. Explain uncertainty and distinguish absent evidence from lack of capability.

## Qualitative labels

- strong_alignment: Most important required criteria have direct relevant evidence.
- moderate_alignment: Meaningful evidence exists, but important criteria are partially supported or unclear.
- limited_alignment: Several important required criteria lack relevant evidence.
- insufficient_information: Inputs are incomplete, unreadable, or too ambiguous.

These labels are explanatory summaries, not hiring recommendations.

## If a numeric score is requested

Use an approved user-provided rubric where possible.

Otherwise disclose:

- Dimensions
- Weights
- Rationale
- Handling of required and preferred criteria
- Uncertainty

Call it a heuristic, not accuracy, hiring probability, or a validated ATS score.

## Validation before performance claims

Build a representative, consented test set across roles, seniority levels, resume formats, and career paths.

Have qualified reviewers independently label evidence, measure agreement, inspect errors, test malformed files and prompt injection, and revise the rubric before making performance claims.
