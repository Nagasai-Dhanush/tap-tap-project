# Appendices

## Appendix A: Detailed Setup Guide

### A.1 System Requirements
- **Python:** 3.8 or higher
- **OS:** Windows, macOS, Linux
- **Disk Space:** ~200 MB (including dependencies)
- **Network:** Required for live LLM execution

### A.2 Virtual Environment Setup

**Windows:**
```powershell
# Create virtual environment
python -m venv .venv

# Activate
.venv\Scripts\activate

# Verify activation (should show .venv in prompt)
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate
source .venv/bin/activate

# Verify activation (should show .venv in prompt)
```

### A.3 Install Dependencies
```bash
# Upgrade pip (recommended)
pip install --upgrade pip

# Install project dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

### A.4 Environment Configuration

**Step 1: Copy template**
```bash
cp .env.example .env
```

**Step 2: Edit .env with your API keys**
```
# Choose primary LLM provider
PRIMARY_LLM=gemini

# Add API keys (leave empty for providers you don't use)
GEMINI_API_KEY=your_actual_gemini_key_here
OPENAI_API_KEY=
OLLAMA_BASE_URL=http://localhost:11434

# Optional settings
MODEL_NAME=gemini-1.5-flash
REQUEST_TIMEOUT=30
```

### A.5 Verify Installation
```bash
# Run tests to verify setup
python -m pytest -v tests/

# Quick CLI test
python main.py --prompt "Hello world" --mode test
```

---

## Appendix B: Getting API Keys

### B.1 Google Gemini API Key
1. Go to https://ai.google.dev
2. Click "Get API Key" button
3. Create or select a Google Cloud project
4. Enable the Generative Language API
5. Generate an API key
6. Copy the key to `.env` as `GEMINI_API_KEY=your_key`

**Free Tier:** 60 requests/minute

### B.2 OpenAI API Key
1. Go to https://platform.openai.com/account/api-keys
2. Sign up or log in
3. Click "+ Create new secret key"
4. Copy the key to `.env` as `OPENAI_API_KEY=your_key`

**Pricing:** Pay-as-you-go (typically $0.01-0.10 per request)

### B.3 Ollama (Local Setup)
1. Download from https://ollama.ai
2. Install and start the service
3. Pull a model: `ollama pull mistral`
4. Ollama runs on `http://localhost:11434` by default
5. No API key needed (runs locally)

---

## Appendix C: Troubleshooting Guide

### C.1 Import Errors
**Problem:** `ModuleNotFoundError: No module named 'fastapi'`

**Solution:**
```bash
# Ensure venv is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### C.2 API Key Issues
**Problem:** `API authentication failed` or `Unauthorized`

**Solution:**
1. Verify API key is correct (no extra spaces)
2. Check key hasn't expired or been revoked
3. Verify PRIMARY_LLM matches available key
4. For Gemini: Ensure API is enabled in Google Cloud Console

### C.3 Network Errors
**Problem:** `Connection timeout` or `Network unreachable`

**Solution:**
1. Check internet connection
2. Verify API endpoint is accessible: `ping ai.google.dev`
3. Check firewall/proxy settings
4. Increase timeout in .env: `REQUEST_TIMEOUT=60`
5. Use mock mode for testing without network

### C.4 Pytest Not Found
**Problem:** `ModuleNotFoundError: No module named 'pytest'`

**Solution:**
```bash
pip install pytest
# Or reinstall all requirements
pip install -r requirements.txt --force-reinstall
```

### C.5 Permission Denied
**Problem:** `PermissionError: Access denied to temp directory`

**Solution (Windows):**
```powershell
# Run as administrator or check temp folder permissions
icacls $env:TEMP /grant $env:USERNAME:F
```

**Solution (macOS/Linux):**
```bash
# Check tmp permissions
ls -la /tmp
chmod 777 /tmp
```

### C.6 Invalid JSON Response
**Problem:** `JSONDecodeError` from LLM response

**Causes:**
- LLM returned non-JSON response
- API rate limit exceeded
- Provider's response format changed

**Solution:**
- Fallback mode will attempt simple regex extraction
- Check if you've hit rate limits (add delays between requests)
- Verify provider API hasn't changed
- Use mock mode for testing

### C.7 Generated Code Errors
**Problem:** Generated code fails pytest validation

**Possible Causes:**
- Unclear prompt
- LLM hallucinated incorrect logic
- Test assertions don't match code behavior

**Solution:**
- Try a more specific prompt
- Check agent correction logic
- Inspect validation output with `-v` flag
- Review generated code in output JSON

---

## Appendix D: Advanced Configuration

### D.1 Custom LLM Endpoints
Edit `app/llm.py` to add custom endpoints:
```python
def _call_custom_provider(self, prompt):
    url = "https://your-custom-api.com/generate"
    headers = {"Authorization": f"Bearer {your_token}"}
    payload = {"prompt": prompt}
    response = requests.post(url, json=payload, headers=headers)
    return self._parse_model_output(response.text)
```

### D.2 Timeout Customization
In `.env`:
```
REQUEST_TIMEOUT=60  # Increase for slower networks
```

In `app/workflow.py`:
```python
pytest_timeout = 60  # Increase for complex code
```

### D.3 Debug Logging
Add to `main.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### D.4 Batch Processing
Create `batch_runner.py`:
```python
import json
from app.workflow import AutonomousCodingWorkflow

prompts = [
    "Create a sum function",
    "Create a multiply function",
    "Create a divide function"
]

workflow = AutonomousCodingWorkflow()
results = []
for prompt in prompts:
    result = workflow.run(prompt)
    results.append(result)

with open("batch_results.json", "w") as f:
    json.dump(results, f, indent=2)
```

---

## Appendix E: Performance Tuning

### E.1 Reduce Latency
1. Use local Ollama instead of cloud APIs (zero network latency)
2. Cache frequent requests (add Redis)
3. Use smaller models (e.g., `gemini-1.5-flash` instead of `gemini-1.5-pro`)

### E.2 Reduce Costs
1. Batch process multiple prompts in one session
2. Reuse successful results
3. Use Ollama for testing/development
4. Monitor API usage via provider dashboards

### E.3 Optimize Validation
1. Lower pytest timeout for fast-failing tests
2. Reduce test complexity (fewer assertions)
3. Use parallel test execution: `pytest -n auto`

---

## Appendix F: Security Best Practices

### F.1 Credential Management
✓ **Do:**
- Store API keys in `.env` file
- Add `.env` to `.gitignore`
- Use environment-specific keys (dev/prod)
- Rotate keys regularly

✗ **Don't:**
- Commit `.env` to version control
- Embed keys in source code
- Share keys via email/chat
- Use production keys in development

### F.2 Code Execution Safety
✓ **Safe Design:**
- Generated code runs in isolated temp directory
- 30-second timeout prevents infinite loops
- Automatic cleanup of temp files
- No system command execution

✗ **Risks Mitigated:**
- Malicious LLM output (contained in temp dir)
- Resource exhaustion (timeout + isolation)
- File system damage (temp dir scope)

### F.3 Prompt Injection Prevention
⚠ **Note:** Current implementation doesn't validate prompts  
🔒 **Future:** Add input sanitization and prompt validation

---

## Appendix G: File Structure Reference

```
Tap_tap_project/
├── main.py                 # CLI entry point
├── requirements.txt        # Python dependencies
├── .env.example           # Template for environment variables
├── .gitignore             # Git ignore rules
├── README.md              # Quick start guide
├── SOURCE_CODE.md         # Submission-ready code explanation
├── PROJECT_REPORT.md      # Formal project report
├── ALGORITHM.md           # Algorithm documentation
├── PRESENTATION.md        # Presentation slides
├── REFERENCES.md          # References and resources
├── APPENDICES.md          # This file (setup & troubleshooting)
│
├── app/
│   ├── __init__.py        # Package marker
│   ├── config.py          # Environment configuration
│   ├── llm.py             # LLM provider integration
│   ├── workflow.py        # Main workflow orchestration
│   └── api.py             # FastAPI HTTP interface
│
└── tests/
    ├── __init__.py        # Package marker
    └── test_workflow.py   # Workflow unit tests
```

---

## Appendix H: CLI Reference

### Basic Usage
```bash
python main.py --prompt "Your task here"
```

### With Options
```bash
python main.py \
  --prompt "Build a calculator" \
  --provider gemini \
  --mode test
```

### Argument Reference
```
--prompt TEXT      Natural language task (default: "Create a simple function that returns 42")
--provider TEXT    LLM provider: openai, gemini, ollama (default: "gemini")
--mode {test,actual}  Execution mode (prompted if not specified)
```

### Examples
```bash
# Test mode with Gemini
python main.py --prompt "Sum two numbers" --mode test

# Actual mode with OpenAI
python main.py --prompt "FizzBuzz implementation" --provider openai --mode actual

# Interactive mode selection
python main.py --prompt "Hello world function"
# → User chooses between test and actual mode
```

---

## Appendix I: Common Use Cases

### I.1 Generate a Simple Function
```bash
python main.py --prompt "Create a function that checks if a number is even" --mode test
```

### I.2 Generate a Class
```bash
python main.py --prompt "Create a Person class with name and age attributes" --mode test
```

### I.3 Generate a Utility Module
```bash
python main.py --prompt "Create string manipulation utility functions" --mode test
```

### I.4 Batch Process Multiple Tasks
Create `tasks.txt`:
```
Sum two numbers
Reverse a string
Check prime number
```

Run:
```python
with open("tasks.txt") as f:
    for task in f:
        result = workflow.run(task.strip())
        # Process result
```

---

## Appendix J: Feedback & Contribution

### J.1 Report Issues
1. Check existing GitHub issues
2. Provide minimal reproducible example
3. Include error messages and logs
4. Specify Python version and OS

### J.2 Suggest Features
- Clearly describe the feature
- Explain the use case
- Provide example usage

### J.3 Contribute Code
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/name`
3. Make changes and test
4. Submit pull request with description

---

## Appendix K: Glossary of Common Terms

| Term | Definition |
|------|-----------|
| **venv** | Python virtual environment (isolated package space) |
| **pytest** | Python testing framework |
| **CLI** | Command-line interface |
| **API Key** | Authentication credential for cloud services |
| **LLM** | Large Language Model (AI text generator) |
| **.env** | File containing environment variables |
| **Temp Directory** | Temporary folder cleaned automatically |
| **Fallback** | Alternative behavior when primary fails |

---

**Last Updated:** 2026-08-01  
**Version:** 1.0

