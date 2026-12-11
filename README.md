# Week 8 - Day 1: AI Agents + Capstone

This project implements the two tasks in the supplied Week 8 Day 1 handout.

## Requirements
- Python 3.10+
- No third-party packages required

## Run
From this folder:

```powershell
python -m src.task1_agent_vs_chat
python -m src.task2_tool_registry
python -m pytest -q
```

If pytest is not installed:

```powershell
python -m pip install pytest
```

## Project structure
- `src/task1_agent_vs_chat.py` — chat app vs agent comparison, business examples, ReAct trace, required tools, and four-line risk explanation.
- `src/task2_tool_registry.py` — mock tools, safe arithmetic parser, tool registry, validation, JSON schemas, stop conditions, and direct tool demonstrations.
- `tests/` — unit tests for tool behavior and validation.

All tools use mock data. `draft_email` creates a mock draft only; it does not send email.
