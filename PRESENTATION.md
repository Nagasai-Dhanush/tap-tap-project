# Presentation Slides

## Slide 1: Title Slide
**Autonomous Coding Agent**  
A Lightweight Python Prototype for Code Generation and Validation

---

## Slide 2: Problem Statement
**Challenge:** Traditional code development requires manual effort for:
- Understanding requirements
- Writing boilerplate code
- Testing and debugging
- Iterating on fixes

**Solution:** An autonomous agent that:
- Accepts natural-language prompts
- Generates working Python code
- Validates code automatically
- Corrects errors autonomously

---

## Slide 3: Project Objectives
✓ Demonstrate a simple autonomous workflow  
✓ Support multiple LLM providers (OpenAI, Gemini, Ollama)  
✓ Provide test and actual run modes  
✓ Create a clean CLI interface  
✓ Produce structured, presentation-ready output  
✓ Educational and demo-friendly design  

---

## Slide 4: Architecture Overview
```
┌─────────────────────────────────────────┐
│          CLI Entry Point                │
│         (main.py)                       │
└──────────────────┬──────────────────────┘
                   │
     ┌─────────────┴────────────┬─────────────────┐
     │                          │                 │
┌────▼─────────┐     ┌─────────▼──────┐  ┌──────▼────────┐
│  Workflow    │     │  LLM Client    │  │  Config       │
│  (workflow.  │     │  (llm.py)      │  │  (config.py)  │
│   py)        │     │                │  │                │
└────┬─────────┘     ├─────────────┐  └──┬──────────────┘
     │               │ Providers:  │    │
     │               │ - Gemini    │    │
     └──────┬────────│ - OpenAI    │    │
            │        │ - Ollama    │    │
            │        │ - Mock      │    │
            │        └─────────────┘    │
            │                           │
     ┌──────▼────────────────────────────▼─┐
     │  Code Validation & Testing (pytest) │
     └──────┬───────────────────────────────┘
            │
     ┌──────▼────────────────────┐
     │  JSON Structured Output   │
     │  (status, code, tests)    │
     └───────────────────────────┘
```

---

## Slide 5: Workflow - 8 Steps
1. **Parse** requirement from user prompt
2. **Select** LLM provider
3. **Call** chosen LLM API
4. **Extract** code and tests from response
5. **Validate** code using pytest
6. **Debug** if tests fail
7. **Select** execution mode (test/actual)
8. **Return** structured JSON result

---

## Slide 6: Key Features
| Feature | Benefit |
|---------|---------|
| Multi-provider support | Flexibility in LLM choice |
| Environment-based config | Easy credential management |
| Test mode | Safe demonstration |
| Automatic correction | Self-healing workflow |
| Structured output | Machine-readable results |
| Temporary isolation | Clean test environment |

---

## Slide 7: Technical Stack
**Language:** Python 3  
**HTTP Framework:** FastAPI  
**Validation:** Pydantic  
**Configuration:** python-dotenv  
**Testing:** pytest  
**HTTP Requests:** requests  

**Total Dependencies:** 6 lightweight packages  
**Lines of Code:** ~500 (compact and readable)

---

## Slide 8: Example Usage
**Command:**
```bash
python main.py --prompt "Build a calculator" --mode test
```

**User Interaction:**
```
Choose execution mode:
1) Test run
2) Actual run
Enter 1 or 2 [2]: 1
```

**Output (JSON):**
```json
{
  "status": "tested",
  "mode": "test",
  "summary": "A basic calculator implementation",
  "code": "def add(a, b):\n    return a + b\n...",
  "tests": ["assert add(2, 3) == 5"],
  "validation": {"passed": true, "output": "2 passed"}
}
```

---

## Slide 9: Validation Approach
✓ Generate code from LLM  
✓ Write to temporary isolated directory  
✓ Create pytest-compatible test file  
✓ Execute tests with 30-second timeout  
✓ If fail: attempt simple debugging  
✓ Revalidate after fixes  
✓ Return success/failure status  

**Safety:** Temporary files cleaned up automatically

---

## Slide 10: Error Handling & Correction
**Common Errors Detected:**
- NameError → rename function
- SyntaxError → dedent code
- Timeout → report and fail gracefully
- API failures → fallback to mock

**Retry Strategy:** One debugging pass, then final result

---

## Slide 11: Execution Modes
**Test Mode** (`--mode test`)
- Validates workflow logic
- Uses mock or real LLM
- Safe for demos
- No side effects

**Actual Mode** (`--mode actual`)
- Full execution with live LLM
- Requires valid API credentials
- Demonstrates real capability
- Depends on network availability

---

## Slide 12: Use Cases
1. **Educational** — Teach LLM integration and validation
2. **Prototyping** — Quick code generation for ideation
3. **Demo** — Showcase autonomous workflow capability
4. **Scaffolding** — Generate boilerplate code
5. **Testing** — Validate LLM output quality

---

## Slide 13: Limitations
⚠ **Prototype Status** — Not production-ready  
⚠ **Simple Debugging** — Limited to basic error patterns  
⚠ **Single Module** — Generates single Python file  
⚠ **Network Dependent** — Requires API access for real execution  
⚠ **No Persistence** — Each run is independent  

---

## Slide 14: Future Enhancements
🔮 **Potential Extensions:**
- Support for multiple files (projects)
- Stronger debugging with AST analysis
- Integration with GitHub for repository-aware generation
- CI/CD pipeline integration
- Persistent result storage
- Web UI dashboard
- Real-time streaming output

---

## Slide 15: Project Files & Documentation
**Core Implementation:**
- `main.py` — CLI entry point
- `app/workflow.py` — orchestration logic
- `app/llm.py` — LLM integration
- `app/config.py` — environment config
- `app/api.py` — FastAPI wrapper

**Documentation:**
- `README.md` — quick start guide
- `SOURCE_CODE.md` — submission-ready explanation
- `PROJECT_REPORT.md` — formal project report
- `ALGORITHM.md` — algorithm & flowchart
- `APPENDICES.md` — setup & troubleshooting

**Tests:**
- `tests/test_workflow.py` — verification tests

---

## Slide 16: Quick Start (5 Steps)
1. **Create venv:** `python -m venv .venv`
2. **Activate:** `.venv\Scripts\activate`
3. **Install:** `pip install -r requirements.txt`
4. **Configure:** Copy `.env.example` to `.env` and add API keys
5. **Run:** `python main.py --prompt "Your task here"`

---

## Slide 17: GitHub Repository
**Link:** https://github.com/Nagasai-Dhanush/tap-tap-project

**Visibility:** Public  
**License:** (As configured)  
**Branch:** main (with full documentation)

---

## Slide 18: Conclusion
This autonomous coding agent demonstrates:
- ✅ Practical LLM integration
- ✅ Automated code validation
- ✅ Error correction workflows
- ✅ Clean architecture and CLI design

**Suitable for:** Education, demos, prototyping, and experimentation

---

## Slide 19: Q&A
**Questions?**

**Contact/Resources:**
- GitHub: https://github.com/Nagasai-Dhanush/tap-tap-project
- Documentation: See README.md and PROJECT_REPORT.md
- API Setup: Check APPENDICES.md

---
