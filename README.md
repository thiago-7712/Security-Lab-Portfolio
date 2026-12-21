# Execution Authority Security Lab

An educational cybersecurity portfolio project focused on secure software engineering, Python, adversarial testing, and execution authority.

## Project overview

The lab studies a simple but important security boundary: an AI component may propose an action, but it must not authorize or execute that action by itself. A deterministic policy decision, an authenticated receipt, and a final enforcement point are used to separate proposal, authorization, execution, and evidence.

This is a local educational simulation. The ledger does not move real money, and the project does not connect to payment providers, production systems, cloud accounts, or third-party infrastructure.

## Current progress

**Estimated progress: 70%** — an internal progress estimate, not a grade, approval, or completion claim.

The local project snapshot dated 20 December 2026 recorded 25 passing tests in Kali/WSL (Python 3.14.10 / pytest 9.1.1). The public snapshot adds two static tests for the proposed Observer policy. An independent run of the resulting 27-test suite passed in Python 3.13.5 / pytest 9.0.2.

| Area | Current status | Important limitation |
|---|---|---|
| SEC-001 — receipt signing trust | Fixed and tested locally | Signing key is generated in memory; no production key lifecycle or rotation. |
| SEC-002 — action integrity | Fixed and tested locally | Test covers isolated change of the synthetic destination key. |
| H-003/H-004 — monetary validation | Fixed and tested for documented cases | Not proof of every possible input or monetary rule. |
| H-005 — fail-closed policy loading | Fixed and tested for documented cases | Policy structure and loader behavior are covered only by local tests. |
| H-006 — webhook token check | Fixed and tested for documented cases | Does not prove signed-body validation, replay protection, or full event-schema validation. |
| H-007 — thread concurrency | Mitigation tested for threads sharing one PEP instance | Does not coordinate multiple processes or independent instances. |
| H-008 — cross-instance replay | Pending | Consumed receipt state remains in memory. |
| H-009 — timeout after effect | Local mitigation tested | At-most-once in memory; not durable idempotency or exactly-once processing. |
| H-010 — currency mismatch | Fixed and tested for documented cases | No currency conversion or comprehensive ISO currency validation. |
| OBS-001 — Observer IAM | Static analysis and policy allowlist tests added | No AWS account, IAM simulator, or effective-permission validation was performed. |

The advanced-work section is partial. Concurrency and timeout behavior have local mitigations; cross-process replay and effective Observer/IAM validation remain open. ADR-001 is a provisional record of the local design decision, not a production architecture approval.

## Architecture

~~~mermaid
flowchart TD
  A["Untrusted input"] --> B["Proposer"]
  B --> C["PDP + policy.json"]
  C --> D["Signed receipt"]
  D --> E["PEP"]
  E --> F["Sandbox ledger"]
  F --> G["Webhook / reconciliation"]
  H["Observer"] -.-> I["Events and evidence"]
~~~

Authorization, execution, and evidence are independent states. A timeout after an external effect does not prove that the effect failed. See the architecture, threat model, and findings documents.

## Run locally

Requirements: Python 3.12 or newer.

Linux / Kali / WSL:

~~~bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest -v
~~~

Windows PowerShell:

~~~powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -v
~~~

## Repository structure

- `minirex/` — educational implementation.
- `tests/` — original flow tests, adversarial tests, and static Observer-policy tests.
- `policy.json` — synthetic authorization policy.
- `infra/` — broad sample IAM policy for review and a placeholder-based least-privilege proposal.
- `docs/` — architecture, threat model, findings, ADR, scope, status, sanitization, and CI evidence.
- `DESAFIO.md` — sanitized summary of the technical requirements.
- `RELATORIO.md` — evidence, correction status, test results, and residual risks.

## Continuous integration

The first expanded CI run passed on Python 3.12, 3.13, and 3.14. Ruff, coverage, dependency audit, CodeQL, and Gitleaks also completed successfully. The 27-test suite passed in all three CI runtimes.

- [Python CI](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120082)
- [Code Quality — Ruff and 91% statement coverage](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120087)
- [Dependency Audit — no known vulnerabilities found](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120119)
- [CodeQL analysis](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120031)
- [Gitleaks — 13 commits scanned, zero findings](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120024)

See [the CI evidence report](docs/ci-report.md). These checks are useful evidence, not certification or proof of production security. CodeQL results should be reviewed in the repository Security tab.

## Security and privacy boundaries

- Use only synthetic data and local execution.
- Do not test real systems, APIs, cloud accounts, or third-party infrastructure.
- Do not add credentials, tokens, private keys, personal data, or real resource identifiers.
- The broad IAM policy is an analysis artifact, not a recommended configuration.
- The proposed IAM policy uses placeholders and is not deployable as-is.
- A passing local test proves only the scenario exercised in the test environment.
- This repository is an educational project, not an audit, certification, payment system, or production-ready authorization service.

See SECURITY.md, NOTICE.md, LICENSE, and docs/sanitization.md.

**Maintainer:** Thiago  
**Status:** Educational security lab — work in progress.
