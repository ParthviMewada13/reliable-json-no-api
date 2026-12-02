# Level 2 — Reliable JSON Output (No Ollama / No API Key)

A small offline Python project showing how to make structured data safer to use: define a schema, validate the output, repair simple formatting mistakes, retry, and reject invalid data.

## Important note about this offline version
This version does **not** call a real language model. Since it must work without Ollama or an API key, it uses a simple labelled-text extractor as an offline stand-in for the model-output step. The schema, validation, safe repair, retry loop, and rejection behaviour are real and testable. If your assignment strictly requires a real LLM, this offline version demonstrates the reliability layer but does not fulfil the model-integration part by itself.

## What it demonstrates
- A fixed Pydantic schema (`name`, `age`, `course`, `email`)
- Strict validation: required fields, field types, age range, and no extra fields
- Safe repair of common formatting issues (for example, age `"21"` to integer `21`)
- Up to three validation attempts
- Rejection of missing or invalid data rather than inventing values
- Automated tests for valid and invalid outputs

## Requirements
- Python 3.10+
- No model download and no API key

## Setup on Windows / VS Code

Open the project folder in VS Code, then open Terminal:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## Run the program

```powershell
py main.py
```

Enter details one per line, for example:

```text
Name: Asha Sharma
Age: 21
Course: BSc IT
Email: asha@example.com
```

Press Enter on a blank line. The program shows the candidate JSON and then the validated JSON.

Try an invalid age such as `Age: 12`, or leave out the email field. The program should reject the output.

## Run the tests

```powershell
py -m unittest -v
```

## How the reliability flow works

1. **Candidate generation:** the offline extractor reads labelled input fields.
2. **Schema:** Pydantic defines the exact JSON structure.
3. **Validation:** Pydantic checks types, required fields, allowed age range, and extra keys.
4. **Repair:** safe cleanup handles a digit-only age string and common JSON formatting issues.
5. **Retry / rejection:** validation is attempted up to three times. If the data remains invalid, the program rejects it and displays errors. It never makes up missing facts.

## Project files

```text
reliable-json-no-api/
├── main.py
├── test_validation.py
├── requirements.txt
├── README.md
└── .gitignore
```

## GitHub submission
Create a public repository such as `reliable-json-no-api`, upload the project files, and include this README. Do not upload `.venv/` or `__pycache__/`.
