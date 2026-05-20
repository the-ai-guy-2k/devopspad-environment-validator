# Local Testing

## Run Local Mode

From the project root, run:

```bash
python main.py --local
```

This validates local workstation tooling and prints PASS / FAIL status for each tool.

## Run CI Mode Locally

From the project root, run:

```bash
python main.py --ci
```

This validates CI-safe requirements and generates the JSON report without failing on optional workstation tools.

## Expected Output

- `--local` prints status for Python, Git, Docker, Terraform, Ansible, and GitHub CLI
- `--ci` prints status only for CI-safe checks
- Both modes write `reports/latest_report.json`

## Interpret PASS / FAIL

- `PASS` means the tool was found and version information was retrieved successfully
- `FAIL` means the command was missing or version information could not be obtained
- In local mode, optional tools may fail without interfering with CI-safe validation
- In CI mode, Git and Python are required for success

## Validate Report Generation

Check that `reports/latest_report.json` exists after running either mode.

```bash
ls reports\latest_report.json
```

Open the file to verify it contains:

- timestamp
- mode
- operating system
- checked tools
- status for each tool
- version information
- summary status

## Troubleshooting

- If `python` is not found, verify Python is installed and available in PATH
- If `git` is not found in CI mode, install Git and ensure it is accessible from the terminal
- If optional tools fail in local mode, confirm the tool is installed and available in PATH
- If the report is not written, confirm write permissions for the `reports` directory
