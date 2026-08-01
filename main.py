import argparse
import json
from app.workflow import AutonomousCodingWorkflow


def _choose_mode() -> str:
    print("Choose execution mode:")
    print("1) Test run")
    print("2) Actual run")
    choice = input("Enter 1 or 2 [2]: ").strip().lower()
    if choice in {"1", "test", "t"}:
        return "test"
    return "actual"


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the autonomous coding agent prototype")
    parser.add_argument("--prompt", default="Create a simple function that returns 42", help="Natural language task")
    parser.add_argument("--provider", default="gemini", help="Optional LLM provider: openai, gemini, ollama")
    parser.add_argument("--mode", choices=["test", "actual"], default=None, help="Choose a test run or actual run")
    args = parser.parse_args()

    mode = args.mode or _choose_mode()
    workflow = AutonomousCodingWorkflow(provider=args.provider)
    result = workflow.run(args.prompt, mode=mode)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
