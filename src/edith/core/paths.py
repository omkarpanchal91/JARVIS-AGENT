from __future__ import annotations

import os
import shutil
from pathlib import Path


def find_ollama_executable() -> str | None:
    path_result = shutil.which("ollama")
    if path_result:
        return path_result

    local_app_data = os.environ.get("LOCALAPPDATA")
    if not local_app_data:
        return None

    default_path = Path(local_app_data) / "Programs" / "Ollama" / "ollama.exe"
    return str(default_path) if default_path.exists() else None

