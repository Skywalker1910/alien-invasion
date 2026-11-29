"""Builds a standalone executable of the game for this platform (no Python
needed to play), then packs it into one archive for a GitHub Release.

    pip install pyinstaller
    python tools/build_exe.py            # -> dist/AlienInvasion-<version>-<os>-<arch>.<zip|tar.gz>

PyInstaller can't cross-compile, so the release workflow runs this once on
Windows, macOS and Linux. Output per platform:
  * Windows: AlienInvasion.exe (one file), zipped
  * macOS:   AlienInvasion.app, zipped with ditto so the bundle survives
  * Linux:   AlienInvasion (one file), in a tar.gz that keeps the exec bit
"""
import os
import platform
import shutil
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from invasion import __version__  # noqa: E402

NAME = "AlienInvasion"
DIST = ROOT / "dist"
WORK = ROOT / "build" / "pyinstaller"


def platform_tag():
    system = {"win32": "windows", "darwin": "macos"}.get(sys.platform, "linux")
    machine = platform.machine().lower()
    arch = {"amd64": "x64", "x86_64": "x64", "aarch64": "arm64"}.get(machine, machine)
    return f"{system}-{arch}"


def build():
    if WORK.exists():
        shutil.rmtree(WORK)
    app_dir = WORK / "app"
    cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--windowed",
           "--name", NAME,
           # Assets ship inside the package, where invasion/paths.py looks first.
           "--add-data", f"{ROOT / 'assets'}{os.pathsep}invasion/assets",
           "--distpath", str(app_dir), "--workpath", str(WORK / "work"), "--specpath", str(WORK),
           # A macOS .app must be a folder build; elsewhere one file is simplest to hand out.
           "--onedir" if sys.platform == "darwin" else "--onefile",
           str(ROOT / "alien_invasion.py")]
    if sys.platform == "darwin":
        cmd += ["--osx-bundle-identifier", "io.github.skywalker1910.alieninvasion"]
    print("Running:", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True)
    return app_dir


def package(app_dir):
    DIST.mkdir(exist_ok=True)
    base = DIST / f"{NAME}-{__version__}-{platform_tag()}"
    if sys.platform == "win32":
        out = Path(f"{base}.zip")             # not with_suffix: the version has dots
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(app_dir / f"{NAME}.exe", f"{NAME}.exe")
    elif sys.platform == "darwin":
        out = Path(f"{base}.zip")
        subprocess.run(["ditto", "-c", "-k", "--keepParent", str(app_dir / f"{NAME}.app"), str(out)],
                       check=True)
    else:
        out = Path(f"{base}.tar.gz")
        with tarfile.open(out, "w:gz") as t:
            t.add(app_dir / NAME, NAME)
    print(f"Built {out}")
    return out


def main():
    package(build())
    return 0


if __name__ == "__main__":
    sys.exit(main())
