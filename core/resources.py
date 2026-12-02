from __future__ import annotations
import os
import sys


def resource_path(relative_path: str) -> str:
    """Resolve a project-relative path for both source runs and PyInstaller bundles."""
    base_path = getattr(
        sys,
        "_MEIPASS",
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    )
    parts = [part for part in relative_path.replace("\\", "/").split("/") if part]
    return os.path.join(base_path, *parts)
