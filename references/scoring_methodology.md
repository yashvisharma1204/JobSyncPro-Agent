# Scoring and Assessment Methodology

## No hidden score

JobSyncPro-Agent uses requirement-level evidence mapping and qualitative
judgment. It does not calculate a universal percentage, weighted score, rank,
or probability of being hired. The labels in the output are descriptive
summaries, not calibrated predictions.

## Assessment sequence

1. Read the complete job description and resume.
2. Convert the job description into distinct criteria. Preserve alternatives
   (for example, "Python or Java") and distinguish required, preferred, and
   contextual criteria.
3. Identify resume evidence for each criterion. Keep direct examples separate
   from skill-list mentions.
4. Assign one evidence status per criterion using the rubric.
5. Assess each evaluation dimension with a short rationale.
6. Choose an overall qualitative label based on criterion priority and evidence
   quality, then explain the reasoning.
7. Produce actionable, truthful resume improvements and any necessary
   clarification questions.
8. Validate the final JSON against `output_schema.json`.

## Consistency rules

- A criterion marked `not_found` must have an empty `evidence` array.
- Positive evidence should include an exact short excerpt or a precise section
  reference, plus an explanation of relevance.
- Do not treat a missing detail as proof that the candidate lacks a skill.
- Do not infer experience from a title alone or practical proficiency from a
  keyword alone.
- Do not double-count repeated mentions as separate evidence.
- Do not make up metrics, dates, tools, responsibilities, or credentials.
- If the resume or job description is incomplete, state the limitation and
  consider `insufficient_information` where appropriate.

## Optional numeric scoring

If a user requests a numeric score, first ask whether they have an approved,
role-specific scoring rubric. Without one, explain that a number would be an
unvalidated, configurable heuristic. Do not present it as objective,
scientifically validated, or predictive of hiring outcomes.
