"""Validate an evaluation report against the canonical JSON Schema."""

import argparse
import json
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError


DEFAULT_SCHEMA = (
    Path(__file__).resolve().parents[1]
    / "references"
    / "output_schema.json"
)


def validate_report(data, schema_path=DEFAULT_SCHEMA):
    """Return human-readable validation errors; an empty list means valid."""
    schema_path = Path(schema_path)

    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Could not load JSON schema: {exc}"]

    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as exc:
        return [f"The report schema itself is invalid: {exc.message}"]

    validator = Draft202012Validator(schema)
    errors = sorted(
        validator.iter_errors(data),
        key=lambda error: (
            list(map(str, error.absolute_path)),
            error.message,
        ),
    )

    messages = []
    for error in errors:
        location = ".".join(map(str, error.absolute_path)) or "$"
        messages.append(f"{location}: {error.message}")

    return messages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="Path to a JSON evaluation report")
    parser.add_argument(
        "--schema",
        default=str(DEFAULT_SCHEMA),
        help="Path to the JSON Schema (defaults to references/output_schema.json)",
    )
    args = parser.parse_args()

    try:
        report = json.loads(Path(args.file).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        parser.error(str(exc))

    errors = validate_report(report, args.schema)
    if errors:
        print("Report validation failed:")
        print("\n".join(f"- {error}" for error in errors))
        raise SystemExit(1)

    print("Report is valid.")


if __name__ == "__main__":
    main()
