"""Read-only checks for the RedTeam-Agent Phase 1 project scaffold.

Uses only the Python standard library. Does not load local configuration,
inspect environment variables, access the network, or launch external tools.
"""

from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
REQUIRED_PATHS = (
    "README.md", "pyproject.toml", ".gitignore", ".env.example",
    "config/settings.example.yaml", "config/authorized_targets.example.yaml",
    "docs/architecture.md", "docs/installation.md", "docs/authorized-use.md",
    "src/redteam_agent/__init__.py", "src/redteam_agent/main.py",
    "src/redteam_agent/agents", "src/redteam_agent/models",
    "src/redteam_agent/tools", "src/redteam_agent/integrations",
    "src/redteam_agent/policies", "src/redteam_agent/logging", "scripts",
    "tests/unit", "tests/integration", "tests/safety", "reports",
)


def main() -> int:
    failures = 0

    for relative_path in REQUIRED_PATHS:
        path = PROJECT_ROOT / relative_path
        exists = path.is_file() or path.is_dir()
        print(f"{'PASS' if exists else 'FAIL'} structure: {relative_path}")
        failures += not exists

    try:
        with (PROJECT_ROOT / "pyproject.toml").open("rb") as stream:
            project = tomllib.load(stream).get("project", {})
        required_python = project.get("requires-python", "")
        match = re.fullmatch(r">=\s*(\d+)\.(\d+)", required_python)
        if match is None:
            print("FAIL Python version: unsupported requires-python declaration")
            failures += 1
        else:
            minimum = tuple(map(int, match.groups()))
            current = sys.version_info[:2]
            ok = current >= minimum
            print(f"{'PASS' if ok else 'FAIL'} Python version: running {current[0]}.{current[1]}, requires {required_python}")
            failures += not ok
    except (OSError, tomllib.TOMLDecodeError) as error:
        print(f"FAIL Python version: cannot read pyproject.toml ({error})")
        failures += 1

    try:
        settings = (PROJECT_ROOT / "config/settings.example.yaml").read_text(encoding="utf-8")
        expected_settings = {
            "dry_run": "true",
            "require_authorized_targets": "true",
            "allow_external_network": "false",
            "enable_security_tools": "false",
        }
        for key, expected in expected_settings.items():
            pattern = rf"^\s*{re.escape(key)}:\s*{expected}\s*(?:#.*)?$"
            ok = re.search(pattern, settings, re.MULTILINE) is not None
            print(f"{'PASS' if ok else 'FAIL'} setting: {key} is {expected}")
            failures += not ok

        targets = (PROJECT_ROOT / "config/authorized_targets.example.yaml").read_text(encoding="utf-8")
        empty = re.search(r"^authorized_targets:\s*\[\s*\]\s*(?:#.*)?$", targets, re.MULTILINE) is not None
        print(f"{'PASS' if empty else 'FAIL'} authorized targets: empty")
        failures += not empty
    except OSError as error:
        print(f"FAIL configuration templates: cannot read required example ({error})")
        failures += 1

    print(f"Health check {'passed' if failures == 0 else 'failed'} ({failures} issue(s)).")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
