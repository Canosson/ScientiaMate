# ScientiaMate

An AI-powered academic research assistant that takes a topic and produces a structured study report: summary, key takeaways, notable authors, mind map, bibliography, and a 4-week learning plan.

## Requirements

- [Ollama](https://ollama.com) running locally with `qwen2.5:14b` pulled
- A [Tavily](https://tavily.com) API key

```bash
ollama pull qwen2.5:14b
```

## Setup

```bash
uv sync
cp .env.example .env  # then fill in your keys
```

`.env` keys:
```
TAVILY_API_KEY=...
LANGSMITH_API_KEY=...   # optional, for tracing
LANGSMITH_PROJECT=...   # optional
```

## Usage

**Web UI (Streamlit)**
```bash
uv run streamlit run streamlit_app.py
```

**CLI**
```bash
uv run python main.py "transformer architectures in NLP"
```

## How it works

1. A LangChain agent (backed by `qwen2.5:14b` via Ollama) searches for papers and experts using the Tavily API.
2. The agent's output is re-processed by the same LLM with structured output to produce a validated `ScientiaMateReport`.
3. The report is rendered in the browser (Streamlit) or terminal (rich).
