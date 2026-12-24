"""Boot-time heal for stale inherited provider env vars.

A long-running ancestor process (e.g. Windows Explorer, started at login) can
freeze a STALE value of a ``NEXUS__*__PROVIDER`` user-scope env var in its
process environment. Every Nexus instance launched from it inherits that stale
value. Because ``_apply_env_overrides`` lets ``NEXUS__*`` win over nexus.toml,
the stale value silently overrides the correct, drift-guard-maintained choice —
e.g. a TTS switch to ``cartesia`` reverts to ``gemini-flash-tts`` on every boot.

``refresh_persisted_env_from_user_registry`` is called once at app boot, BEFORE
``load_config``, and overwrites ``os.environ`` for the persistent provider keys
with the authoritative HKCU\\Environment value (which the drift-guard keeps in
sync with nexus.toml + config-soll.json). A stale inherited value can then  # i18n-allow: "config-soll" is the real config_writer identifier/filename, not prose
never win. The registry reader is injectable so these tests need no real winreg.
"""
from __future__ import annotations

import os

import pytest

from nexus.core import config


def test_refresh_overwrites_stale_process_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """A process env that disagrees with the registry is healed to the registry value."""
    monkeypatch.setenv("NEXUS__TTS__PROVIDER", "gemini-flash-tts")  # stale inherited
    reg = {"NEXUS__TTS__PROVIDER": "cartesia"}  # authoritative

    changed = config.refresh_persisted_env_from_user_registry(read=reg.get)

    assert os.environ["NEXUS__TTS__PROVIDER"] == "cartesia"
    assert changed == {"NEXUS__TTS__PROVIDER": "cartesia"}


def test_refresh_skips_when_already_in_sync(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("NEXUS__TTS__PROVIDER", "cartesia")
    reg = {"NEXUS__TTS__PROVIDER": "cartesia"}

    changed = config.refresh_persisted_env_from_user_registry(read=reg.get)

    assert os.environ["NEXUS__TTS__PROVIDER"] == "cartesia"
    assert changed == {}  # no needless rewrite


def test_refresh_ignores_unpinned_keys(monkeypatch: pytest.MonkeyPatch) -> None:
    """A key absent from the registry (reader returns None) is left untouched."""
    monkeypatch.setenv("NEXUS__STT__PROVIDER", "groq-api")

    changed = config.refresh_persisted_env_from_user_registry(read=lambda name: None)

    assert os.environ["NEXUS__STT__PROVIDER"] == "groq-api"  # untouched
    assert changed == {}


def test_refresh_sets_env_when_process_var_absent(monkeypatch: pytest.MonkeyPatch) -> None:
    """When the process has no value at all, the registry value is applied."""
    monkeypatch.delenv("NEXUS__BRAIN__PRIMARY", raising=False)
    reg = {"NEXUS__BRAIN__PRIMARY": "gemini"}

    changed = config.refresh_persisted_env_from_user_registry(read=reg.get)

    assert os.environ["NEXUS__BRAIN__PRIMARY"] == "gemini"
    assert changed == {"NEXUS__BRAIN__PRIMARY": "gemini"}


def test_refresh_covers_all_persistent_provider_keys() -> None:
    """The healed key set must include every user-switchable provider tier so a
    future tier (e.g. a new provider class) is not forgotten."""
    keys = set(config._PERSISTED_PROVIDER_ENV_KEYS)
    assert {
        "NEXUS__BRAIN__PRIMARY",
        "NEXUS__BRAIN__SUB_NEXUS__PROVIDER",
        "NEXUS__TTS__PROVIDER",
        "NEXUS__STT__PROVIDER",
        # ack_brain master + flash provider: drift-guard-maintained, so a stale
        # inherited value must heal too. Forensic 2026-06-21: a restart inherited
        # NEXUS__ACK_BRAIN__ENABLED=false / PROVIDER=gemini from a pre-change
        # ancestor env; not being on this list, it survived the restart and kept
        # the grounded spawn announcer in canned-pool mode despite the registry
        # already holding enabled=true / provider=grok.
        "NEXUS__ACK_BRAIN__ENABLED",
        "NEXUS__ACK_BRAIN__PROVIDER",
        "NEXUS__ACK_BRAIN__FALLBACK_PROVIDER",
        # TTS engine selection beyond the provider tier. Forensic 2026-06-22: an
        # in-app restart inherited a stale env (use_vertex=true / model=sonic-2 /
        # voice=leo) from a pre-change ancestor; PROVIDER healed but these did
        # not, leaving Gemini-TTS on the wrong Vertex billing path with a bogus
        # model even after the registry was corrected to the AI-Studio key path.
        "NEXUS__TTS__MODEL",
        "NEXUS__TTS__USE_VERTEX",
        "NEXUS__TTS__VOICE_DE",
        "NEXUS__TTS__VOICE_EN",
    } <= keys


def test_refresh_heals_stale_tts_vertex_model_and_voice(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The exact 2026-06-22 regression: a stale inherited TTS env (Vertex on, a
    bogus model, the wrong voice) is healed to the registry's AI-Studio values
    so a restart actually switches Gemini-TTS back to the topped-up key path."""
    monkeypatch.setenv("NEXUS__TTS__USE_VERTEX", "true")  # stale inherited
    monkeypatch.setenv("NEXUS__TTS__MODEL", "sonic-2")  # stale, wrong engine
    monkeypatch.setenv("NEXUS__TTS__VOICE_DE", "leo")  # stale
    monkeypatch.setenv("NEXUS__TTS__VOICE_EN", "leo")  # stale
    reg = {
        "NEXUS__TTS__USE_VERTEX": "false",
        "NEXUS__TTS__MODEL": "gemini-3.1-flash-tts-preview",
        "NEXUS__TTS__VOICE_DE": "Charon",
        "NEXUS__TTS__VOICE_EN": "Charon",
    }

    changed = config.refresh_persisted_env_from_user_registry(read=reg.get)

    assert os.environ["NEXUS__TTS__USE_VERTEX"] == "false"
    assert os.environ["NEXUS__TTS__MODEL"] == "gemini-3.1-flash-tts-preview"
    assert os.environ["NEXUS__TTS__VOICE_DE"] == "Charon"
    assert os.environ["NEXUS__TTS__VOICE_EN"] == "Charon"
    assert changed["NEXUS__TTS__USE_VERTEX"] == "false"


def test_refresh_heals_stale_ack_brain_enabled(monkeypatch: pytest.MonkeyPatch) -> None:
    """The exact 2026-06-21 regression: a stale inherited enabled=false is healed
    to the registry's true, so the spawn announcer's LLM path is wired on boot."""
    monkeypatch.setenv("NEXUS__ACK_BRAIN__ENABLED", "false")  # stale inherited
    monkeypatch.setenv("NEXUS__ACK_BRAIN__PROVIDER", "openai")  # stale, dead provider
    reg = {
        "NEXUS__ACK_BRAIN__ENABLED": "true",
        "NEXUS__ACK_BRAIN__PROVIDER": "gemini",
    }

    changed = config.refresh_persisted_env_from_user_registry(read=reg.get)

    assert os.environ["NEXUS__ACK_BRAIN__ENABLED"] == "true"
    assert os.environ["NEXUS__ACK_BRAIN__PROVIDER"] == "gemini"
    assert changed["NEXUS__ACK_BRAIN__ENABLED"] == "true"
    assert changed["NEXUS__ACK_BRAIN__PROVIDER"] == "gemini"


def test_refresh_heals_stale_live_thinking_model(monkeypatch: pytest.MonkeyPatch) -> None:
    """2026-09-29: a restart inherited the old, ~20x pricier GPT-Live thinking
    model although the registry already held the user's cheaper choice."""
    monkeypatch.setenv("NEXUS__LIVE__BACKEND_MODEL", "expensive-model")  # stale inherited
    reg = {"NEXUS__LIVE__BACKEND_MODEL": "cheap-model"}

    changed = config.refresh_persisted_env_from_user_registry(read=reg.get)

    assert os.environ["NEXUS__LIVE__BACKEND_MODEL"] == "cheap-model"
    assert changed == {"NEXUS__LIVE__BACKEND_MODEL": "cheap-model"}


def test_refresh_default_reader_is_noop_off_win32(monkeypatch: pytest.MonkeyPatch) -> None:
    """With no injected reader on a non-win32 platform the default reader yields
    None for every key, so nothing is changed (cloud-first / Linux VPS safe)."""
    monkeypatch.setattr(config.sys, "platform", "linux")
    monkeypatch.setenv("NEXUS__TTS__PROVIDER", "cartesia")

    changed = config.refresh_persisted_env_from_user_registry()

    assert changed == {}
    assert os.environ["NEXUS__TTS__PROVIDER"] == "cartesia"
