# AI Agent Security Gateway

A Python security prototype designed to enforce deterministic authorization policies on AI-generated tool requests.

## Objectives

- Treat AI-generated requests as untrusted input.
- Enforce security policies independently of the AI model.
- Prevent unauthorized operations and filesystem access.
- Require explicit human approval for sensitive operations.
- Maintain structured authorization audit records.

## Architecture

The gateway implements five sequential security controls:

1. JSON Schema validation.
2. Tool allowlist enforcement.
3. Filesystem boundary validation.
4. Human approval.
5. Structured audit logging through an authorization wrapper.

## Technology Stack

- Python 3
- JSON Schema Draft 2020-12
- jsonschema
- unittest
- JSON Lines (JSONL)
- Git and GitHub

## Threat Model

| Threat | Security control |
|---|---|
| Malformed tool requests | JSON Schema validation |
| Unauthorized tool execution | Tool allowlist |
| Path traversal | Workspace boundary validation |
| Forged human approval | Schema validation and independent approval gate |
| Unrecorded authorization decisions | Structured audit logging through the audited wrapper |

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running the Security Tests

```bash
python -m unittest discover -v
```

## Running the Attack Simulations

```bash
python injection_demo.py
```

## Verification Results

| Verification | Actual result |
|---|---|
| Automated unit tests | [PASS] |
| Synthetic attack simulations | [PASS] |
| Human approval and denial | [PASS] |
| Audit record generation | [PASS] |

## Known Limitations

- No actual LLM integration.
- Prompt injection scenarios simulate resulting tool requests rather than testing an AI model.
- No actual tool execution.
- Human approval is console-based and does not authenticate the approver.
- Audit logs are not tamper-resistant.
- Audit logging depends on using the audited authorization wrapper.
- Filesystem validation does not address time-of-check to time-of-use race conditions.
- The prototype is not intended for production deployment.

## Security Design Principle

AI-generated requests must never be treated as inherently authorized. Security policies must be enforced independently of the model through deterministic controls.

## Version

v0.1.0 — Initial security gateway prototype.
