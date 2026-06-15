# EDITH Architecture

## Runtime Flow

```text
Input
  -> voice.stt.SpeechToText
  -> agent.orchestrator.AssistantOrchestrator
  -> agent.planner.Planner
  -> llm.ollama.OllamaClient
  -> tools.executor.ToolExecutor
  -> memory.sqlite_store.SQLiteMemoryStore
  -> voice.tts.TextToSpeech
```

## Local-First Design

EDITH is designed to keep user commands, memories, logs, and generated project state local by
default. Ollama is the default model runtime. External network access should be added per tool
only when the user enables it.

## Next Build Milestones

1. Add Whisper microphone capture and transcription.
2. Add pyttsx3 local speech output.
3. Convert the planner to a LangGraph state graph.
4. Add concrete project generators for React, Python, Java, AI/ML, and full-stack projects.
5. Add Playwright browser sessions with allowlisted actions.
6. Add ChromaDB semantic memory alongside SQLite event memory.

