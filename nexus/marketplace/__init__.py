"""Plugin Marketplace — connect Personal Nexus to third-party services."""

from nexus.marketplace.auth.base import (
    AuthHandler,
    AuthSession,
    FlowRegistry,
    FlowResult,
    get_registry,
    pkce_pair,
)
from nexus.marketplace.auth.oauth_dcr import DcrConfig, HostedMcpDcrHandler
from nexus.marketplace.catalog import (
    AuthConfig,
    HostedMcpAllowlistAuth,
    HostedMcpOAuthDcrAuth,
    OAuthDeviceFlowAuth,
    OAuthPkceLoopbackAuth,
    PatPasteAuth,
    PluginCatalog,
    PluginSpec,
)
from nexus.marketplace.catalog_data import clear_cache, load_catalog
from nexus.marketplace.oauth_callback_server import (
    CallbackResult,
    CallbackTimeoutError,
    OAuthCallbackServer,
)
from nexus.marketplace.token_store import (
    InMemoryBackend,
    KeyringBackend,
    TokenBackend,
    Tokens,
    TokenStore,
)

__all__ = [
    "AuthConfig",
    "AuthHandler",
    "AuthSession",
    "CallbackResult",
    "CallbackTimeoutError",
    "DcrConfig",
    "FlowRegistry",
    "FlowResult",
    "HostedMcpAllowlistAuth",
    "HostedMcpDcrHandler",
    "HostedMcpOAuthDcrAuth",
    "InMemoryBackend",
    "KeyringBackend",
    "OAuthCallbackServer",
    "OAuthDeviceFlowAuth",
    "OAuthPkceLoopbackAuth",
    "PatPasteAuth",
    "PluginCatalog",
    "PluginSpec",
    "TokenBackend",
    "Tokens",
    "TokenStore",
    "clear_cache",
    "get_registry",
    "load_catalog",
    "pkce_pair",
]
