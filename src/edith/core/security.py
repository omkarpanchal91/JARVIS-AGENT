from __future__ import annotations

from enum import StrEnum
from pydantic import BaseModel


class PermissionLevel(StrEnum):
    SAFE = "SAFE"
    NORMAL = "NORMAL"
    HIGH_RISK = "HIGH_RISK"


class ApprovalDecision(StrEnum):
    APPROVED = "APPROVED"
    CANCELLED = "CANCELLED"
    NOT_REQUIRED = "NOT_REQUIRED"


class ActionPolicy(BaseModel):
    name: str
    level: PermissionLevel
    reason: str

    @property
    def requires_approval(self) -> bool:
        return self.level == PermissionLevel.HIGH_RISK


HIGH_RISK_KEYWORDS = {
    "delete",
    "remove",
    "shutdown",
    "restart",
    "registry",
    "password",
    "email",
    "send",
    "payment",
    "transfer",
    "remote access",
}


def classify_intent(text: str) -> ActionPolicy:
    lowered = text.lower()
    if any(keyword in lowered for keyword in HIGH_RISK_KEYWORDS):
        return ActionPolicy(
            name="high_risk_intent",
            level=PermissionLevel.HIGH_RISK,
            reason="The request may alter files, accounts, system state, or external services.",
        )
    if any(keyword in lowered for keyword in {"create", "edit", "run", "install", "generate"}):
        return ActionPolicy(
            name="normal_intent",
            level=PermissionLevel.NORMAL,
            reason="The request may create or modify local project state.",
        )
    return ActionPolicy(
        name="safe_intent",
        level=PermissionLevel.SAFE,
        reason="The request appears limited to reading, searching, or opening local resources.",
    )


def parse_approval(text: str) -> ApprovalDecision:
    return ApprovalDecision.APPROVED if text.strip() == "APPROVE" else ApprovalDecision.CANCELLED

