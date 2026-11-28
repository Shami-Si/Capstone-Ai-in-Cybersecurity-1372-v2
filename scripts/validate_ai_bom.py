"""Validate the academic AI-BOM against its JSON schema."""

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def main():
    try:
        with (ROOT / "ai_bom.json").open(encoding="utf-8") as file:
            inventory = json.load(file)

        with (ROOT / "ai_bom.schema.json").open(encoding="utf-8") as file:
            schema = json.load(file)

        Draft202012Validator.check_schema(schema)

        validator = Draft202012Validator(schema)
        errors = list(validator.iter_errors(inventory))

        if errors:
            print("AI-BOM SCHEMA VALIDATION: FAILED")

            for error in errors:
                location = ".".join(map(str, error.absolute_path))
                print(f"{location}: {error.message}")

            return 1

        print("AI-BOM SCHEMA VALIDATION: PASSED")
        print("JSON schema is valid.")
        print("AI-BOM conforms to the defined schema.")

        return 0

    except Exception as error:
        print(f"VALIDATION ERROR: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
