"""Safety modules remain importable in fresh processes in any public order."""
from __future__ import annotations

import subprocess
import sys

import pytest

from nexus.core.process_utils import NO_WINDOW_CREATIONFLAGS


@pytest.mark.parametrize(
    "statement",
    (
        "import nexus.safety.approval; import nexus.safety.tool_executor",
        "import nexus.core.config; from nexus.safety import ToolExecutor",
        "from nexus.safety import ApprovalWorkflow; import nexus.core.config",
        "from nexus.safety import ActionBlocked, RiskTierEvaluator, TierDecision",
    ),
)
def test_safety_public_imports_are_order_independent(statement: str) -> None:
    completed = subprocess.run(
        [sys.executable, "-X", "utf8", "-c", statement],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=20,
        check=False,
        creationflags=NO_WINDOW_CREATIONFLAGS,
    )

    assert completed.returncode == 0, completed.stderr
