# AutoGen Starter

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![AutoGen](https://img.shields.io/badge/AutoGen-AgentChat-20A67A)](https://microsoft.github.io/autogen/)
[![Nebius](https://img.shields.io/badge/Nebius-Token%20Factory-14B8A6)](https://docs.tokenfactory.nebius.com/)
[![Live Site](https://img.shields.io/badge/Live%20Site-GitHub%20Pages-111827)](https://tirth1263.github.io/autogen-starter/)

A minimal, practical starter for building AI agents with Microsoft AutoGen. It creates a single `AssistantAgent`, gives it a real Python tool, streams the response to your terminal, and runs through Nebius Token Factory using AutoGen's OpenAI-compatible chat completion client.

This project is intentionally small: one agent, one tool, one clean entry point. It is a good base when you want to understand how tool calling, streaming, environment configuration, and OpenAI-compatible model providers fit together before growing into a larger multi-agent workflow.

## What You Get

- `AssistantAgent` from `autogen-agentchat`
- A custom Python tool named `get_current_time`
- Automatic tool calling when the user asks for the current time
- `reflect_on_tool_use=True` so the assistant summarizes tool results naturally
- Streaming output rendered with AutoGen's `Console`
- Nebius Token Factory wired through `OpenAIChatCompletionClient`
- A static GitHub Pages website in `docs/`
- A tiny test suite that checks the local tool without calling the model API

## How It Works

The model receives the user task and the schema for `get_current_time`. When the user asks something like "What time is it right now?", AutoGen lets the model request the tool call, executes the Python function, then asks the model to reflect on the tool result and produce a readable final answer.

```text
User prompt
   -> AssistantAgent
   -> Nebius Token Factory model
   -> get_current_time tool call
   -> reflected final answer
   -> streamed Console output
```

## Installation

```bash
git clone https://github.com/tirth1263/autogen-starter.git
cd autogen-starter

python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# macOS or Linux
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
# or: uv sync
```

Create `.env`:

```bash
cp .env.example .env
# set NEBIUS_API_KEY
```

On Windows PowerShell, use:

```powershell
Copy-Item .env.example .env
```

## Configuration

Add your Nebius API key to `.env`:

```env
NEBIUS_API_KEY=your_nebius_api_key_here
NEBIUS_BASE_URL=https://api.tokenfactory.nebius.com/v1/
NEBIUS_MODEL=Qwen/Qwen3-30B-A3B
```

`NEBIUS_BASE_URL` points at the Nebius Token Factory OpenAI-compatible API. The starter uses `Qwen/Qwen3-30B-A3B` by default, but you can swap `NEBIUS_MODEL` for another model available to your Nebius account.

## Usage

Run the app:

```bash
python main.py
```

Or pass a prompt directly:

```bash
python main.py "What time is it right now in Asia/Kolkata?"
```

Example queries:

- "What time is it right now?" triggers the `get_current_time` tool.
- "Write a haiku about distributed systems."
- "Explain multi-agent orchestration in one paragraph."

## Project Structure

```text
autogen-starter/
├── main.py
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
├── .env.example
├── tests/
│   └── test_time_tool.py
└── docs/
    ├── index.html
    ├── styles.css
    ├── script.js
    └── assets/
        └── hero.png
```

## Test Locally

The tests only validate local behavior and do not call Nebius:

```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest
```

## Live Website

The project website is published with GitHub Pages:

[https://tirth1263.github.io/autogen-starter/](https://tirth1263.github.io/autogen-starter/)

## References

- [Microsoft AutoGen documentation](https://microsoft.github.io/autogen/)
- [AutoGen AgentChat AssistantAgent guide](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/agents.html)
- [Nebius Token Factory documentation](https://docs.tokenfactory.nebius.com/)
- [Nebius OpenAI-compatible API quickstart](https://docs.tokenfactory.nebius.com/quickstart)
