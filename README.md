# DevOpsPad Environment Validator

A practical DevOps readiness validation tool that demonstrates automation, operational visibility, CI/CD workflow discipline, and infrastructure readiness checks.

## Project Purpose

This repository provides a small Python CLI utility to verify local DevOps tools and generate a structured readiness report. It helps teams validate their environment before merging into a stable, deployable branch.

## Why This Tool Exists

DevOps teams need a simple way to confirm required tooling is available and that CI-safe validation passes automatically. This project proves that readiness checks, report generation, and workflow discipline can be delivered in a lightweight DevOps utility.

## Features

- Local environment readiness checks for Python, Git, Docker, Terraform, Ansible, and GitHub CLI
- CI-safe validation for Python runtime, Git availability, script execution, and report generation
- JSON readiness report output at `reports/latest_report.json`
- GitHub Actions workflow for automated validation before deployable branch promotion
- Manager-friendly documentation and a clear branch strategy

## Local Usage

Run local mode to validate workstation tooling:

```bash
python main.py --local
```

Expected output includes PASS / FAIL status and detected version information for each supported tool.

## CI/CD Usage

Run CI mode to validate core build requirements without failing for optional workstation tools:

```bash
python main.py --ci
```

This command is used in the GitHub Actions workflow to ensure the project can be automatically validated.

## Branch Strategy

- Default stable branch: `deployable`
- Feature branches: `feature/<short-description>`
- Code is merged into `deployable` only after CI validation passes

## Example Output

```text
DevOpsPad Environment Validator
Mode: local

[PASS] Python: Python 3.12.0
[PASS] Git: git version 2.45.0
[FAIL] Docker: not found
[PASS] Terraform: Terraform v1.8.0
[FAIL] Ansible: not found
[PASS] GitHub CLI: gh version 2.50.0

Summary: FAIL
Report written to: reports/latest_report.json
```

## Project Structure

```text
.github/
  workflows/
    ci.yml
docs/
  PCAP.md
reports/
  .gitkeep
main.py
requirements.txt
README.md
LOCAL_TESTING.md
.gitignore
```

## Roadmap

- Document a future local testing script before CI/CD
- Add HTML report output
- Add a scoring system for tool readiness
- Add OS-specific health checks and remediation guidance
- Add exportable readiness report formats
- Integrate with a larger DevOpsPad suite

## Manager-Facing Value

This tool provides instant operational visibility, confirms toolchain availability, and demonstrates CI/CD workflow discipline. It is built to support manager review and technical validation.

## Technical Proof Points

- Standard library Python implementation
- CI workflow with syntax check and `python main.py --ci`
- Structured JSON report generation
- Stable `deployable` branch governance
- Documentation and PCAP for technical and management review
