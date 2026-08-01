# Autonomous Coding Agent

This repository contains a lightweight Python prototype of an autonomous coding agent. It demonstrates a simple workflow that can:
- parse a natural-language prompt
- request code and tests from an LLM
- validate the generated code using pytest
- attempt a basic self-correction step if tests fail

## Project Goals
The project is designed to be:
- easy to understand and run
- suitable for demos and academic submissions
- modular enough to extend later

## Features
- Environment-based LLM configuration
- Support for OpenAI, Gemini, and local Ollama endpoints
- Simple CLI workflow for generating and validating code
- Optional FastAPI endpoint for HTTP-based execution
- Test and actual run modes for demonstration purposes

## Project Files
- [main.py](main.py) — CLI entry point
- [app/workflow.py](app/workflow.py) — main workflow logic
- [app/llm.py](app/llm.py) — LLM provider integration
- [app/config.py](app/config.py) — environment configuration
- [app/api.py](app/api.py) — FastAPI API wrapper
- [tests/test_workflow.py](tests/test_workflow.py) — verification tests
- [SOURCE_CODE.md](SOURCE_CODE.md) — source-code explanation for submission
- [PROJECT_REPORT.md](PROJECT_REPORT.md) — detailed project report

## Quick Start
1. Create a virtual environment:
   python -m venv .venv
2. Activate it:
   .venv\Scripts\activate
3. Install dependencies:
   pip install -r requirements.txt
4. Copy the sample environment file:
   copy .env.example .env
5. Fill in your API keys in .env if you want to use hosted models.
6. Run the app:
   python main.py --prompt "Build a calculator"

## Example Commands
- Test mode:
  python main.py --prompt "Build a calculator" --mode test
- Actual mode:
  python main.py --prompt "Build a calculator" --mode actual

## Notes
- This project is intentionally simple and educational, not a production-ready autonomous agent.
- Real LLM execution depends on valid API credentials and network access.
