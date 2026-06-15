# EDITH

EDITH is a Windows-first, local AI assistant designed to run with Ollama and Qwen3.

Current status: project foundation. The first version includes a FastAPI service, CLI loop,
Ollama chat client, agent planner, security-aware tool executor, SQLite memory, and voice I/O
interfaces ready for Whisper and TTS integration.

## Core Flow

```text
Voice Input -> Whisper -> Qwen3 -> Agent Planner -> Tool Executor -> Memory -> Voice Output
```

## Requirements

- Windows 10/11
- Python 3.12+
- Ollama
- Ollama model: `qwen3:14b`
- Optional fallback model: `qwen3:8b`

## Setup

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -e ".[dev,voice,browser,vector]"
playwright install chromium
ollama pull qwen3:14b
ollama pull qwen3:8b
```

## Run

Start the API:

```powershell
edith api
```

Start the text command loop:

```powershell
edith chat
```

Run diagnostics:

```powershell
edith doctor
```

## Security Model

EDITH classifies actions into three permission levels:

- `SAFE`: read/search/open style actions.
- `NORMAL`: create/edit/run local development actions.
- `HIGH_RISK`: deletion, system changes, emails, remote access, financial actions.

High-risk actions are never executed automatically. They require the exact approval phrase:

```text
APPROVE
```

Anything else is treated as cancellation.

## Project Layout

```text
src/edith/
  agent/       Planner, prompts, orchestration
  api/         FastAPI app
  core/        Config, logging, security policy
  llm/         Ollama client
  memory/      SQLite-backed memory
  tools/       File, app, browser, developer tool boundaries
  voice/       STT/TTS interfaces
```

