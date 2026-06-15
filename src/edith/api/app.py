from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

from edith.agent.orchestrator import AssistantOrchestrator
from edith.core.config import Settings


class CommandRequest(BaseModel):
    text: str


class CommandResponse(BaseModel):
    message: str
    plan: list[str]
    actions: list[str]
    requires_approval: bool


def create_app(settings: Settings | None = None) -> FastAPI:
    resolved_settings = settings or Settings()
    orchestrator = AssistantOrchestrator(resolved_settings)
    api = FastAPI(title="EDITH", version="0.1.0")

    @api.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "assistant": resolved_settings.assistant_name}

    @api.post("/command", response_model=CommandResponse)
    def command(request: CommandRequest) -> CommandResponse:
        result = orchestrator.handle_text(request.text)
        return CommandResponse(
            message=result.message,
            plan=result.plan,
            actions=result.actions,
            requires_approval=result.requires_approval,
        )

    return api

