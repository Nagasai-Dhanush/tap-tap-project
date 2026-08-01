# Project Report

## 1. Project Overview
This repository contains a lightweight Python prototype of an autonomous coding agent. The application accepts a natural-language prompt, asks an LLM for Python code and tests, runs the generated tests in a temporary environment, and attempts a simple self-correction loop if validation fails.

The project is intended as a compact, educational, and presentation-friendly implementation rather than a production-ready autonomous software engineer.

## 2. Objectives
The main goals of the project are to:
- demonstrate a simple autonomous workflow for code generation
- support both test-mode and actual-run mode
- integrate with multiple LLM providers
- provide a clean CLI interface for user interaction
- produce structured output that can be shown in demos or submissions

## 3. Architecture Summary
The implementation is organized into a small modular structure:

- main.py
  - CLI entry point for user interaction
- app/workflow.py
  - orchestrates prompt parsing, code generation, validation, and debugging
- app/llm.py
  - handles requests to OpenAI, Gemini, or Ollama
- app/config.py
  - loads environment configuration from .env
- app/api.py
  - exposes a simple FastAPI endpoint for HTTP access
- tests/test_workflow.py
  - verifies the workflow returns a valid result

## 4. Workflow Logic
The application follows this flow:
1. The user provides a task prompt.
2. The prompt is transformed into a structured requirement.
3. The LLM is called to generate Python code and test cases.
4. The generated code is executed under pytest in a temporary directory.
5. If the tests fail, the agent performs a basic debugging pass.
6. The final result is returned as structured JSON.

## 5. Key Features
- Environment-based configuration using .env
- Support for Gemini, OpenAI, and Ollama providers
- Test run and actual run modes
- Basic validation and correction cycle
- Simple API support via FastAPI
- Easy setup for local demo and academic submission

## 6. Technical Stack
- Python 3
- FastAPI
- Pydantic
- python-dotenv
- requests
- pytest

## 7. Usage Modes
- Test mode: runs the workflow in a safe validation path
- Actual mode: attempts a live execution flow with the configured provider

## 8. Validation Approach
The project validates generated code by writing it to a temporary Python file and running pytest against generated test cases. This allows the workflow to verify that the produced code is at least syntactically valid and operational for simple demonstrations.

## 9. Limitations
Because this is a prototype, the following limitations apply:
- it is not a full autonomous software engineering system
- correction logic is intentionally simple
- actual LLM execution depends on valid API credentials and network access
- generated code is best suited for lightweight demos and educational use

## 10. Future Improvements
Potential extensions include:
- better prompt-to-code parsing and structure extraction
- stronger debugging and retry logic
- support for repository-aware code generation
- integration with CI/CD and real project scaffolding
- richer reporting and logging
