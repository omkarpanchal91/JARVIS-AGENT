from __future__ import annotations

from pydantic import BaseModel, Field


class AssistantResult(BaseModel):
    message: str
    plan: list[str] = Field(default_factory=list)
    actions: list[str] = Field(default_factory=list)
    requires_approval: bool = False

