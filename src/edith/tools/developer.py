from __future__ import annotations

from pathlib import Path


class DeveloperTools:
    def create_project_folder(self, path: Path) -> str:
        path.mkdir(parents=True, exist_ok=True)
        return f"Created project folder: {path}"

