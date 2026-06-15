from __future__ import annotations

import subprocess


def open_application(command: list[str]) -> subprocess.Popen[str]:
    return subprocess.Popen(command, text=True)

