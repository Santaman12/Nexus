"""Back-compat tests for the 2026-06-29 Nexus-Agents config-key rename.

Verifies that existing installs whose nexus.toml / env-vars still use the OLD
key names ([brain.sub_nexus], [harness.openclaw], [sub_agents]) continue to
populate the new fields (brain.worker, harness.nexus_agent, nexus_agents)
after the rename.  Also verifies that the NEW key names work.

These tests do NOT touch the real nexus.toml on disk.
"""
from __future__ import annotations

import os

import pytest

from nexus.core.config import BrainConfig, HarnessConfig, NexusConfig


# ---------------------------------------------------------------------------
# 6a — [sub_agents] → [nexus_agents]
# ---------------------------------------------------------------------------


def test_nexus_agents_populated_from_old_sub_agents_key() -> None:
    """Old [sub_agents] TOML key populates the new nexus_agents field."""
    cfg = NexusConfig(**{"sub_agents": {"output_dir": "old-path"}})
    assert cfg.nexus_agents is not None


def test_nexus_agents_populated_from_new_key() -> None:
    """New [nexus_agents] TOML key populates nexus_agents field."""
    cfg = NexusConfig(**{"nexus_agents": {"output_dir": "new-path"}})
    assert cfg.nexus_agents is not None


def test_nexus_agents_default_when_absent() -> None:
    """Absent [nexus_agents] / [sub_agents] block yields the default."""
    cfg = NexusConfig()
    assert cfg.nexus_agents is not None  # default_factory


# ---------------------------------------------------------------------------
# 6b — [harness.openclaw] → [harness.nexus_agent]
# ---------------------------------------------------------------------------


def test_harness_nexus_agent_from_old_openclaw_key() -> None:
    """Old [harness.openclaw] TOML key populates the new nexus_agent field."""
    cfg = HarnessConfig(**{"openclaw": {"version": "1.0.0", "enabled": True}})
    assert cfg.nexus_agent is not None
    assert cfg.nexus_agent.version == "1.0.0"
    assert cfg.nexus_agent.enabled is True


def test_harness_nexus_agent_from_new_key() -> None:
    """New [harness.nexus_agent] TOML key populates nexus_agent field."""
    cfg = HarnessConfig(**{"nexus_agent": {"version": "2.0.0", "enabled": False}})
    assert cfg.nexus_agent is not None
    assert cfg.nexus_agent.version == "2.0.0"


def test_harness_nexus_agent_none_when_absent() -> None:
    """Absent harness block leaves nexus_agent as None."""
    cfg = HarnessConfig()
    assert cfg.nexus_agent is None


# ---------------------------------------------------------------------------
# 6c — [brain.sub_nexus] → [brain.worker]   (highest risk)
# ---------------------------------------------------------------------------


def test_brain_worker_from_old_sub_nexus_key() -> None:
    """Old [brain.sub_nexus] TOML key populates the new brain.worker field."""
    cfg = BrainConfig(
        **{"sub_nexus": {"provider": "antigravity", "model": "claude-opus-4-8"}}
    )
    assert cfg.worker is not None
    assert cfg.worker.provider == "antigravity"
    assert cfg.worker.model == "claude-opus-4-8"


def test_brain_worker_from_new_key() -> None:
    """New [brain.worker] TOML key populates brain.worker field."""
    cfg = BrainConfig(
        **{"worker": {"provider": "gemini", "model": "gemini-3.5-flash"}}
    )
    assert cfg.worker is not None
    assert cfg.worker.provider == "gemini"
    assert cfg.worker.model == "gemini-3.5-flash"


def test_brain_worker_none_when_absent() -> None:
    """Absent [brain.worker] / [brain.sub_nexus] block leaves worker as None."""
    cfg = BrainConfig()
    assert cfg.worker is None


def test_brain_worker_fallback_chain_preserved() -> None:
    """Fallback fields on the old block come through intact."""
    cfg = BrainConfig(
        **{
            "sub_nexus": {
                "provider": "antigravity",
                "model": "claude-opus-4-8",
                "fallback_provider": "gemini",
                "fallback_model": "gemini-3.1-pro-preview",
            }
        }
    )
    assert cfg.worker is not None
    assert cfg.worker.fallback_provider == "gemini"
    assert cfg.worker.fallback_model == "gemini-3.1-pro-preview"


# ---------------------------------------------------------------------------
# Full round-trip via NexusConfig (as load_config constructs it)
# ---------------------------------------------------------------------------


def test_full_config_old_keys_round_trip() -> None:
    """NexusConfig(**raw_dict_with_old_keys) populates all three renamed fields."""
    raw = {
        "brain": {
            "sub_nexus": {
                "provider": "antigravity",
                "model": "claude-opus-4-8",
            }
        },
        "harness": {
            "openclaw": {
                "version": "1.0.0",
                "enabled": False,
            }
        },
        "sub_agents": {},
    }
    cfg = NexusConfig(**raw)

    # brain.worker (was brain.sub_nexus)
    assert cfg.brain.worker is not None
    assert cfg.brain.worker.provider == "antigravity"
    assert cfg.brain.worker.model == "claude-opus-4-8"

    # harness.nexus_agent (was harness.openclaw)
    assert cfg.harness.nexus_agent is not None
    assert cfg.harness.nexus_agent.version == "1.0.0"

    # nexus_agents (was sub_agents)
    assert cfg.nexus_agents is not None


def test_full_config_new_keys_round_trip() -> None:
    """NexusConfig(**raw_dict_with_new_keys) also populates all three fields."""
    raw = {
        "brain": {
            "worker": {
                "provider": "gemini",
                "model": "gemini-3.5-flash",
            }
        },
        "harness": {
            "nexus_agent": {
                "version": "2.0.0",
                "enabled": False,
            }
        },
        "nexus_agents": {},
    }
    cfg = NexusConfig(**raw)

    assert cfg.brain.worker is not None
    assert cfg.brain.worker.provider == "gemini"

    assert cfg.harness.nexus_agent is not None
    assert cfg.harness.nexus_agent.version == "2.0.0"

    assert cfg.nexus_agents is not None


# ---------------------------------------------------------------------------
# ENV migration shim (_migrate_worker_env_vars)
# ---------------------------------------------------------------------------


def test_migrate_worker_env_vars_copies_old_to_new(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Old NEXUS__BRAIN__SUB_NEXUS__PROVIDER is copied to the new name."""
    from nexus.core.config import _migrate_worker_env_vars

    monkeypatch.setenv("NEXUS__BRAIN__SUB_NEXUS__PROVIDER", "antigravity")
    monkeypatch.delenv("NEXUS__BRAIN__WORKER__PROVIDER", raising=False)

    _migrate_worker_env_vars()

    assert os.environ["NEXUS__BRAIN__WORKER__PROVIDER"] == "antigravity"


def test_migrate_worker_env_vars_does_not_overwrite_new(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Does not overwrite NEXUS__BRAIN__WORKER__PROVIDER if already set."""
    from nexus.core.config import _migrate_worker_env_vars

    monkeypatch.setenv("NEXUS__BRAIN__SUB_NEXUS__PROVIDER", "old-value")
    monkeypatch.setenv("NEXUS__BRAIN__WORKER__PROVIDER", "gemini")

    _migrate_worker_env_vars()

    assert os.environ["NEXUS__BRAIN__WORKER__PROVIDER"] == "gemini"  # unchanged


def test_migrate_worker_env_vars_noop_when_old_absent(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """No-op when neither old nor new is set."""
    from nexus.core.config import _migrate_worker_env_vars

    monkeypatch.delenv("NEXUS__BRAIN__SUB_NEXUS__PROVIDER", raising=False)
    monkeypatch.delenv("NEXUS__BRAIN__WORKER__PROVIDER", raising=False)

    _migrate_worker_env_vars()  # must not raise

    assert "NEXUS__BRAIN__WORKER__PROVIDER" not in os.environ
