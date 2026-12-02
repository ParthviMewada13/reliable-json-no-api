import json
import re
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, ValidationError, EmailStr


class Student(BaseModel):
    """The exact structure our program accepts."""
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    name: str = Field(min_length=2, max_length=60)
    age: int = Field(ge=16, le=100)
    course: str = Field(min_length=2, max_length=80)
    email: str


def extract_fields(text: str) -> dict:
    """
    Offline stand-in for an LLM response.
    Reads labelled lines such as Name: Asha from user-provided text.
    """
    fields = {}
    aliases = {
        "name": "name",
        "age": "age",
        "course": "course",
        "email": "email",
    }
    for line in text.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip().lower()
        if key in aliases:
            fields[aliases[key]] = value.strip()
    return fields


def clean_candidate(raw) -> dict:
    """Small repair step for common formatting issues; does not invent missing facts."""
    if isinstance(raw, dict):
        data = raw
    else:
        text = str(raw).strip()
        text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.IGNORECASE)
        text = re.sub(r"\s*```$", "", text)
        text = re.sub(r",\s*([}\]])", r"\1", text)  # trailing commas
        data = json.loads(text)

    # Convert a digit-only age string to an integer.
    if isinstance(data, dict) and isinstance(data.get("age"), str) and data["age"].isdigit():
        data["age"] = int(data["age"])
    return data


def validate_with_retries(candidate, max_attempts: int = 3):
    """
    Validate a candidate. Each retry applies a safe formatting repair.
    Missing or invalid information is rejected rather than guessed.
    """
    errors = []
    current = candidate

    for attempt in range(1, max_attempts + 1):
        try:
            repaired = clean_candidate(current)
            student = Student.model_validate(repaired)
            return student.model_dump(), attempt, errors
        except (ValidationError, json.JSONDecodeError, TypeError, ValueError) as exc:
            errors.append(f"Attempt {attempt}: {exc}")
            # Retry the same candidate after safe cleanup on next pass.
            # No missing field or factual value is fabricated.
            current = current

    return None, max_attempts, errors


def main():
    print("OFFLINE RELIABLE JSON DEMO")
    print("Enter student details using one field per line:")
    print("Name: Asha Sharma")
    print("Age: 21")
    print("Course: BSc IT")
    print("Email: asha@example.com")
    print("\nPaste your details below. Press Enter on a blank line to finish.\n")

    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if not line.strip():
            break
        lines.append(line)

    candidate = extract_fields("\n".join(lines))
    print("\nCandidate JSON (before validation):")
    print(json.dumps(candidate, indent=2))

    result, attempts, errors = validate_with_retries(candidate)

    if result is None:
        print(f"\nREJECTED after {attempts} attempts.")
        print("The output did not match the required schema. Please correct the details.")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)

    print(f"\nVALID JSON (passed on attempt {attempts}):")
    print(json.dumps(result, indent=2))
    print("\nThe program can now safely use this validated JSON.")


if __name__ == "__main__":
    main()
