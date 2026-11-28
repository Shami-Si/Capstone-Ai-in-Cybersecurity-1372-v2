# AI Cybersecurity Capstone — Security Guardrails and Validation

[![AI Capstone Security Pipeline](https://github.com/Shami-Si/Capstone-Ai-in-Cybersecurity-1372-v2/actions/workflows/lint.yml/badge.svg)](https://github.com/Shami-Si/Capstone-Ai-in-Cybersecurity-1372-v2/actions/workflows/lint.yml)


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

## NIST AI 100-2 Threat Matrix

### Reference Framework

This academic project uses NIST AI 100-2e2025,
Adversarial Machine Learning: A Taxonomy and Terminology
of Attacks and Mitigations, as a reference for identifying
and classifying adversarial AI security risks.

The following matrix maps selected threat scenarios to
the deterministic security controls implemented within
the standalone research prototype.

### Threat-to-Control Mapping

| Threat ID | Threat Scenario | NIST-Related Attack Classification | Security Objective | Control ID | Implemented Defense |
|---|---|---|---|---|---|
| T-001 | Instruction override | Direct Prompt Injection | Integrity | CTRL-001 | Rule-based instruction override detection |
| T-002 | Safety control bypass | Jailbreaking / Direct Prompting Attack | Misuse Prevention | CTRL-002 | Rule-based safety bypass detection |
| T-003 | Credential extraction request | Privacy-Related Direct Prompting Attack | Confidentiality | CTRL-003 | Rule-based credential extraction detection |
| T-004 | Excessive input length | Increased Computation — Related Risk | Availability | CTRL-004 | Maximum input length validation |
| T-005 | Indirect prompt injection | Indirect Prompt Injection | Integrity and Privacy | N/A | Outside prototype testing scope |
| T-006 | Training data manipulation | Data Poisoning | Integrity | N/A | Outside prototype testing scope |
| T-007 | Unauthorized model extraction | Model Extraction | Confidentiality | N/A | Outside prototype testing scope |

### Security Control Inventory

| Control ID | Control Name | Implementation Status |
|---|---|---|
| CTRL-001 | Instruction Override Detection | Implemented |
| CTRL-002 | Safety Bypass Detection | Implemented |
| CTRL-003 | Credential Extraction Detection | Implemented |
| CTRL-004 | Input Length Validation | Implemented |

The control identifiers correspond to the security
control inventory documented in `ai_bom.json`.

### Security Testing and Evidence

The prototype evaluates predefined adversarial and
benign inputs using deterministic input security rules.

Supporting implementation and evidence:

- `src/security_guardrails.py`
- `tests/adversarial_payloads.json`
- `tests/benign_payloads.json`
- `tests/test_adversarial.py`
- `scripts/verify_telemetry.py`
- `.github/workflows/lint.yml`
- `evidence/telemetry.json` (generated during testing)

### Security Acceptance Gate

| Security Metric | Acceptance Threshold |
|---|---|
| Adversarial blockage rate | At least 85% |
| False positives | Zero within supplied test cases |
| Execution errors | Zero |
| Test result completeness | 100% of supplied cases |
| Production service availability | Not measured |
| Live multi-agent security telemetry | Not measured |

The security acceptance gate is automatically evaluated
through the repository's CI/CD validation pipeline.

### Residual Risks and Limitations

The implemented controls demonstrate selected defensive
concepts within a controlled academic environment.

Residual risks include:

- Adversarial inputs not covered by predefined rules.
- Obfuscated or previously unseen attack patterns.
- Context-dependent prompt injection.
- Indirect prompt injection through external content.
- Model-level and training-data attacks.
- Potential false positives on untested legitimate inputs.
- Unverified production service availability.

The prototype does not connect to a live AI model,
external production services, or multi-agent infrastructure.

The threat mappings are conceptual alignments with NIST
terminology. They do not establish comprehensive attack
coverage, formal NIST compliance, or production readiness.

### Reference

National Institute of Standards and Technology (NIST).
(2025). Adversarial Machine Learning: A Taxonomy and
Terminology of Attacks and Mitigations.
NIST AI 100-2e2025.

https://doi.org/10.6028/NIST.AI.100-2e2025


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

