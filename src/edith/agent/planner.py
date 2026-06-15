from __future__ import annotations

from edith.core.security import ActionPolicy


class Planner:
    def create_plan(self, request: str, policy: ActionPolicy) -> list[str]:
        plan = [
            "Understand the request and identify the intended outcome.",
            f"Apply security policy: {policy.level}.",
        ]
        if policy.requires_approval:
            plan.append("Request explicit approval before execution.")
        else:
            plan.append("Execute permitted local actions.")
            plan.append("Verify the result and report completion.")
        return plan

