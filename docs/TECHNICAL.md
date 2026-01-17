# LocalAgent - Technical Implementation Details

## System Architecture

### Overview
LocalAgent uses a **pipeline architecture** where each layer has a specific responsibility:

```
User Input → Planner → Executor → Action Layer → Results
     ↑                                                ↓
     └──────────── Context Feedback Loop ────────────┘
```

## Core Components Deep Dive

### 1. Planner Module (`planner.py`)

**Purpose**: Translate natural language into executable action plans using LLMs.

**Key Design Decisions**:
- **Structured Prompting**: Uses priority-based decision rules to guide LLM
- **JSON Output**: Forces LLM to output valid JSON for reliable parsing
- **Context Management**: Maintains execution history to inform future plans
- **Error Recovery**: Robust error handling for malformed LLM responses

**Prompt Engineering Strategy**:
1. **Decision Rules First**: Prioritized list prevents confusion
2. **Clear Examples**: Matches common user patterns
3. **Concise Format**: Shorter prompts work better with smaller local LLMs
4. **Explicit Constraints**: "Use CREATE_FILE, not WRITE_TO_WINDOW"

**Optimization for Local LLMs**:
- Reduced prompt from 100+ lines to ~60 lines
- Simple, declarative rules instead of complex explanations
- Concrete examples instead of abstract concepts
- Structured sections for better token efficiency

### 2. Executor Module (`executor.py`)

**Purpose**: Safely execute action plans with user control and error handling.

**Execution Flow**:
1. Display plan to user
2. For each step:
   - Show step details
   - Get user permission (unless auto-mode)
   - Validate parameters
   - Execute action
   - Handle errors
   - Log results
3. Build execution context for next iteration

**Safety Mechanisms**:
- **Parameter Validation**: Checks all required fields before execution
- **User Confirmation**: Step-by-step approval (Y/N/A/S)
- **Critical Error Detection**: Stops on app launch failures
- **Auto-Mode**: For trusted/repetitive operations

**Error Handling**:
- Validates action parameters before calling functions
- Returns descriptive error messages
- Continues execution on non-critical failures
- Aborts on critical failures (e.g., app won't open)

### 3. Actions Module (`actions.py`)

**Purpose**: OS-level operations (files, apps, commands).

**Smart Path Resolution**:
```python
smart_path("desktop/test.js")
→ Normalizes: strips './', 'in ', 'to '
→ Matches: 'desktop' keyword
→ Resolves: C:\Users\User\Desktop\test.js
```

**App Alias System**:
- Maps user-friendly names to executable names
- Handles typos: `"crhome"` → `"chrome"`
- Supports variants: `"vscode"`, `"vs code"` → `"code"`

**Design Pattern**:
- Each function returns dict: `{"success": bool, "message"/"error": str}`
- Consistent error handling with try-catch
- Defensive programming (null checks, path validation)

### 4. GUI Actions Module (`gui_actions.py`)

**Purpose**: Window management and GUI automation.

**Window Focusing Strategy**:
```python
1. Try exact title match
2. Try alias lookup
3. Try substring search
4. Retry with delays (handles race conditions)
5. Restore minimized windows
```

**Key Functions**:
- `focus_window()`: Smart window matching with retries
- `write_to_window()`: Focus + type in one operation
- `read_from_window()`: Select all + copy + return text
- `click_element()`: Vision integration for precise clicks

**Challenges Solved**:
- Handle "Invalid Handle" errors (window closed)
- Race conditions when opening apps
- Multiple windows with similar titles

### 5. Vision Module (`vision.py`)

**Purpose**: UI inspection and element discovery using Windows UI Automation.

**UI Tree Traversal**:
```python
traverse(root_element, depth=3):
    - Check if element is visible (not offscreen)
    - Extract name, type, position
    - Filter for interactable controls
    - Recursively process children
    - Deduplicate by (name, type)
    - Limit to 50 elements
```

**Defensive Programming**:
- Null checks on every property access
- Try-catch on every traversal level
- Graceful degradation (skip invalid elements)
- Depth limiting to prevent infinite loops

**Element Finding**:
- Fuzzy name matching (case-insensitive substring)
- Optional control type filtering
- Returns center coordinates for clicking

### 6. Utils Module (`utils.py`)

**Purpose**: Smart path resolution and utilities.

**Path Resolution Logic**:
```python
1. Normalize input:
   - Strip whitespace
   - Remove 'in', 'to', 'at' prefixes
   - Strip './' prefix

2. Check special folders:
   - Exact match: "desktop" → Desktop folder
   - Prefix match: "desktop/file.txt" → Desktop/file.txt

3. Fallback:
   - User expansion (~)
   - Absolute path check
   - Relative to CWD
```

**Supported Patterns**:
- `"desktop"` → `C:\Users\User\Desktop`
- `"desktop/test.js"` → `C:\Users\User\Desktop\test.js`
- `"./desktop/test.js"` → `C:\Users\User\Desktop\test.js`
- `"in desktop"` → `C:\Users\User\Desktop` (after normalization)

## LLM Integration

### Ollama API
```python
response = ollama.chat(
    model="llama3.2",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_query}
    ],
    format='json'  # Forces JSON output
)
```

### Model Selection
- **llama3.2** (3B): Fast, good for simple tasks
- **mistral** (7B): Better reasoning, slower
- **codellama**: Better for code generation tasks

### Response Parsing
```python
content = response['message']['content']
plan_data = json.loads(content)  # Validated JSON
plan = plan_data.get("plan", [])  # Default to empty list
```

## Error Handling Strategy

### Layered Validation
1. **Planner**: Validates Ollama response structure
2. **Executor**: Validates action parameters
3. **Action Functions**: Validates inputs and handles OS errors
4. **GUI/Vision**: Defensive programming against UI tree issues

### Error Messages
- **User-Facing**: Clear, actionable messages
- **Developer**: Include exception details
- **Context**: Show what was attempted

Example:
```python
# Bad: "Error: str object has no attribute 'get'"
# Good: "Missing 'path' parameter for CREATE_FILE action"
```

## Performance Optimizations

### LLM Response Time
- Shorter prompts = faster generation
- JSON format reduces parsing overhead
- Context limited to recent actions

### UI Traversal
- Depth limiting (default: 3 levels)
- Early termination when element found
- Deduplication to reduce noise
- Limit results to 50 elements

### Window Management
- Retry logic with exponential backoff
- Cache window states (future enhancement)
- Minimal focus operations

## Security Considerations

### Input Validation
- All paths validated before OS operations
- No execution of arbitrary commands without confirmation
- Parameter type checking

### User Control
- Default: step-by-step confirmation
- Auto-mode: opt-in only
- Stop button always available

### Sandboxing (Future)
- Restrict to user folders only
- No system directory access
- Virtual environment for testing

## Testing Strategy

### Unit Tests (Recommended)
```python
# Test path resolution
assert smart_path("desktop") == "C:\\Users\\User\\Desktop"
assert smart_path("desktop/test.js") == "C:\\Users\\User\\Desktop\\test.js"

# Test action validation
result = create_file(None, "content")
assert result["success"] == False
assert "Path is required" in result["error"]
```

### Integration Tests
- Test full workflow: Input → Plan → Execute → Result
- Mock Ollama responses for consistent testing
- Test error recovery paths

### Manual Testing Scenarios
1. File creation in all special folders
2. GUI automation with different apps
3. Error handling (missing params, invalid paths)
4. Context preservation across turns

## Configuration Management

### config.yaml Structure
```yaml
default_model: "llama3.2"
models:
  local:
    type: "ollama"
    model_name: "llama3.2"
    base_url: "http://localhost:11434"
```

### Future Enhancements
- Multiple model profiles
- Custom action definitions
- User-defined aliases
- Workflow templates

## Debugging Tips

### Enable Debug Logging
Add to main.py:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Inspect LLM Responses
In planner.py, add before JSON parsing:
```python
print(f"LLM Response: {content}")
```

### Trace Execution
In executor.py, log each step:
```python
print(f"Executing: {action_type} with params: {step}")
```

## Known Issues & Workarounds

### Issue 1: Window Focus Timing
**Problem**: `focus_window()` fails immediately after `open_app()`
**Workaround**: Executor uses retry logic with delays
**Fix**: Add explicit wait time between open and focus

### Issue 2: LLM Confusion on Actions
**Problem**: LLM sometimes chooses wrong action type
**Solution**: Improved prompt with priority rules
**Prevention**: More examples in prompt

### Issue 3: UI Tree Truncation
**Problem**: Large apps have 100+ elements
**Solution**: Limit to 50 most relevant elements
**Future**: Smart filtering by visibility/importance

## Extension Points

### Adding New Actions
1. Define action in prompt (planner.py)
2. Add handler in executor._run_step()
3. Implement function in actions.py or gui_actions.py
4. Add tests

### Adding New App Aliases
Edit `APP_ALIASES` in actions.py:
```python
"myapp": "myapp.exe"
```

### Custom Path Keywords
Edit `special_folders` in utils.py:
```python
"projects": os.path.join(user_home, "Projects")
```

## Performance Metrics

**Typical Response Times**:
- User input → LLM plan: 1-3 seconds (llama3.2)
- File creation: <100ms
- Window focus: 500ms-2s
- UI inspection: 500ms-1s

**Resource Usage**:
- RAM: ~200MB (without Ollama)
- CPU: Low (except during LLM inference)
- Disk: Minimal (log files only)

## Future Architecture Improvements

### 1. Plugin System
- Allow user-defined actions
- Community action marketplace
- Sandboxed execution

### 2. Multi-Agent System
- Planner agent
- Executor agent
- Verification agent (checks results)

### 3. Learning System
- Store successful patterns
- Suggest common workflows
- Personalized action preferences

### 4. Cross-Platform Support
- Abstract OS operations
- Platform-specific implementations
- Unified API layer

---

**Last Updated**: January 2026  
**Version**: 1.0.0  
**Maintainer**: [@Aryagithubk](https://github.com/Aryagithubk)
