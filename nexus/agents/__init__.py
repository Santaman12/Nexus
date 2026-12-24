"""Nexus-Agent registry — live tree of all active Nexus-Agents.

Subscribes to the EventBus and builds an in-memory tree from the Phase-5.5
instrumentation events (NexusAgentTaskStarted/Completed, BrainTurnStarted/
Completed, ToolCallStarted/Completed, HarnessDispatched/Completed).
Consumed by the desktop app canvas view via the API
``GET /api/sub-agents/tree``.
"""
from .registry import AgentNode, NexusAgentRegistry

__all__ = ["AgentNode", "NexusAgentRegistry"]
