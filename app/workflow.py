import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path
from typing import Dict, List, Any

from app.llm import LLMClient


class AutonomousCodingWorkflow:
    """A simple multi-agent inspired workflow for code generation and validation."""

    def __init__(self, provider: str | None = None) -> None:
        self.llm = LLMClient(provider=provider)

    def run(self, prompt: str, mode: str = "actual") -> Dict[str, Any]:
        requirement = self._parse_requirement(prompt)
        generated = self.llm.generate(requirement)
        code = generated.get("code", "")
        tests = generated.get("tests", [])
        summary = generated.get("summary", "No summary provided")

        validated = self._validate_code(code, tests)
        if not validated["passed"]:
            debugged = self._debug_code(code, validated["output"])
            code = debugged["code"]
            validated = self._validate_code(code, tests)

        if mode == "test":
            status = "tested" if validated["passed"] else "test-failed"
        else:
            status = "executed" if validated["passed"] else "mocked"

        return {
            "status": status,
            "mode": mode,
            "summary": summary,
            "code": code,
            "tests": tests,
            "validation": validated,
        }

    def _parse_requirement(self, prompt: str) -> str:
        return (
            "You are an autonomous software engineer. Return JSON with keys: "
            "summary, code, tests. The user request is: " + prompt
        )

    def _validate_code(self, code: str, tests: List[str]) -> Dict[str, Any]:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            file_path = tmp_path / "generated.py"
            file_path.write_text(code, encoding="utf-8")

            test_file = tmp_path / "test_generated.py"
            test_content = "import generated\n\n"
            for idx, test in enumerate(tests, start=1):
                normalized_test = test.replace("generated_function", "generated.generated_function")
                test_content += f"def test_generated_{idx}():\n"
                test_content += f"    {normalized_test}\n"
            test_file.write_text(test_content, encoding="utf-8")

            try:
                result = subprocess.run(
                    [sys.executable, "-m", "pytest", "-q"],
                    cwd=tmp_path,
                    capture_output=True,
                    text=True,
                    timeout=30,
                )
                return {
                    "passed": result.returncode == 0,
                    "output": result.stdout + result.stderr,
                    "tmpdir": str(tmp_path),
                }
            except subprocess.TimeoutExpired as exc:
                return {
                    "passed": False,
                    "output": f"Timed out: {exc}",
                    "tmpdir": str(tmp_path),
                }

    def _debug_code(self, code: str, output: str) -> Dict[str, Any]:
        fixed_code = code
        if "NameError" in output:
            fixed_code = re.sub(r"def\s+\w+\(", "def generated_function(", code)
        if "SyntaxError" in output:
            fixed_code = textwrap.dedent(code)
        return {"code": fixed_code}


if __name__ == "__main__":
    workflow = AutonomousCodingWorkflow()
    prompt = sys.argv[1] if len(sys.argv) > 1 else "Create a simple function that returns 42"
    print(workflow.run(prompt))
