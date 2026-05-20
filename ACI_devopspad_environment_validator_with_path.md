# ACI — DevOpsPad Environment Validator

## Purpose

This ACI instructs Copilot to create the `devopspad-environment-validator` project as a working DevOps readiness validation tool.

The project must demonstrate:

- DevOps environment validation
- local repo initialization
- remote GitHub repo setup
- GitHub Actions CI/CD workflow
- deployable branch governance
- manager-readable documentation
- technical verification artifacts

---

## Project Name

DevOpsPad Environment Validator

## Repo Name

devopspad-environment-validator

## Required Local Project Folder

Use this exact folder as the project root:

```text
C:\Users\tim\Documents\business_related\The_AI_Guy\nebula\devops_toolkit_bootstrap\devopspad-environment-validator
```

Do not create the project somewhere else.

If the folder does not exist, create it.

If the folder already exists, use it as the project root and create/update the required files inside it.

## Remote Repo

```text
https://github.com/the-ai-guy-2k/devopspad-environment-validator.git
```

---

# Copilot Execution Context

Copilot should assume the user is working from VS Code on Windows.

Before creating files or running git commands, Copilot should ensure the terminal is operating inside:

```powershell
cd "C:\Users\tim\Documents\business_related\The_AI_Guy\nebula\devops_toolkit_bootstrap\devopspad-environment-validator"
```

All files, folders, git commands, GitHub Actions files, documentation, and generated code must be created from this project root.

Copilot should not create nested duplicate folders like:

```text
devopspad-environment-validator/devopspad-environment-validator/
```

The folder listed above is already the project root.

---

# Required Branch Standard

Use `deployable` as the default stable branch.

`deployable` represents code that is:

- stable
- CI/CD validated
- demo-ready
- deployable
- safe to show to managers or technical reviewers

Do not use `main` as the default working model.

Development work should happen on feature branches using this pattern:

```bash
feature/<short-description>
```

Code should only be merged into `deployable` after passing the GitHub Actions CI/CD workflow.

---

# Required Folder Structure

Create the following structure inside the required project root:

```text
devopspad-environment-validator/
├── .github/
│   └── workflows/
│       └── ci.yml
├── docs/
│   └── PCAP.md
├── reports/
│   └── .gitkeep
├── main.py
├── requirements.txt
├── README.md
├── LOCAL_TESTING.md
└── .gitignore
```

---

# Application Requirements

Build `main.py` as a Python CLI tool.

The tool must support:

```bash
python main.py --local
python main.py --ci
```

Use only Python standard library for MVP.

Recommended modules:

- argparse
- subprocess
- shutil
- platform
- datetime
- json
- sys

---

# Local Mode Behavior

When run with:

```bash
python main.py --local
```

Check the following tools:

- Python
- Git
- Docker
- Terraform
- Ansible
- GitHub CLI

For each tool:

- check whether the command exists
- attempt to retrieve version info
- print PASS or FAIL
- print detected version if available

Example output:

```text
DevOpsPad Environment Validator
Mode: local

[PASS] Python: Python 3.12.0
[PASS] Git: git version 2.45.0
[FAIL] Docker: not found
[PASS] Terraform: Terraform v1.8.0
[FAIL] Ansible: not found
[PASS] GitHub CLI: gh version 2.50.0
```

---

# CI Mode Behavior

When run with:

```bash
python main.py --ci
```

Only validate CI-safe requirements:

- Python runtime
- Git availability
- script execution
- report generation

CI mode must not fail because optional workstation tools such as Docker, Terraform, Ansible, or GitHub CLI are missing.

---

# Report Output

Each run should create:

```text
reports/latest_report.json
```

The report should include:

- timestamp
- mode
- operating system
- checked tools
- status for each tool
- version if found
- summary status

The `.gitignore` should ignore generated JSON reports but keep the reports folder through `reports/.gitkeep`.

---

# README.md Requirements

Create a professional README.md that includes:

- project name
- project purpose
- why the tool exists
- features
- local usage
- CI/CD usage
- branch strategy
- example output
- project structure
- roadmap
- manager-facing value
- technical proof points

Position the project as:

> A practical DevOps readiness validation tool that demonstrates automation, operational visibility, CI/CD workflow discipline, and infrastructure readiness checks.

---

# PCAP.md Requirements

Create this file inside the repository:

```text
docs/PCAP.md
```

Do not leave the PCAP as an external note.

The PCAP must be written in Markdown so it is committed to the repository and viewable from the remote GitHub repo.

The PCAP must include:

- project name
- project purpose
- operational intent
- target user
- expected inputs
- expected outputs
- success criteria
- manager-readable value
- technical proof points
- branch strategy
- CI/CD strategy
- verification instructions
- future roadmap

The PCAP should explain the project in a way that a manager can understand and a technical reviewer can verify.

---

# LOCAL_TESTING.md Requirements

Create LOCAL_TESTING.md.

It should explain:

- how to run local mode
- how to run CI mode locally
- expected output
- how to interpret PASS / FAIL
- common troubleshooting notes
- how to validate report generation

---

# .gitignore Requirements

Create a Python-focused `.gitignore`.

It should ignore:

```text
__pycache__/
*.pyc
.env
.venv/
venv/
.DS_Store
reports/*.json
```

But it must keep:

```text
reports/.gitkeep
```

---

# GitHub Actions / CI-CD Requirements

Create this workflow file:

```text
.github/workflows/ci.yml
```

The workflow name should be:

```text
DevOpsPad Environment Validator CI
```

The workflow must run on:

- push to deployable
- pull_request to deployable
- push to feature branches

Use this trigger pattern:

```yaml
on:
  push:
    branches:
      - deployable
      - "feature/**"
  pull_request:
    branches:
      - deployable
```

The workflow must:

1. checkout the repository
2. set up Python 3.12
3. display the Python version
4. run a syntax check
5. run the application in CI mode

The workflow should run these commands:

```bash
python -m py_compile main.py
python main.py --ci
```

This pipeline proves the project can be validated automatically through GitHub Actions before being treated as deployable.

---

# Git Automation Requirements

After creating the files:

1. Initialize the local git repository.
2. Add all files.
3. Commit the initial project.
4. Rename the local branch to `deployable`.
5. Add the remote origin.
6. Push `deployable` to the remote repo.
7. Set the remote GitHub default branch to `deployable` using GitHub CLI.

Use these commands:

```bash
git init
git add .
git commit -m "Initial DevOpsPad environment validator MVP with CI workflow"
git branch -M deployable
git remote add origin https://github.com/the-ai-guy-2k/devopspad-environment-validator.git
git push -u origin deployable
gh repo edit the-ai-guy-2k/devopspad-environment-validator --default-branch deployable
```

If the remote origin already exists, update it instead of failing:

```bash
git remote set-url origin https://github.com/the-ai-guy-2k/devopspad-environment-validator.git
```

---

# Feature Branch Workflow Requirement

After the `deployable` branch is created and pushed, create a feature branch for future development:

```bash
git checkout -b feature/local-testing-script-roadmap
```

Do not build the local testing script yet.

Only document it as a future enhancement.

---

# Commit Message Standards

Use commit messages that are useful to both managers and technical reviewers.

Recommended commit message:

```bash
git commit -m "Initial DevOpsPad environment validator MVP with CI workflow"
```

If using multiple commits:

```bash
git commit -m "Create project structure and operational documentation"
git commit -m "Add Python environment validation CLI"
git commit -m "Add GitHub Actions CI workflow"
git commit -m "Add PCAP and local testing documentation"
```

---

# Verification Commands

After build, run:

```bash
python main.py --local
python main.py --ci
git status
git branch
git remote -v
```

Expected result:

- local mode runs
- CI mode runs
- report file is generated
- git repo is clean after commit
- deployable branch exists
- remote origin is configured
- deployable branch is pushed
- GitHub default branch is set to deployable

---

# Final Response Expected From Copilot

After execution, summarize:

- files created
- commands run
- branch created
- remote push status
- whether GitHub default branch was changed to deployable
- how to verify locally
- GitHub Actions workflow location
- what to check in GitHub Actions

---

# Important Boundaries

Keep MVP simple.

Do not add:

- Flask
- database
- frontend
- Docker containerization
- cloud deployment
- complex config system

This should be a small, working, professional Python CLI utility.

---

# Future Enhancement Placeholder

Do not build this yet, but leave roadmap notes for:

- local testing script before CI/CD
- HTML report output
- scoring system
- OS-specific checks
- remediation suggestions
- exportable readiness report
- integration into larger DevOpsPad suite
