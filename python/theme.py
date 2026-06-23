"""
Theme helpers for tools that manage, merge or deliver theme values in Python.

This module mirrors the frontend theme idea:
- Tools have a complete default theme.
- Project/customer values may override defaults.
- Host/user/runtime values may override project values.
- Components or clients should consume the merged effective theme only.
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any, TypedDict


class ThemeColors(TypedDict, total=False):
    primary: str
    secondary: str
    accent: str

    background: str
    surface: str
    surfaceMuted: str
    surfaceElevated: str

    text: str
    textMuted: str
    textInverted: str

    border: str
    borderStrong: str

    success: str
    warning: str
    error: str
    info: str
    neutral: str


class ToolTheme(TypedDict, total=False):
    mode: str
    colors: ThemeColors
    density: str


DEFAULT_LIGHT_THEME: ToolTheme = {
    "mode": "light",
    "colors": {
        "primary": "#1775d1",
        "secondary": "#607089",
        "accent": "#1597e5",
        "background": "#eef5fb",
        "surface": "#ffffff",
        "surfaceMuted": "#f6fafe",
        "surfaceElevated": "#ffffff",
        "text": "#172033",
        "textMuted": "#607089",
        "textInverted": "#ffffff",
        "border": "#8297b2",
        "borderStrong": "#69819e",
        "success": "#16a34a",
        "warning": "#f59e0b",
        "error": "#ef4444",
        "info": "#1597e5",
        "neutral": "#94a3b8",
    },
    "density": "compact",
}


DEFAULT_DARK_THEME: ToolTheme = {
    "mode": "dark",
    "colors": {
        "primary": "#60a5fa",
        "secondary": "#94a3b8",
        "accent": "#38bdf8",
        "background": "#0f172a",
        "surface": "#1e293b",
        "surfaceMuted": "#334155",
        "surfaceElevated": "#273449",
        "text": "#f8fafc",
        "textMuted": "#cbd5e1",
        "textInverted": "#0f172a",
        "border": "#64748b",
        "borderStrong": "#94a3b8",
        "success": "#22c55e",
        "warning": "#f59e0b",
        "error": "#f87171",
        "info": "#38bdf8",
        "neutral": "#94a3b8",
    },
    "density": "compact",
}


def deep_merge(base: dict[str, Any], override: dict[str, Any] | None) -> dict[str, Any]:
    """Return a deep merge without mutating the input dictionaries."""
    result = deepcopy(base)

    if not override:
        return result

    for key, value in override.items():
        if value is None:
            continue

        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = deepcopy(value)

    return result


def merge_theme(
    default_theme: ToolTheme,
    project_theme: ToolTheme | None = None,
    host_theme: ToolTheme | None = None,
) -> ToolTheme:
    """
    Merge themes by priority.

    Priority:
    1. host_theme
    2. project_theme
    3. default_theme
    """
    merged = deep_merge(default_theme, project_theme)
    merged = deep_merge(merged, host_theme)
    return merged  # type: ignore[return-value]


def get_default_theme(mode: str = "light") -> ToolTheme:
    """Return the default theme for a mode."""
    if mode == "dark":
        return deepcopy(DEFAULT_DARK_THEME)

    return deepcopy(DEFAULT_LIGHT_THEME)
