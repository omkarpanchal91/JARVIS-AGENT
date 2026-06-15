from __future__ import annotations

import shutil
import subprocess

import typer
import uvicorn
from rich.console import Console

from edith.agent.orchestrator import AssistantOrchestrator
from edith.api.app import create_app
from edith.core.config import Settings
from edith.core.paths import find_ollama_executable

app = typer.Typer(help="EDITH local AI assistant.")
console = Console()


@app.command()
def api(host: str = "127.0.0.1", port: int = 8787) -> None:
    """Run the EDITH FastAPI service."""
    settings = Settings()
    uvicorn.run(create_app(settings), host=host, port=port)


@app.command()
def chat() -> None:
    """Start a local text command loop."""
    settings = Settings()
    assistant = AssistantOrchestrator(settings)
    console.print(f"[bold]{settings.assistant_name} online.[/bold] Type 'exit' to stop.")
    while True:
        command = typer.prompt("You")
        if command.strip().lower() in {"exit", "quit"}:
            console.print("Session closed.")
            return
        response = assistant.handle_text(command)
        console.print(f"[cyan]{settings.assistant_name}[/cyan]: {response.message}")


@app.command()
def doctor() -> None:
    """Check required local dependencies."""
    ollama_path = find_ollama_executable()
    checks = {
        "python": shutil.which("python") or shutil.which("py"),
        "ollama": ollama_path,
    }
    for name, path in checks.items():
        status = "[green]OK[/green]" if path else "[red]Missing[/red]"
        console.print(f"{name}: {status} {path or ''}")

    if ollama_path:
        result = subprocess.run(
            [ollama_path, "list"],
            capture_output=True,
            text=True,
            check=False,
        )
        console.print(result.stdout.strip() or result.stderr.strip())


if __name__ == "__main__":
    app()
