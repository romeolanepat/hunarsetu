"""Paths and configuration. resource_path() works both in dev and inside a PyInstaller build."""
import json
import os
import sys


def resource_path(relative):
    """Absolute path to a bundled read-only file (static/, data/)."""
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative)


def app_dir():
    """Folder next to the executable (frozen) or next to this file (dev)."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def writable_dir():
    """Where hunarsetu.db lives: next to the app if writable, else %LOCALAPPDATA%\\HunarSetu."""
    folder = app_dir()
    if os.access(folder, os.W_OK):
        return folder
    fallback = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "HunarSetu")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def load_config():
    """Read config.json next to the app. Missing file means defaults (keyword mode)."""
    path = os.path.join(app_dir(), "config.json")
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}
