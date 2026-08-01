# Algorithm Documentation

## Overview
The Autonomous Coding Agent follows a structured workflow to convert natural-language prompts into executable Python code with integrated validation.

---

## Algorithm Flowchart

```mermaid
flowchart TD
    A["Start: User Input Prompt"] --> B["Parse Requirement"]
    B --> C["Select LLM Provider"]
    C --> D{Provider Available?}
    D -->|No Valid Key| E["Use Mock Response"]
    D -->|Yes| F["Call LLM API"]
    F --> G{API Success?}
    G -->|Failed| E
    G -->|Success| H["Extract JSON Response"]
    E --> H
    H --> I["Parse Code & Tests"]
    I --> J["Write to Temp Directory"]
    J --> K["Run pytest Validation"]
    K --> L{Tests Pass?}
    L -->|Yes| M["Return Valid Code"]
    L -->|No| N["Attempt Debug Pass"]
    N --> O["Fix Common Errors"]
    O --> P["Revalidate Code"]
    P --> Q{Tests Pass Now?}
    Q -->|Yes| M
    Q -->|No| R["Return Failed Status"]
    M --> S["Return JSON Result"]
    R --> S
    S --> T["End: Output to User"]
```

---

## Detailed Algorithm Steps

### Step 1: Requirement Parsing
**Input:** Natural language prompt from user  
**Process:** Transform the raw prompt into a structured requirement instruction for the LLM  
**Output:** Formatted prompt string

```
Input:  "Build a calculator"
Output: "You are an autonomous software engineer. Return JSON with keys: 
         summary, code, tests. The user request is: Build a calculator"
```

### Step 2: LLM Provider Selection
**Input:** Primary and secondary LLM settings from environment  
**Process:** Determine which provider to use based on availability and configuration  
**Providers Supported:**
- Gemini (Google)
- OpenAI
- Ollama (local)
- Mock (fallback)

**Output:** Selected provider name

### Step 3: API Call
**Input:** Formatted requirement, selected provider, API credentials  
**Process:** Send HTTP request to chosen LLM provider  
**Timeout:** 30 seconds  
**Fallback:** If API call fails, use mock response  
**Output:** Raw text response from LLM

### Step 4: Response Parsing
**Input:** Raw LLM response text  
**Process:** 
- Attempt to parse as JSON
- If JSON parsing fails, extract fallback Python code
- Normalize test case format

**Output:** Structured dictionary with keys: `summary`, `code`, `tests`

### Step 5: Code Validation
**Input:** Generated Python code, test cases  
**Process:**
1. Create temporary directory
2. Write code to temporary file
3. Write pytest-compatible test file
4. Execute pytest with 30-second timeout
5. Capture stdout and stderr

**Output:** Validation result (passed/failed) with output log

### Step 6: Error Correction (if needed)
**Input:** Failed validation output, original code  
**Process:**
- Detect common error patterns (NameError, SyntaxError, etc.)
- Apply targeted fixes:
  - NameError → rename function to `generated_function`
  - SyntaxError → dedent code
- Retry validation

**Output:** Corrected code (if successful) or failure status

### Step 7: Mode Selection
**Input:** Execution mode (test or actual)  
**Process:**
- In "test" mode: validate the workflow logic only
- In "actual" mode: attempt real LLM execution
- Return appropriate status flag

**Output:** Final status string

### Step 8: Result Aggregation
**Input:** All intermediate results  
**Process:** Compile structured JSON response  
**Output:** 
```json
{
  "status": "executed|tested|mocked|test-failed",
  "mode": "actual|test",
  "summary": "generated summary",
  "code": "generated code",
  "tests": ["test_1", "test_2"],
  "validation": {"passed": true, "output": "..."}
}
```

---

## Complexity Analysis

| Component | Time Complexity | Space Complexity | Notes |
|-----------|-----------------|------------------|-------|
| Requirement Parsing | O(n) | O(n) | Linear string concatenation |
| API Call | O(1) | O(m) | m = response size, bounded by 30s timeout |
| JSON Parsing | O(m) | O(m) | m = response size |
| Code Writing | O(c) | O(c) | c = code length |
| Pytest Execution | O(t) | O(t) | t = test execution time, max 30s |
| Error Correction | O(c) | O(c) | c = code length, pattern matching |
| **Total Workflow** | **O(30s)** | **O(m+c)** | Dominated by API and test timeouts |

---

## Edge Cases Handled

1. **Empty Prompt** → Default prompt used
2. **API Timeout** → Mock response fallback
3. **Invalid JSON** → Fallback parsing with regex
4. **Syntax Errors in Generated Code** → Dedenting and retry
5. **NameError in Tests** → Function renaming and retry
6. **Empty Tests List** → Validation returns passed state
7. **Network Unavailable** → Mock response used
8. **Concurrent Requests** → Each uses separate temp directory

---

## Example Execution Trace

**Input:** `"Create a function that adds two numbers"`

**Step 1 - Parse:**
```
"You are an autonomous software engineer. Return JSON with keys: summary, code, tests. The user request is: Create a function that adds two numbers"
```

**Step 2 - Provider:** Gemini selected (configured in .env)

**Step 3 - API Call:** POST to `generativelanguage.googleapis.com`

**Step 4 - Response Parse:**
```json
{
  "summary": "A simple addition function",
  "code": "def add(a, b):\n    return a + b",
  "tests": ["assert add(2, 3) == 5"]
}
```

**Step 5 - Validate:** ✓ Tests pass

**Step 7 - Final Status:** `"executed"`

**Output:**
```json
{
  "status": "executed",
  "mode": "actual",
  "summary": "A simple addition function",
  "code": "def add(a, b):\n    return a + b",
  "tests": ["assert add(2, 3) == 5"],
  "validation": {"passed": true, "output": "1 passed"}
}
```

---

## Performance Considerations

- **Dominant Cost:** API latency (typically 1-5 seconds per call)
- **Optimization:** Could cache LLM responses for identical prompts
- **Parallelization:** Multiple prompts could be processed concurrently with separate LLM clients
- **Test Timeout:** Set to 30s; can be tuned based on expected code complexity

