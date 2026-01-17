# LocalAgent - AI-Powered Desktop Automation Assistant

<div align="center">

🤖 **A Powerful Desktop Automation Agent Powered by Local LLMs**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-green.svg)](https://ollama.ai/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

</div>

## 📋 Table of Contents
- [Overview](#overview)
- [Key Features](#key-features)
- [Architecture](#architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Supported Actions](#supported-actions)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Examples](#examples)
- [Configuration](#configuration)
- [Contributing](#contributing)

## 🎯 Overview

**LocalAgent** is an intelligent desktop automation assistant that uses **local LLMs (via Ollama)** to understand natural language commands and execute tasks on your Windows computer. It bridges the gap between human intent and computer actions, making automation accessible to everyone.

Unlike cloud-based assistants, LocalAgent:
- ✅ Runs **100% locally** (your data never leaves your machine)
- ✅ Works **offline** (no internet required after setup)
- ✅ Uses **free, open-source LLMs** (llama3.2, mistral, etc.)
- ✅ Provides **full control** over actions with step-by-step confirmation

## ✨ Key Features

### 🗂️ File & Directory Management
- Create files with content from natural language descriptions
- Create directories and nested folder structures
- Smart path resolution (supports `desktop`, `downloads`, `documents` keywords)
- Automatic parent directory creation

### 🖥️ GUI Automation
- Open and control desktop applications (Notepad, Paint, Chrome, etc.)
- Focus windows and bring apps to the foreground
- Type text into active applications
- Read content from windows
- Inspect UI elements (buttons, menus, controls)
- Click specific UI elements by name

### 🌐 Web Automation
- Perform web searches directly
- Open URLs in specified browsers
- Smart browser detection and launching

### 🔍 Vision & UI Inspection
- Inspect active windows to discover clickable elements
- Find UI controls by name (buttons, menus, text fields)
- Get element positions for precise automation
- UI tree traversal with depth control

### 🧠 Intelligent Planning
- Converts natural language to executable action plans
- Context-aware planning (remembers previous actions)
- Sequential step execution with user confirmation
- Auto-mode for batch operations
- Error handling and recovery

## 🏗️ Architecture

LocalAgent follows a **3-layer architecture**:

```
┌─────────────────────────────────────────┐
│         User (Natural Language)          │
└─────────────┬───────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────┐
│      Planner (LLM-Powered Planning)     │
│  • Ollama (llama3.2, mistral, etc.)     │
│  • Converts NL → JSON Action Plan       │
│  • Context-aware decision making        │
└─────────────┬───────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────┐
│         Executor (Action Runner)        │
│  • Validates action parameters          │
│  • User confirmation & auto-mode        │
│  • Error handling                       │
└─────────────┬───────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────┐
│         Action Layer (Execution)        │
│  ┌──────────┬────────────┬────────────┐ │
│  │  OS Ops  │  GUI Ops   │  Vision    │ │
│  │ (actions)│(gui_actions)│ (vision)   │ │
│  └──────────┴────────────┴────────────┘ │
└─────────────────────────────────────────┘
```

## 📥 Installation

### Prerequisites
- **Python 3.8+**
- **Ollama** ([Install from ollama.ai](https://ollama.ai/))
- **Windows OS** (current version is Windows-optimized)

### Step 1: Clone the Repository
```bash
git clone https://github.com/Aryagithubk/My_basic_laptop_agent.git
cd LocalAgent
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
.\venv\Scripts\activate  # On Windows
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Install & Start Ollama
```bash
# Download and install from https://ollama.ai/
ollama serve

# In another terminal, pull a model
ollama pull llama3.2
```

### Step 5: Run LocalAgent
```bash
python main.py
```

## 🚀 Usage

### Basic Usage
```bash
python main.py
```

You'll see:
```
Welcome to LocalAgent (Ollama-powered)
Type 'exit' or 'quit' to close.

User (LocalAgent)>
```

### Example Commands

**File Creation:**
```
create test.js in desktop with hello world function
create config.yaml in documents folder
write a python script in downloads that prints hello
```

**GUI Automation:**
```
open notepad and type hello world
launch chrome and search for python tutorials
open paint and click on pencil tool
```

**Directory Management:**
```
create a folder called projects in desktop
make a directory structure: workspace/src/components
```

**Web Search:**
```
search for machine learning tutorials
google latest AI news
```

### Execution Modes

When a plan is generated, you can:
- **[Y]es** - Execute this step
- **[N]o** - Skip this step
- **[A]uto** - Execute all remaining steps automatically
- **[S]top** - Stop execution

## 🎬 Supported Actions

| Action | Description | Example |
|--------|-------------|---------|
| `CREATE_FILE` | Create file with content | `{"action": "CREATE_FILE", "path": "desktop/test.py", "content": "print('hello')"}` |
| `CREATE_DIR` | Create directory | `{"action": "CREATE_DIR", "path": "desktop/projects"}` |
| `OPEN_APP` | Launch application | `{"action": "OPEN_APP", "app_name": "notepad"}` |
| `FOCUS_WINDOW` | Bring app to foreground | `{"action": "FOCUS_WINDOW", "app_name": "chrome"}` |
| `WRITE_TO_WINDOW` | Type text in app | `{"action": "WRITE_TO_WINDOW", "app_name": "notepad", "text": "hello"}` |
| `READ_FROM_WINDOW` | Read app content | `{"action": "READ_FROM_WINDOW", "app_name": "notepad"}` |
| `WEB_SEARCH` | Search the web | `{"action": "WEB_SEARCH", "query": "python tutorials"}` |
| `INSPECT_WINDOW` | Get UI element tree | `{"action": "INSPECT_WINDOW"}` |
| `CLICK_ELEMENT` | Click UI element | `{"action": "CLICK_ELEMENT", "element_name": "File"}` |
| `CMD` | Run command | `{"action": "CMD", "command": "dir"}` |
| `PRESS` | Press key | `{"action": "PRESS", "key": "enter"}` |
| `HOTKEY` | Keyboard shortcut | `{"action": "HOTKEY", "keys": ["ctrl", "s"]}` |

## 📁 Project Structure

```
LocalAgent/
├── main.py                 # Entry point & main loop
├── planner.py              # LLM-powered planning engine
├── executor.py             # Action execution & user confirmation
├── actions.py              # OS-level actions (files, apps, web)
├── gui_actions.py          # GUI automation (windows, typing, clicking)
├── vision.py               # UI inspection & element finding
├── utils.py                # Smart path resolution & utilities
├── config.yaml             # Configuration (LLM model, settings)
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

### Core Modules

#### `main.py`
- Entry point for the application
- Main REPL loop
- Coordinates planner and executor
- Manages conversation context

#### `planner.py`
- **LLM Integration**: Connects to Ollama API
- **Prompt Engineering**: Optimized system prompts for action selection
- **Plan Generation**: Converts natural language → JSON action plans
- **Context Awareness**: Maintains execution history

**Key Innovation**: Uses a **priority-based decision system** to prevent LLM confusion:
1. File operations → `CREATE_FILE`
2. Web search → `WEB_SEARCH`
3. GUI interaction → `WRITE_TO_WINDOW`
4. App launching → `OPEN_APP`

#### `executor.py`
- **Validation**: Checks required action parameters
- **User Confirmation**: Interactive step-by-step execution
- **Auto-Mode**: Batch execution support
- **Error Handling**: Graceful failure recovery
- **Action Routing**: Dispatches to correct action handler

#### `actions.py`
- **File Operations**: `create_file()`, `create_directory()`
- **App Management**: `open_app()` with alias support
- **Web Search**: `web_search()` with browser selection
- **Command Execution**: `run_cmd()` for shell commands

**Supported App Aliases**:
- `notepad`, `paint`, `calc/calculator`
- `chrome`, `edge`, `firefox`, `brave`
- `vscode`/`vs code`, `sublime`, `notepad++`
- `word`, `excel`, `powerpoint`

#### `gui_actions.py`
- **Window Management**: `focus_window()`, window title matching
- **Text Input**: `write_to_window()`, `type_text()`
- **Text Reading**: `read_from_window()`, `read_selection()`
- **Element Interaction**: `click_element()`, `press_key()`, `hotkey()`
- **Vision Integration**: `inspect_window()`

#### `vision.py`
- **UI Tree Inspection**: `get_ui_tree()` - traverses active window
- **Element Finding**: `find_element_by_name()` - fuzzy search
- **Coordinate Extraction**: Gets clickable positions
- **Smart Traversal**: Depth-limited, defensive error handling

**Uses `uiautomation` library** for Windows UI Automation API access.

#### `utils.py`
- **Smart Path Resolution**: 
  - Keywords: `desktop`, `downloads`, `documents`
  - Handles variations: `./desktop`, `in desktop`, `desktop/file.txt`
  - Project-relative paths: `/localagent/...`
  - Automatic normalization and expansion

## ⚙️ How It Works

### 1. User Input Processing
```python
user_input = "create test.js in desktop with hello world function"
```

### 2. LLM Planning
The planner sends the input to Ollama with a structured system prompt:

```
System Prompt (simplified):
- Decision Rules: File creation → use CREATE_FILE
- Path Resolution: "desktop" → User's Desktop folder
- Example: Input: "create test.js in desktop..."
         Output: {"plan": [{"action": "CREATE_FILE", ...}]}
```

### 3. Plan Generation
```json
{
  "plan": [
    {
      "action": "CREATE_FILE",
      "path": "desktop/test.js",
      "content": "function helloWorld() {\n  console.log('Hello World!');\n}\n\nhelloWorld();",
      "description": "Creating test.js on Desktop"
    }
  ]
}
```

### 4. Execution
- Executor validates parameters
- Shows plan to user for confirmation
- Routes to `actions.create_file()`
- `utils.smart_path()` resolves `"desktop/test.js"` → `C:\Users\User\Desktop\test.js`
- File is created with content

### 5. Result & Context
```
Result: Created file at C:\Users\User\Desktop\test.js
```
Context is saved for next query.

## 💡 Examples

### Example 1: Create a Python Project Structure
```
User> create a python project structure with main.py, utils.py, and requirements.txt in desktop/my_project

Plan:
  Step 1: CREATE_DIR - desktop/my_project
  Step 2: CREATE_FILE - desktop/my_project/main.py
  Step 3: CREATE_FILE - desktop/my_project/utils.py
  Step 4: CREATE_FILE - desktop/my_project/requirements.txt
```

### Example 2: Automated Web Research
```
User> search for "best python libraries 2024"

Plan:
  Step 1: WEB_SEARCH - query: "best python libraries 2024"

Result: Opens default browser with Google search
```

### Example 3: GUI Automation
```
User> open notepad, write a reminder to buy groceries, and save it

Plan:
  Step 1: OPEN_APP - notepad
  Step 2: WRITE_TO_WINDOW - "Reminder: Buy groceries"
  Step 3: HOTKEY - ["ctrl", "s"]
```

### Example 4: UI Element Inspection
```
User> inspect chrome window and click on new tab button

Plan:
  Step 1: FOCUS_WINDOW - chrome
  Step 2: INSPECT_WINDOW
  Step 3: CLICK_ELEMENT - "New Tab" (or use HOTKEY ["ctrl", "t"])
```

## ⚙️ Configuration

Edit `config.yaml` to customize:

```yaml
default_model: "llama3.2"
models:
  local:
    type: "ollama"
    model_name: "llama3.2"
    base_url: "http://localhost:11434"
```

### Supported Models
- `llama3.2` (recommended, 3B parameters)
- `mistral` (7B parameters, more capable)
- `codellama` (code-focused)
- Any Ollama-compatible model

## 🛡️ Safety Features

- **User Confirmation**: Every step requires approval (unless auto-mode)
- **No Destructive Actions**: No delete/remove operations by default
- **Error Recovery**: Graceful failure handling
- **Path Validation**: Prevents writing to system directories
- **Local Execution**: All data stays on your machine

## 🔧 Troubleshooting

### "Could not generate a plan"
- Check Ollama is running: `ollama serve`
- Verify model is installed: `ollama list`
- Pull model if missing: `ollama pull llama3.2`

### "Failed to focus window"
- Ensure the application is actually open
- Check window title matches app name
- Try using the exact window title

### Path Resolution Issues
- Use keywords: `desktop`, `downloads`, `documents`
- Or use absolute paths: `C:/Users/...`
- Forward slashes work on Windows

## 🚧 Known Limitations

- Windows-only (currently)
- Requires Ollama running locally
- GUI automation limited to visible elements
- No support for elevated/admin commands

## 🔮 Future Enhancements

- [ ] Cross-platform support (macOS, Linux)
- [ ] Voice input integration
- [ ] Scheduled task automation
- [ ] Browser extension for web automation
- [ ] Computer vision for screenshot analysis
- [ ] Multi-step workflow templates

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Ollama** - For making local LLMs accessible
- **uiautomation** - Windows UI Automation library
- **PyAutoGUI** - Cross-platform GUI automation
- Open-source LLM community

## 📧 Contact

- GitHub: [@Aryagithubk](https://github.com/Aryagithubk)
- Project: [My_basic_laptop_agent](https://github.com/Aryagithubk/My_basic_laptop_agent)

---

<div align="center">

**Built with ❤️ using Local LLMs**

*Your Desktop Automation Assistant that respects your privacy*

</div>
