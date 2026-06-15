from __future__ import annotations

from edith.agent.models import AssistantResult
from edith.agent.planner import Planner
from edith.agent.prompts import SYSTEM_PROMPT
from edith.core.config import Settings
from edith.core.security import ApprovalDecision, classify_intent, parse_approval
from edith.llm.ollama import OllamaClient
from edith.memory.sqlite_store import SQLiteMemoryStore
from edith.tools.executor import ToolExecutor


class AssistantOrchestrator:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.llm = OllamaClient(settings)
        self.memory = SQLiteMemoryStore(settings.database_path)
        self.planner = Planner()
        self.executor = ToolExecutor()
        self.pending_high_risk_request: str | None = None

    def handle_text(self, text: str) -> AssistantResult:
        if self.pending_high_risk_request:
            return self._handle_pending_approval(text)

        policy = classify_intent(text)
        plan = self.planner.create_plan(text, policy)
        self.memory.record("user", text)

        if policy.requires_approval:
            self.pending_high_risk_request = text
            message = (
                f"Certainly, {self.settings.user_title}. I have prepared the plan, but this "
                "request is high risk. Reply with APPROVE to proceed, or CANCEL to stop."
            )
            self.memory.record("assistant", message)
            return AssistantResult(message=message, plan=plan, requires_approval=True)

        actions = self.executor.execute(text, policy.level)
        model_message = self._compose_response(text, plan, actions)
        self.memory.record("assistant", model_message)
        return AssistantResult(message=model_message, plan=plan, actions=actions)

    def _handle_pending_approval(self, text: str) -> AssistantResult:
        decision = parse_approval(text)
        request = self.pending_high_risk_request
        self.pending_high_risk_request = None
        self.memory.record("user", text)

        if decision != ApprovalDecision.APPROVED:
            message = f"Cancelled, {self.settings.user_title}. No high-risk action was executed."
            self.memory.record("assistant", message)
            return AssistantResult(message=message)

        actions = self.executor.execute_approved_high_risk(request or "")
        message = (
            f"Approved action handled, {self.settings.user_title}. "
            f"Result: {', '.join(actions)}"
        )
        self.memory.record("assistant", message)
        return AssistantResult(message=message, actions=actions)

    def _compose_response(self, text: str, plan: list[str], actions: list[str]) -> str:
        completed_actions = actions or ["No local tool action was required."]
        prompt = (
            "/no_think\n"
            f"User request: {text}\n"
            f"Plan: {plan}\n"
            f"Completed actions: {completed_actions}\n"
            "Respond as EDITH. Be concise, useful, and direct. If this is simple "
            "conversation, answer naturally instead of discussing tool actions."
        )
        try:
            return self.llm.chat(
                [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ]
            )
        except Exception:
            if not actions:
                return (
                    f"Understood, {self.settings.user_title}. Ollama did not respond, "
                    "so I could not generate a model-backed answer."
                )
            return (
                f"Completed, {self.settings.user_title}. Actions performed: "
                f"{', '.join(actions)}."
            )
