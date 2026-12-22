"""The test and hygiene workflows run on every push to dev."""
import re
from pathlib import Path

import pytest

WORKFLOWS_DIR = Path(__file__).parents[2] / ".github" / "workflows"


@pytest.mark.parametrize("name", [
    "build-tests.yml",
    "coverage.yml",
    "license_check.yml",
    "lint.yml",
    "pip_audit.yml",
    "repo-health.yml",
])
@pytest.mark.xfail(strict=True, raises=AssertionError,
                   reason="OpenVoiceOS/ovos-gui-api-client#11")
def test_runs_on_dev_push(name):
    text = (WORKFLOWS_DIR / name).read_text()
    push = re.search(r"^  push:\n    branches: \[(.*)\]$", text, re.MULTILINE)
    assert push, f"{name} has no push trigger"
    assert "dev" in push.group(1).split(", "), f"{name} does not run on dev pushes"
