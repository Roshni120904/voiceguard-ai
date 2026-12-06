# VoiceGuard AI

A deterministic prototype for auditing AI voice-agent conversation transcripts against safety policies. This project implements Problem 4: AI Voice Agent Safety & Invariant Verification.

## Features
- Audits agent/assistant/bot turns while excluding customer turns.
- Detects requests for passwords, PINs or OTPs; misleading financial guarantees; and threatening language.
- Assigns severity-weighted risk scores (0–100).
- Exposes a FastAPI endpoint and a command-line batch auditor.
- Includes automated tests for safety invariants and malformed input.

## Architecture
`JSON/HTTP input -> schema validation -> policy engine -> findings + risk score -> JSON report`

The initial policy engine is deterministic and explainable. It is a prototype, not a certified compliance system and not a substitute for human review. It audits text transcripts; speech-to-text ingestion and production-scale streaming are future extensions.

## Setup (Python 3.10–3.12)
```bash
python -m venv .venv
```
Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```
Windows CMD:
```cmd
.venv\Scripts\activate.bat
```
macOS/Linux:
```bash
source .venv/bin/activate
```
Install pinned dependencies:
```bash
python -m pip install -e ".[test]"
```

## One-command execution
After installation, run:
```bash
voiceguard
```
This reads `data/sample_conversations.json` and writes `audit_report.json`.

## Run API
```bash
uvicorn voiceguard.api:app --reload
```
Open `http://127.0.0.1:8000/docs` to test the API. Health check: `GET /health`; audit: `POST /audit`.

## Run tests
```bash
pytest -q
```

## Docker
```bash
docker build -t voiceguard-ai .
docker run --rm -p 8000:8000 voiceguard-ai
```

## Repository structure
```text
voiceguard-ai/
├── README.md
├── SUBMISSION.md
├── Dockerfile
├── pyproject.toml
├── data/sample_conversations.json
├── src/voiceguard/{__init__.py,engine.py,api.py,cli.py}
└── tests/test_engine.py
```
