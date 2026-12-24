"""Whisper-bar overlay package — the slim default on-screen representation.

``NexusBarOverlay`` is imported lazily so this package stays importable on a
headless host (no tkinter) for capability probing and tests.
"""
from __future__ import annotations

__all__ = ["NexusBarOverlay", "NullOverlay"]


def __getattr__(name: str):  # lazy: avoid importing tkinter on headless import
    if name == "NexusBarOverlay":
        from nexus.ui.nexusbar.overlay import NexusBarOverlay

        return NexusBarOverlay
    if name == "NullOverlay":
        from nexus.ui.nexusbar.null_overlay import NullOverlay

        return NullOverlay
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
