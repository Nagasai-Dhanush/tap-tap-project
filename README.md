# Autonomous Coding Agent

This project is a lightweight, presentable Python prototype for an autonomous coding agent.
It demonstrates a multi-agent workflow with:
- requirement parsing
- code generation
- test execution
- debugging and correction

## Features
- Environment-based LLM configuration
- Support for OpenAI, Gemini, and local Ollama endpoints
- Simple CLI workflow for generating and validating code
- Extensible architecture for future integration into CI/CD

## Quick start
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

## Notes
- The project is intentionally simple and educational, not a production-ready autonomous agent.
