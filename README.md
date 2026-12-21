# Security Lab Portfolio

Educational cybersecurity and secure software engineering portfolio built with Python.

## Overview

This repository contains small, self-contained exercises that demonstrate practical secure engineering habits: strict input validation, deterministic policy evaluation, automated testing, and continuous integration.

## Learning objectives

- Convert decimal values safely without binary floating-point ambiguity.
- Validate structured input and reject malformed or unexpected data.
- Apply explicit, deterministic rules to synthetic records.
- Verify behavior with focused automated tests.
- Use GitHub Actions to test multiple Python versions.

## Repository structure

```text
secure_examples/     Reusable educational examples
tests/               Automated tests
docs/                Scope and project notes
policy.json           Synthetic policy data
.github/workflows/    Continuous integration
```

## Requirements

- Python 3.12 or newer
- pip

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
```

## Security boundaries

All records and policy values are synthetic. The examples run locally and do not connect to payment providers, production systems, cloud accounts, or third-party infrastructure. They are educational demonstrations, not a security product, audit, or production-ready authorization system.

Only test systems you own or have explicit permission to assess. Review code and threat models before adapting any example to a real environment.

## Continuous integration

GitHub Actions runs the test suite on Python 3.12, 3.13, and 3.14 for pushes to `main` and pull requests.

## Status

Learning portfolio under active development.