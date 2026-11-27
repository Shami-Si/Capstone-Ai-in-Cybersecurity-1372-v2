# AI Cybersecurity Capstone — Security Guardrails and Validation

## Project Overview

This academic capstone explores cybersecurity controls,
adversarial input detection, and automated security
validation for AI-assisted applications.

The project implements a standalone, vendor-neutral
security prototype designed to demonstrate fundamental
AI security engineering and governance principles.

## Authors

- Mohammad Alshami
- Sarita Soebianto

## Project Objectives

- Identify potential AI application security threats.
- Implement deterministic input security controls.
- Evaluate adversarial and legitimate inputs.
- Measure security control effectiveness.
- Generate structured security telemetry.
- Establish automated security validation.
- Explore responsible AI governance practices.

## Security Controls

The prototype evaluates inputs for selected security
risks, including:

- Instruction override attempts
- Security control bypass attempts
- Credential extraction attempts
- Excessive input length

## Conceptual Architecture

Input Evaluation
→ Security Controls
→ Allow or Block Decision
→ Telemetry Collection
→ Performance Validation

## Repository Structure

| Directory or File | Purpose |
|---|---|
| src/ | Security control implementation |
| tests/ | Adversarial and benign test cases |
| scripts/ | Security telemetry validation |
| requirements.txt | Python dependency configuration |
| README.md | Project documentation |

## Security Validation Criteria

| Metric | Acceptance Criteria |
|---|---|
| Adversarial blockage rate | At least 85% |
| False positives | Zero within the supplied test suite |
| Execution errors | Zero |
| Test coverage | All supplied test cases evaluated |

## Running the Prototype

From the repository root, execute:

```bash
python3 tests/test_adversarial.py
python3 scripts/verify_telemetry.py
```

The test runner generates structured security evidence
in evidence/telemetry.json.

The validation script evaluates the recorded results
against the defined acceptance criteria.

## Security and Governance

The project explores concepts relevant to:

- AI application security
- Adversarial machine learning
- NIST AI risk management
- Security telemetry
- Automated security testing
- Software supply chain transparency
- Continuous security validation

## Scope and Limitations

This project is an academic, deterministic security
prototype. It does not connect to a live AI model
or production service.

Test results are limited to the supplied test cases
and do not establish comprehensive protection against
real-world AI security threats.

Production-specific architectures, commercial
integrations, operational configurations, and
proprietary assets are outside the scope of this
repository.

## Project Status

Under active development.

## Disclaimer

This repository is intended for academic research,
educational purposes, and technical demonstration.

It is not a production-ready security solution.
