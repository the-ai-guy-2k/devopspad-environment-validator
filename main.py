import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from datetime import datetime

REPORT_DIR = os.path.join(os.path.dirname(__file__), "reports")
REPORT_PATH = os.path.join(REPORT_DIR, "latest_report.json")

TOOL_CHECKS = [
    {"name": "Python", "command": ["python", "--version"]},
    {"name": "Git", "command": ["git", "--version"]},
    {"name": "Docker", "command": ["docker", "--version"]},
    {"name": "Terraform", "command": ["terraform", "version", "-help"]},
    {"name": "Ansible", "command": ["ansible", "--version"]},
    {"name": "GitHub CLI", "command": ["gh", "--version"]},
]

CI_SAFE_TOOL_NAMES = {"Python", "Git"}


def run_tool_check(command):
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
        )
        output = (completed.stdout or completed.stderr or "").strip()
        if completed.returncode == 0:
            return True, output
        return False, output or f"returned {completed.returncode}"
    except FileNotFoundError:
        return False, "not found"
    except Exception as exc:
        return False, str(exc)


def discover_python_command():
    if shutil.which("python"):
        return ["python", "--version"]
    if shutil.which("py"):
        return ["py", "--version"]
    return [sys.executable, "--version"]


def build_tool_results(mode):
    results = []
    for tool in TOOL_CHECKS:
        name = tool["name"]
        if mode == "ci" and name not in CI_SAFE_TOOL_NAMES:
            continue

        command = tool["command"]
        if name == "Python":
            command = discover_python_command()

        passed, output = run_tool_check(command)
        status = "PASS" if passed else "FAIL"
        if not output:
            output = "version not detected" if passed else "not found"

        results.append({
            "name": name,
            "status": status,
            "version": output,
        })

    return results


def create_report(report_data):
    os.makedirs(REPORT_DIR, exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as report_file:
        json.dump(report_data, report_file, indent=2)


def summarize_results(results):
    return "PASS" if all(item["status"] == "PASS" for item in results) else "FAIL"


def print_results(mode, results):
    print("DevOpsPad Environment Validator")
    print(f"Mode: {mode}")
    print("")
    for item in results:
        print(f"[{item['status']}] {item['name']}: {item['version']}")
    print("")
    summary = summarize_results(results)
    print(f"Summary: {summary}")
    print(f"Report written to: {REPORT_PATH}")


def main():
    parser = argparse.ArgumentParser(
        description="DevOpsPad Environment Validator CLI"
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--local", action="store_true", help="Run local environment checks")
    group.add_argument("--ci", action="store_true", help="Run CI-safe environment validation")
    args = parser.parse_args()

    mode = "ci" if args.ci else "local"
    results = build_tool_results(mode)

    report_data = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "mode": mode,
        "operating_system": platform.platform(),
        "checked_tools": results,
        "summary_status": summarize_results(results),
    }

    create_report(report_data)
    print_results(mode, results)
    return 0 if report_data["summary_status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
