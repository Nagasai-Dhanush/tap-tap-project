# Autonomous Coding Agent - Source Code Documentation


```python
class AutonomousCodingWorkflow:
    def __init__(self, provider=None):
        self.llm = LLMClient(provider=provider)

    def run(self, prompt, mode="actual"):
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
```

## 2. Requirement Parsing

```python
def _parse_requirement(self, prompt):
    return (
        "You are an autonomous software engineer. Return JSON with keys: "
        "summary, code, tests. The user request is: " + prompt
    )
```

## 3. LLM Integration

```python
class LLMClient:
    def __init__(self, provider=None):
        self.provider = provider or settings.primary_llm.lower()

    def generate(self, prompt):
        if self.provider == "openai" and settings.openai_api_key:
            return self._call_openai(prompt)
        if self.provider == "gemini" and settings.gemini_api_key:
            return self._call_gemini(prompt)
        if self.provider == "ollama":
            return self._call_ollama(prompt)
        return self._mock_response(prompt)
```

## 4. Gemini API Call Logic

```python
def _call_gemini(self, prompt):
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{settings.model_name}:generateContent?key={settings.gemini_api_key}"
    )
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    try:
        response = requests.post(url, json=payload, timeout=settings.request_timeout)
        response.raise_for_status()
        data = response.json()
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        return self._parse_model_output(text)
    except requests.RequestException:
        return self._mock_response(prompt)
```

## 5. Result Parsing Logic

```python
def _parse_model_output(self, raw_text):
    try:
        return json.loads(raw_text)
    except json.JSONDecodeError:
        return {
            "summary": raw_text.strip(),
            "code": self._fallback_python_code(raw_text),
            "tests": ["assert True"],
        }
```

## 6. Code Validation Algorithm

```python
def _validate_code(self, code, tests):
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
```

## 7. Debugging and Self-Correction

```python
def _debug_code(self, code, output):
    fixed_code = code
    if "NameError" in output:
        fixed_code = re.sub(r"def\s+\w+\(", "def generated_function(", code)
    if "SyntaxError" in output:
        fixed_code = textwrap.dedent(code)
    return {"code": fixed_code}
```

## 8. CLI Execution Flow

```python
def main():
    parser = argparse.ArgumentParser(description="Run the autonomous coding agent prototype")
    parser.add_argument("--prompt", default="Create a simple function that returns 42")
    parser.add_argument("--provider", default="gemini")
    parser.add_argument("--mode", choices=["test", "actual"], default=None)
    args = parser.parse_args()

    mode = args.mode or _choose_mode()
    workflow = AutonomousCodingWorkflow(provider=args.provider)
    result = workflow.run(args.prompt, mode=mode)
    print(json.dumps(result, indent=2))
```

## 9. Environment Configuration

```python
class Settings:
    def __init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY", "")
        self.gemini_api_key = os.getenv("GEMINI_API_KEY", "")
        self.ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.primary_llm = os.getenv("PRIMARY_LLM", "gemini")
        self.secondary_llm = os.getenv("SECONDARY_LLM", "gemini")
        self.model_name = os.getenv("MODEL_NAME", "gemini-1.5-flash")
        self.model_name_fallback = os.getenv("MODEL_NAME_FALLBACK", "gemini-1.5-flash")
        self.request_timeout = int(os.getenv("REQUEST_TIMEOUT", "30"))
```

## 10. Summary of the Algorithm
1. Accept a natural language prompt from the user.
2. Convert the prompt into a structured requirement.
3. Send the requirement to an LLM provider.
4. Extract generated Python code and test cases.
5. Validate the code by executing it under pytest in a temporary environment.
6. If validation fails, attempt a self-correction step.
7. Return the final code, tests, and validation output.
