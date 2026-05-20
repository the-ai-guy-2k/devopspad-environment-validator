# PCAP — DevOpsPad Environment Validator

## Project Name

DevOpsPad Environment Validator

## Project Purpose

Provide a lightweight readiness validation tool that verifies DevOps environment requirements and generates structured reports for technical and manager review.

## Operational Intent

The tool is intended to validate a local workstation or CI environment by checking required tools, detecting available versions, and producing a JSON readiness report.

## Target User

- DevOps engineers
- platform operators
- release managers
- technical reviewers evaluating environment readiness

## Expected Inputs

- command-line invocation of `python main.py --local`
- command-line invocation of `python main.py --ci`

## Expected Outputs

- console status report with PASS / FAIL results
- `reports/latest_report.json` containing timestamp, mode, OS details, tool checks, versions, and summary status

## Success Criteria

- `--local` runs and reports available local tools
- `--ci` validates CI-safe requirements without failing on optional workstation tools
- `reports/latest_report.json` is generated for each run
- GitHub Actions workflow runs on push and PR branches and validates the project automatically

## Manager-Readable Value

This project gives managers confidence that the environment is ready for deployment and that readiness checks are automated with CI discipline. It demonstrates a stable `deployable` branch workflow and reduces risk by validating key tools before release.

## Technical Proof Points

- Python CLI with no external dependencies
- JSON report generation in `reports/latest_report.json`
- GitHub Actions CI workflow exercising syntax check and CI mode validation
- Branch governance centered on `deployable` and feature branches

## Branch Strategy

- Use `deployable` as the default stable branch
- Use `feature/<short-description>` for development work
- Merge into `deployable` only after CI validation passes

## CI/CD Strategy

The GitHub Actions workflow runs on:

- push to `deployable`
- push to `feature/**`
- pull requests targeting `deployable`

It checks out the repository, sets up Python 3.12, verifies Python syntax, and runs `python main.py --ci`.

## Verification Instructions

1. Run `python main.py --local` locally and review console output
2. Run `python main.py --ci` locally and confirm `reports/latest_report.json` is created
3. Inspect the GitHub Actions workflow in `.github/workflows/ci.yml`
4. Push changes to `deployable` or open a PR to `deployable` to confirm workflow execution

## Future Roadmap

- Document a future local testing script before CI/CD
- Add HTML and exportable report output
- Add a readiness scoring system
- Add OS-specific checks and remediation suggestions
- Integrate with a larger DevOpsPad suite
