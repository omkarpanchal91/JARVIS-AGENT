from __future__ import annotations

from pathlib import Path


class FileSystemTools:
    def __init__(self, root: Path | None = None) -> None:
        self.root = root or Path.cwd()

    def describe_workspace(self) -> str:
        files = [path.name for path in self.root.iterdir()]
        if not files:
            return "Workspace is empty."
        return "Workspace contains: " + ", ".join(sorted(files))

