"""Where the game finds its assets and keeps its save data.

The same code runs from three layouts:
  * a source checkout (and the Pygbag web build): assets/ sits next to
    the invasion/ package, saves go to save/ in the checkout;
  * an installed wheel: assets are bundled inside the package as
    invasion/assets/;
  * a standalone executable (PyInstaller): same as the wheel, unpacked
    into a temporary folder.
Installed and standalone copies can't write next to their code, so they
save into the player's per-user data folder instead.
"""
import os
import sys

PACKAGE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(PACKAGE_DIR)

_BUNDLED = os.path.join(PACKAGE_DIR, "assets")
IS_BUNDLED = os.path.isdir(_BUNDLED)
ASSET_DIR = _BUNDLED if IS_BUNDLED else os.path.join(ROOT, "assets")

APP_NAME = "AlienInvasion"
SAVE_ENV = "ALIEN_INVASION_SAVE_DIR"


def user_data_dir():
    """The per-user data folder for this platform."""
    if sys.platform == "win32":
        base = os.environ.get("APPDATA") or os.path.join(os.path.expanduser("~"), "AppData", "Roaming")
        return os.path.join(base, APP_NAME)
    if sys.platform == "darwin":
        return os.path.join(os.path.expanduser("~"), "Library", "Application Support", APP_NAME)
    base = os.environ.get("XDG_DATA_HOME") or os.path.join(os.path.expanduser("~"), ".local", "share")
    return os.path.join(base, "alien-invasion")


def save_dir():
    """$ALIEN_INVASION_SAVE_DIR, else save/ in a source checkout, else the user data folder."""
    override = os.environ.get(SAVE_ENV)
    if override:
        return override
    return user_data_dir() if IS_BUNDLED else os.path.join(ROOT, "save")
