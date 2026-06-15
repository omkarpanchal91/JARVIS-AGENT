from __future__ import annotations

from edith.core.security import PermissionLevel
from edith.tools.filesystem import FileSystemTools


class ToolExecutor:
    def __init__(self) -> None:
        self.filesystem = FileSystemTools()

    def execute(self, request: str, level: PermissionLevel) -> list[str]:
        if level == PermissionLevel.SAFE and "search" in request.lower():
            return [self.filesystem.describe_workspace()]
        if level == PermissionLevel.NORMAL and "project" in request.lower():
            return ["Project request noted; project generators will be attached next."]
        return []

    def execute_approved_high_risk(self, request: str) -> list[str]:
        return [
            "High-risk execution gate reached.",
            f"Manual tool implementation required before performing: {request}",
        ]
