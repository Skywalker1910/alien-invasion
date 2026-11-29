## Download and play

No Python needed. Download the file for your system from **Assets** below:

| System | File | How to run |
| --- | --- | --- |
| Windows (64-bit) | `AlienInvasion-{{VERSION}}-windows-x64.zip` | Unzip, then double-click `AlienInvasion.exe`. If SmartScreen warns about an unrecognized app, choose **More info → Run anyway**. |
| macOS (Apple silicon) | `AlienInvasion-{{VERSION}}-macos-arm64.zip` | Unzip and move `AlienInvasion.app` to Applications. The first time, right-click it and choose **Open**: the app isn't notarized. |
| Linux (x64) | `AlienInvasion-{{VERSION}}-linux-x64.tar.gz` | `tar xzf AlienInvasion-*.tar.gz && ./AlienInvasion` |

### With Python (3.10+)

```
pip install https://github.com/{{REPO}}/releases/download/v{{VERSION}}/alien_invasion-{{VERSION}}-py3-none-any.whl
alien-invasion
```

Scores and settings are saved per user: `%APPDATA%\AlienInvasion` on Windows, `~/Library/Application Support/AlienInvasion` on macOS, `~/.local/share/alien-invasion` on Linux.
