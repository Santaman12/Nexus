"""Freeze the persistent product identity values used by existing installs."""

from __future__ import annotations

import importlib
import os

import pytest

import nexus.core.branding as branding

_CURRENT_IDENTITY = {
    "PRODUCT_NAME": "Personal Nexus",
    "PRODUCT_COMPACT_NAME": "PersonalNexus",
    "PRODUCT_SLUG": "personal-nexus",
    "CONFIG_FILE_NAME": "nexus.toml",
    "KEYRING_SERVICE_NAME": "personal-nexus",
    "CONTROL_KEY_PREFIX": "jctl_",
    "SESSION_COOKIE_NAME": "nexus_session",
    "MANAGED_INSTALL_MARKER": ".nexus-managed-install",
    "DEFAULT_INSTALL_DIR_NAME": ".personal-nexus",
    "WINDOWS_USER_DATA_DIR_NAME": "Nexus",
    "FALLBACK_USER_DATA_DIR_NAME": ".nexus",
    "DESKTOP_OUTPUT_MIRROR_DIR_NAME": "Nexus-Output",
    "WINDOWS_MUTEX_NAME": r"Global\PersonalNexus_v1",
    "WINDOWS_APP_USER_MODEL_ID": "PersonalJarvis.PersonalJarvis",
    "WINDOWS_UNINSTALL_REGISTRY_SUBKEY": (
        r"Software\Microsoft\Windows\CurrentVersion\Uninstall\PersonalNexus"
    ),
    "WINDOWS_AUTOSTART_TASK_NAME": "Personal Nexus Autostart",
    "WINDOWS_SHORTCUT_FILE_NAME": "Personal Nexus.lnk",
    "WINDOWS_AUTOSTART_DESCRIPTION": "Personal Nexus (Autostart)",
    "WINDOWS_BRANDED_LAUNCHER_FILE_NAME": "PersonalJarvis.exe",
    "WINDOWS_BRANDED_LAUNCHER_DIR_NAME": "PersonalNexus",
    "WINDOWS_BRANDED_LAUNCH_ENV_VAR": "NEXUS_BRANDED_LAUNCH",
    "MACOS_APP_NAME": "Personal Nexus",
    "MACOS_APP_DIR_NAME": "Personal Nexus.app",
    "MACOS_EXECUTABLE_NAME": "PersonalNexus",
    "MACOS_BUNDLE_ID": "com.personal-nexus.desktop",
    "MACOS_DMG_BUNDLE_ID": "ai.personaljarvis.desktop",
    "MACOS_AUTOSTART_LABEL": "com.personal-nexus.autostart",
    "LINUX_APP_NAME": "Personal Nexus",
    "LINUX_DESKTOP_ENTRY_FILE_NAME": "personal-nexus.desktop",
    "LINUX_WM_CLASS": "personal-nexus",
    "DEFAULT_OFFICIAL_REPO_SLUG": "PersonalJarvis/PersonalJarvis",
    "OFFICIAL_REPO_SLUG_ENV_VAR": "NEXUS_OFFICIAL_REPO_SLUG",
    "OFFICIAL_REPO_SLUG": "PersonalJarvis/PersonalJarvis",
    "OFFICIAL_REPO_URL": "https://github.com/PersonalJarvis/PersonalNexus",
    "OFFICIAL_REPO_GIT_URL": "https://github.com/PersonalJarvis/PersonalJarvis.git",
    "OFFICIAL_RELEASES_LATEST_API_URL": (
        "https://api.github.com/repos/PersonalJarvis/PersonalJarvis/releases/latest"
    ),
    "UPDATER_USER_AGENT": "PersonalNexus-Updater",
}


def test_default_exported_identity_values_are_frozen() -> None:
    previous = os.environ.pop(branding.OFFICIAL_REPO_SLUG_ENV_VAR, None)
    try:
        module = importlib.reload(branding)
        actual = {name: getattr(module, name) for name in _CURRENT_IDENTITY}
        assert actual == _CURRENT_IDENTITY
    finally:
        if previous is not None:
            os.environ[branding.OFFICIAL_REPO_SLUG_ENV_VAR] = previous
        importlib.reload(branding)


def test_official_repo_slug_override_is_exact() -> None:
    assert (
        branding.resolve_official_repo_slug(
            {"NEXUS_OFFICIAL_REPO_SLUG": "RenamedOrg/RenamedRepo"}
        )
        == "RenamedOrg/RenamedRepo"
    )


@pytest.mark.parametrize(
    "value",
    [
        "owner",
        "owner/repo/extra",
        "/repo",
        "owner/",
        "owner/repo evil",
        " owner/repo",
        "owner/repo ",
    ],
)
def test_official_repo_slug_override_rejects_non_exact_values(value: str) -> None:
    with pytest.raises(ValueError, match="exact owner/repository slug"):
        branding.resolve_official_repo_slug({"NEXUS_OFFICIAL_REPO_SLUG": value})
