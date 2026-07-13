"""
Resource path helpers for source and PyInstaller-frozen execution.
"""

import sys
from pathlib import Path


def app_base_path() -> Path:
    """
    Return the base directory for bundled application resources.

    In a PyInstaller build, resources are unpacked under sys._MEIPASS.
    In source execution, resources live in the project root.
    """
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)

    return Path(__file__).resolve().parents[1]


def resource_path(*parts: str) -> Path:
    """Return an absolute path to a bundled/source resource."""
    return app_base_path().joinpath(*parts)
