
"""Validate the report's required structure using only the standard library."""

import argparse
import json
from pathlib import Path


LABELS = {
    "strong_alignment",
    "moderate_alignment",
    "limited_alignment",
    "insufficient_information"
}

STATUSES = {
    "strong",
    "partial",
    "keyword_only",
    "not_found",
    "unclear"
}

REQUIRED = {
    "role_title",
    "overall_assessment",
    "criteria",
    "dimension_assessments",
    "strengths",
    "gaps",
    "resume_improvements",
    "clarifying_questions",
    "limitations"
}


def validate_report(data):
    errors = []

    if not isinstance(data, dict):
        return ["Report must be a JSON object."]

    for key in sorted(REQUIRED - data.keys()):
        errors.append(f"Missing field: {key}")

    assessment = data.get("overall_assessment")

    if not isinstance(assessment, dict):
        errors.append(
            "overall_assessment must be an object."
        )
    else:
        if assessment.get("label") not in LABELS:
            errors.append(
                "Invalid overall_assessment.label."
            )

        if not isinstance(
            assessment.get("rationale"), str
        ) or not assessment["rationale"].strip():
            errors.append(
                "overall_assessment.rationale must be non-empty."
            )

    criteria = data.get("criteria")

    if not isinstance(criteria, list):
        errors.append("criteria must be an array.")
    else:
        for i, item in enumerate(criteria):

            if not isinstance(item, dict):
                errors.append(
                    f"criteria[{i}] must be an object."
                )
                continue

            for key in (
                "id",
                "criterion",
                "category",
                "priority",
                "evidence_status",
                "evidence",
                "notes"
            ):
                if key not in item:
                    errors.append(
                        f"criteria[{i}] missing {key}."
                    )

            if item.get("priority") not in {
                "required", "preferred", "contextual"
            }:
                errors.append(
                    f"criteria[{i}] has invalid priority."
                )

            if item.get("evidence_status") not in STATUSES:
                errors.append(
                    f"criteria[{i}] has invalid evidence_status."
                )

            if not isinstance(item.get("evidence"), list):
                errors.append(
                    f"criteria[{i}].evidence must be an array."
                )

    for key in (
        "dimension_assessments",
        "strengths",
        "gaps",
        "resume_improvements",
        "clarifying_questions",
        "limitations"
    ):
        if not isinstance(data.get(key), list):
            errors.append(f"{key} must be an array.")

    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")

    args = parser.parse_args()

    try:
        report = json.loads(
            Path(args.file).read_text(encoding="utf-8")
        )
    except (OSError, json.JSONDecodeError) as exc:
        parser.error(str(exc))

    problems = validate_report(report)

    if problems:
        print("\n".join("- " + p for p in problems))
        raise SystemExit(1)

    print("Report structure is valid.")
