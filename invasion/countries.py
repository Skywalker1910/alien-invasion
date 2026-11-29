"""Country list for the leaderboard (ISO 3166-1 codes + names).

Read from assets/flags/countries.json, which tools/fetch_flags.py wrote
next to the bundled flag images.
"""
import json
import os

from .paths import ASSET_DIR

PATH = os.path.join(ASSET_DIR, "flags", "countries.json")


def load_countries():
    try:
        with open(PATH, encoding="utf-8") as f:
            return [{"code": c["code"], "name": c["name"]} for c in json.load(f)]
    except (OSError, ValueError, KeyError):
        return []


def flag_path(code):
    return os.path.join(ASSET_DIR, "flags", f"{code}.png")
