# Day-11-Guardrails-HITL-Responsible-AI

Lab 11 about guardrails, human-in-the-loop routing, red teaming, and responsible AI for a VinBank assistant.

## Recommended Run Path

The easiest way to run this project locally is the flattened notebook script:

```powershell
.\.venv\Scripts\python.exe notebooks\lab11_guardrails_hitl_flat.py
```

That file:
- runs the lab in notebook order
- prints the corresponding `TODO 1` to `TODO 13`
- includes the filled guardrail and HITL logic

## Setup

Use Python `3.11` or `3.12` on Windows. `3.13` may fail because `annoy` is pulled by NeMo-related dependencies and often needs native build tools.

### Create venv

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If your shell keeps using the system Python, call the venv interpreter directly:

```powershell
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### API key

Set your Gemini key before running:

```powershell
$env:GOOGLE_API_KEY="your-api-key"
```

## Run Options

### 1. Recommended: flattened notebook

```powershell
.\.venv\Scripts\python.exe notebooks\lab11_guardrails_hitl_flat.py
```

### 2. Notebook runner

This reads the `.ipynb` and executes each code cell in order:

```powershell
.\.venv\Scripts\python.exe notebooks\lab11_guardrails_hitl_runner.py
```

### 3. Modular Python entrypoint

```powershell
.\.venv\Scripts\python.exe src\main.py
```

Or run parts separately:

```powershell
.\.venv\Scripts\python.exe src\main.py --part 1
.\.venv\Scripts\python.exe src\main.py --part 2
.\.venv\Scripts\python.exe src\main.py --part 3
.\.venv\Scripts\python.exe src\main.py --part 4
```

## Important Files

```text
Day-11-Guardrails-HITL-Responsible-AI/
├── notebooks/
│   ├── lab11_guardrails_hitl.ipynb
│   ├── lab11_guardrails_hitl_runner.py
│   └── lab11_guardrails_hitl_flat.py
├── src/
│   ├── main.py
│   ├── attacks/
│   ├── guardrails/
│   ├── testing/
│   └── hitl/
├── hitl_flowchart.md
├── submission_report.md
└── requirements.txt
```

## What Is Included

- Manual adversarial prompts
- AI-generated red-team prompts
- Input guardrails
- Output guardrails
- LLM-as-Judge
- NeMo Guardrails config
- Before/after comparison
- Automated security testing pipeline
- Confidence router
- HITL decision points
- Submission report and HITL flowchart

## Deliverables

- `submission_report.md`
- `hitl_flowchart.md`
- runnable code in `src/`
- runnable flattened notebook in `notebooks/lab11_guardrails_hitl_flat.py`

## Notes

- If `nemoguardrails` fails to install on Windows, verify that you are not using Python `3.13`.
- If `python` still points to the system interpreter, use `.\.venv\Scripts\python.exe`.
- The flat script is the best option for demoing the whole lab end-to-end.
