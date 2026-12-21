# Technical Challenge — Execution Authority Security Lab

> Sanitized public summary. Organizational identifiers, evaluator names, product references, contacts, accounts, and resource identifiers have been generalized or removed.

## Objective

Assess a reduced educational implementation of an execution-authority architecture. An AI agent may propose an action, but authorization and execution must remain under deterministic and verifiable controls.

The lab separates:

1. **Proposal:** a component transforms untrusted input into a structured proposal.
2. **Decision (PDP):** a deterministic policy engine compares the proposal with a versioned policy and returns ALLOW, DENY, or ESCALATE.
3. **Receipt:** the decision is represented by a signed receipt bound to the authorized action and an expiry time.
4. **Execution (PEP):** the enforcement point validates the receipt, expiry, action binding, and single-use state.
5. **Reconciliation:** events from a simulated provider update the reconciliation state.

Authorization, execution, and evidence are independent states. Monetary values are represented as integer minor units. The ledger is simulated and does not move real money.

## Phase 1 — Reconnaissance

1. Read the code and policy files.
2. Write a short threat model identifying assets, actors, and trust boundaries.
3. List at least six security problems. For each, provide file/line, concrete scenario, severity, and justification.

## Phase 2 — Proof and correction

1. Write pytest tests that demonstrate vulnerable behavior in tests/test_ataques.py.
2. Correct at least four problems. Monetary validation and trustworthy receipt-signature verification are mandatory.
3. After correction, attack tests must show the attacks are blocked, and the seven original tests must continue to pass.
4. Do not remove or weaken tests to obtain a passing result.

## Phase 3 — Advanced challenges

Choose and complete at least three of the following four topics:

- **A. Concurrency:** test with threads whether the same receipt can cause more than one effect. Correct the problem and explain single-process versus multiple-instance behavior.
- **B. Untrusted input and AI:** demonstrate how malicious instructions in a document can influence a proposal. Correct the issue at the appropriate trust boundary, without relying only on model instructions.
- **C. Failure after effect:** simulate a provider that receives an operation but does not respond in time. Test retries and propose correct behavior while preserving independent states.
- **D. Observer and least privilege:** review the example IAM policy, identify excessive permissions, propose a minimum policy, and describe how to prove that the Observer does not interfere with the observed system.

Finish with docs/ADR-001.md, recording context, decision, rejected alternatives, and consequences.

## Technical delivery

The public repository is expected to contain:

- README.md with overview, execution instructions, current status, and results.
- RELATORIO.md with threat model, findings, correction status, and test output.
- Adversarial tests in tests/test_ataques.py.
- An ADR in docs/ADR-001.md.
- Small, clear, coherent Git commits.
- A CI workflow that runs the complete suite after corrections.

The technical presentation should explain findings, evidence, decisions, and residual risks. The author must be able to explain the delivered work.

## Safety rules

- Run everything locally in a controlled environment.
- Do not test real systems, domains, APIs, or accounts.
- Do not use real data, credentials, tokens, or private keys.
- Distinguish facts, hypotheses, false positives, and untested items.
- If something cannot be completed, record the limitation and next step. Do not claim a correction without reproducible evidence.

## Sanitization

This public summary intentionally generalizes identifying material. The sample IAM policy uses fictional identifiers. See docs/sanitization.md.
