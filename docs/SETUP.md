# LocalAgent - Complete Setup Guide

This guide will walk you through setting up LocalAgent on your Windows machine from scratch. Follow each step carefully to get your AI-powered desktop automation assistant up and running.

## 📋 Table of Contents
1. [Prerequisites](#prerequisites)
2. [Install Python](#step-1-install-python)
3. [Install Git](#step-2-install-git)
4. [Install Ollama](#step-3-install-ollama)
5. [Clone the Project](#step-4-clone-the-project)
6. [Set Up Virtual Environment](#step-5-set-up-virtual-environment)
7. [Install Dependencies](#step-6-install-dependencies)
8. [Configure Ollama Model](#step-7-configure-ollama-model)
9. [Run LocalAgent](#step-8-run-localagent)
10. [Verify Installation](#step-9-verify-installation)
11. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before starting, make sure you have:
- **Operating System**: Windows 10 or later (64-bit)
- **RAM**: At least 8GB (16GB recommended for better LLM performance)
- **Disk Space**: ~10GB free (for models and environment)
- **Internet Connection**: Required for initial setup and downloading models

---

## Step 1: Install Python

LocalAgent requires Python 3.8 or higher.

### Check if Python is Already Installed
1. Open **Command Prompt** or **PowerShell**
2. Type:
   ```bash
   python --version
   ```
3. If you see `Python 3.8.x` or higher, skip to [Step 2](#step-2-install-git)

### Install Python
1. Go to [python.org/downloads](https://www.python.org/downloads/)
2. Download **Python 3.11** or **Python 3.12** (recommended)
3. Run the installer
4. **IMPORTANT**: Check ✅ **"Add Python to PATH"** at the bottom
5. Click **"Install Now"**
6. Wait for installation to complete
7. Click **"Close"**

### Verify Installation
```bash
python --version
pip --version
```

You should see version numbers for both.

---

## Step 2: Install Git

Git is required to clone the repository.

### Check if Git is Already Installed
```bash
git --version
```

If you see a version number, skip to [Step 3](#step-3-install-ollama).

### Install Git
1. Go to [git-scm.com/download/win](https://git-scm.com/download/win)
2. Download the **64-bit installer**
3. Run the installer
4. Use **default settings** (just click "Next" through all options)
5. Click **"Install"**
6. Click **"Finish"**

### Verify Installation
```bash
git --version
```

---

## Step 3: Install Ollama

Ollama runs the local AI model that powers LocalAgent.

### Download and Install
1. Go to [ollama.ai/download](https://ollama.ai/download)
2. Click **"Download for Windows"**
3. Run the downloaded installer (`OllamaSetup.exe`)
4. Follow the installation wizard
5. Ollama will start automatically after installation

### Verify Ollama is Running
1. Look for the **Ollama icon** in your system tray (bottom-right corner)
2. Or open Command Prompt and run:
   ```bash
   ollama --version
   ```

You should see the Ollama version number.

---

## Step 4: Clone the Project

Now let's get the LocalAgent code.

### Option A: Using Git Command Line (Recommended)

1. **Open Command Prompt or PowerShell**
2. **Navigate to where you want the project**:
   ```bash
   cd C:\Users\YourUsername\Desktop
   ```
   Replace `YourUsername` with your actual Windows username.

3. **Clone the repository**:
   ```bash
   git clone https://github.com/Aryagithubk/My_basic_laptop_agent.git
   ```

4. **Navigate into the project**:
   ```bash
   cd My_basic_laptop_agent
   ```

### Option B: Download ZIP (Alternative)

1. Go to [github.com/Aryagithubk/My_basic_laptop_agent](https://github.com/Aryagithubk/My_basic_laptop_agent)
2. Click the green **"Code"** button
3. Click **"Download ZIP"**
4. Extract the ZIP file to your desired location
5. Open Command Prompt and navigate to the extracted folder

---

## Step 5: Set Up Virtual Environment

A virtual environment keeps your dependencies isolated.

### Create Virtual Environment

In the project directory (`My_basic_laptop_agent`), run:

```bash
python -m venv venv
```

This creates a `venv` folder in your project.

### Activate Virtual Environment

**On Windows (Command Prompt)**:
```bash
venv\Scripts\activate
```

**On Windows (PowerShell)**:
```bash
.\venv\Scripts\Activate.ps1
```

> **Note**: If you get a PowerShell error about execution policy, run:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```
> Then try activating again.

### Verify Activation

Your prompt should now start with `(venv)`:
```
(venv) C:\Users\YourUsername\Desktop\My_basic_laptop_agent>
```

---

## Step 6: Install Dependencies

Now install all required Python packages.

### Install from requirements.txt

```bash
pip install -r requirements.txt
```

This will install:
- `ollama` - Ollama API client
- `colorama` - Colored terminal output
- `pyyaml` - Configuration file support
- `pyautogui` - GUI automation
- `pygetwindow` - Window management
- `pyperclip` - Clipboard operations
- `uiautomation` - Windows UI Automation

### Verify Installation

```bash
pip list
```

You should see all the packages listed above.

---

## Step 7: Configure Ollama Model

LocalAgent needs a language model to understand your commands.

### Pull the Default Model (llama3.2)

1. **Ensure Ollama is running** (check system tray icon)

2. **Download the model**:
   ```bash
   ollama pull llama3.2
   ```

   This will download ~2GB. Wait for it to complete.

3. **Verify the model**:
   ```bash
   ollama list
   ```

   You should see `llama3.2` in the list.

### Optional: Try Other Models

For better performance (but slower):
```bash
ollama pull mistral
```

For code-focused tasks:
```bash
ollama pull codellama
```

### Test Ollama

```bash
ollama run llama3.2
```

Type a message and press Enter. If you get a response, Ollama is working! Type `/bye` to exit.

---

## Step 8: Run LocalAgent

Everything is set up! Time to run your AI assistant.

### Start LocalAgent

1. **Make sure you're in the project directory**:
   ```bash
   cd C:\Users\YourUsername\Desktop\My_basic_laptop_agent
   ```

2. **Activate virtual environment** (if not already active):
   ```bash
   .\venv\Scripts\activate
   ```

3. **Run the main script**:
   ```bash
   python main.py
   ```

You should see:
```
Welcome to LocalAgent (Ollama-powered)
Type 'exit' or 'quit' to close.

User (LocalAgent)>
```

---

## Step 9: Verify Installation

Let's test if everything works correctly.

### Test 1: Simple File Creation

Type this command:
```
create a file called test.txt in desktop with content "Hello, LocalAgent!"
```

**What should happen**:
1. Agent shows you a plan
2. You confirm with `Y` or `auto`
3. A file is created on your Desktop

**Verify**: Check your Desktop for `test.txt`

### Test 2: Open Application

Type:
```
open notepad
```

**What should happen**:
1. Plan is shown
2. Notepad should open

### Test 3: Web Search

Type:
```
search for python tutorials
```

**What should happen**:
1. Your default browser opens
2. Google search results appear

### Success! 🎉

If all three tests work, your LocalAgent is fully operational!

---

## 📝 How to Give Prompts and Execute Projects

### Starting LocalAgent (Every Time)

1. **Open Command Prompt or PowerShell**
2. **Navigate to project**:
   ```bash
   cd C:\Users\YourUsername\Desktop\My_basic_laptop_agent
   ```
3. **Activate virtual environment**:
   ```bash
   .\venv\Scripts\activate
   ```
   You should see `(venv)` prefix in your prompt.

4. **Run LocalAgent**:
   ```bash
   python main.py
   ```

You'll see:
```
Welcome to LocalAgent (Ollama-powered)
Type 'exit' or 'quit' to close.

User (LocalAgent)>
```

---

### 💬 How to Write Effective Prompts

LocalAgent understands natural language! Write prompts as you would speak to a human assistant.

#### ✅ Good Prompt Structure

**Pattern**: `[Action] [What] [Where] [Optional: with what content]`

**Examples**:
- `create test.js in desktop with hello world function`
- `open notepad and type my grocery list`
- `search for python tutorials`
- `make a folder called projects in documents`

#### 📋 Prompt Examples by Category

**File Creation:**
```
✅ create test.py in desktop with print hello world
✅ write a javascript file called app.js in downloads with basic code
✅ make config.yaml in documents folder
✅ create readme.md in desktop with project description
```

**Directory Creation:**
```
✅ create a folder called projects in desktop
✅ make directory structure workspace/src/components in documents
✅ create new folder myapp in downloads
```

**Opening Applications:**
```
✅ open notepad
✅ launch chrome
✅ start calculator
✅ open paint
✅ launch vs code
```

**GUI Automation (Type in Apps):**
```
✅ open notepad and type reminder to buy groceries
✅ launch chrome and search for AI news
✅ start calculator and type 123
```

**Web Search:**
```
✅ search for machine learning tutorials
✅ google latest python news
✅ find information about ollama
✅ look up how to use git
```

**Combined Operations:**
```
✅ create todo.txt in desktop with content buy milk, call mom, finish project
✅ make folder called backup in documents and create notes.txt inside it
✅ open notepad, type hello world, and save it
```

#### ❌ Common Mistakes to Avoid

**Too Vague:**
```
❌ "do something"
❌ "create file"
✅ "create test.txt in desktop"
```

**Mixing Unrelated Actions:**
```
❌ "open notepad and also search google and create file"
✅ Split into separate prompts
```

**Complex Multi-Step (Without Clear Structure):**
```
❌ "create project with folders and files and settings"
✅ "create folder called myproject in desktop"
    (then) "create main.py in desktop/myproject"
```

---

### ⚙️ Understanding Execution Flow

Here's what happens when you submit a prompt:

#### Step 1: You Enter a Prompt
```
User (LocalAgent)> create test.js in desktop with hello world function
```

#### Step 2: AI Thinks (Planning)
```
Thinking...
```
The LLM (llama3.2) analyzes your request and generates a plan.

#### Step 3: Plan is Displayed
```
--- Execution Plan (1 steps) ---

Step 1: Creating test.js on Desktop
Action: CREATE_FILE | Details: {'action': 'CREATE_FILE', 'path': 'desktop/test.js', 'content': 'function helloWorld() {...}', 'description': '...'}
```

#### Step 4: You Confirm Each Step
```
Execute this step? [Y]es / [N]o / [S]top / [A]uto:
```

**Your Options**:
- **Y** or **yes** → Execute this step and ask for next
- **N** or **no** → Skip this step, go to next
- **A** or **auto** → Execute this and all remaining steps automatically
- **S** or **stop** → Stop the entire plan

#### Step 5: Execution
```
Result: {'success': True, 'message': 'Created file at C:\\Users\\User\\Desktop\\test.js'}
```

#### Step 6: Next Prompt
```
User (LocalAgent)>
```
Ready for your next command!

---

### 🎮 Execution Modes

#### **Interactive Mode (Default)**
- You confirm each step
- **Use when**: Trying new commands, unsure about the plan
- **Safety**: High

```
Execute this step? [Y]es / [N]o / [S]top / [A]uto: Y
```

#### **Auto Mode**
- All steps execute automatically
- **Use when**: Trusted operations, repetitive tasks
- **Safety**: Medium

```
Execute this step? [Y]es / [N]o / [S]top / [A]uto: auto
Auto-mode enabled for remaining steps.
```

#### **Selective Execution**
- Say "yes" to some, "no" to others
- **Use when**: Plan is mostly good but has unwanted steps
- **Safety**: High

```
Step 1: Y
Step 2: N (skip)
Step 3: Y
```

---

### 🎯 Real-World Usage Examples

#### Example 1: Creating a Project Structure
```
User (LocalAgent)> create a folder called todo-app in desktop

(Agent creates plan, you confirm)

User (LocalAgent)> create index.html in desktop/todo-app with basic html

User (LocalAgent)> create style.css in desktop/todo-app with basic styles

User (LocalAgent)> create app.js in desktop/todo-app with todo list code
```

#### Example 2: Automated Note-Taking
```
User (LocalAgent)> open notepad

User (LocalAgent)> type in notepad: Meeting Notes - Jan 17
- Discuss project timeline
- Review code changes
- Plan next sprint
```

#### Example 3: Quick Research
```
User (LocalAgent)> search for ollama documentation

(Browser opens with search results)
```

#### Example 4: Multi-File Creation (Auto Mode)
```
User (LocalAgent)> create main.py in desktop with hello world, then create utils.py with helper functions

--- Plan ---
Step 1: CREATE_FILE - main.py
Step 2: CREATE_FILE - utils.py

Execute this step? [Y]es / [N]o / [S]top / [A]uto: auto

(Both files created automatically)
```

---

### 📊 Execution Status Messages

**Success:**
```
✅ Result: Created file at C:\Users\User\Desktop\test.js
```

**Failure:**
```
❌ Result: {'success': False, 'error': 'Path is required for CREATE_FILE action'}
```

**Skipped:**
```
⏭️ Step 2 Skipped by user.
```

**Stopped:**
```
🛑 Execution stopped by user.
```

---

### 🔄 Context Awareness

LocalAgent remembers your previous actions in the same session!

```
User (LocalAgent)> create folder called myapp in desktop
✅ Created

User (LocalAgent)> create main.py inside it
(Agent knows "it" refers to myapp folder)
✅ Created in desktop/myapp/main.py
```

**Context Resets When**:
- You close and restart LocalAgent
- You type `exit` and restart

---

### ⚠️ Best Practices

#### ✅ DO:
- Be specific about file locations (`desktop`, `downloads`, `documents`)
- Use clear, simple language
- Break complex tasks into steps
- Use `auto` mode for repetitive tasks
- Check results after each execution

#### ❌ DON'T:
- Use very vague prompts
- Combine too many unrelated actions
- Forget to specify file location
- Run unknown commands without reviewing the plan
- Expect the AI to guess unclear intentions

---

### 🛑 How to Stop/Exit

**Stop Current Plan**:
- Type `S` or `stop` when prompted

**Exit LocalAgent**:
- Type `exit` or `quit` at the main prompt
- Or press `Ctrl+C` (may require twice)

**Emergency Stop**:
- Close the terminal window

---

### 💡 Pro Tips

1. **Use Path Keywords**: Say `desktop`, not `C:\Users\...\Desktop`
2. **Auto Mode for Batches**: Creating multiple files? Use auto mode
3. **Review Plans**: Always check the plan before auto mode
4. **One Task at a Time**: Better results with focused prompts
5. **Context Commands**: Use "it", "there", "that folder" after first mention
6. **Test First**: Try simple commands before complex workflows

---

### Exiting

Type `exit` or `quit` at the prompt to close LocalAgent.

---

## Troubleshooting

### Issue: "ollama command not found"

**Solution**:
1. Restart your terminal after installing Ollama
2. Or manually start Ollama from Start Menu
3. Check if Ollama is in system tray

### Issue: "Could not generate a plan"

**Solution**:
1. Check Ollama is running:
   ```bash
   ollama serve
   ```
2. Verify model is installed:
   ```bash
   ollama list
   ```
3. Pull model if missing:
   ```bash
   ollama pull llama3.2
   ```

### Issue: "No module named 'ollama'"

**Solution**:
1. Make sure virtual environment is activated (you should see `(venv)`)
2. Reinstall dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Issue: PowerShell Execution Policy Error

**Solution**:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: "Failed to focus window"

**Solution**:
1. Make sure the application is actually open
2. Try using the exact window title
3. Wait a moment after opening an app before interacting

### Issue: Python not recognized

**Solution**:
1. Reinstall Python with "Add to PATH" checked
2. Or manually add Python to PATH:
   - Search "Environment Variables" in Windows
   - Add Python install directory to Path

### Issue: Model download is slow

**Solution**:
- This is normal, models are 2-7GB
- Use a stable internet connection
- Consider using smaller models like `llama3.2:1b`

---

## 🔄 Updating LocalAgent

To get the latest updates:

```bash
cd C:\Users\YourUsername\Desktop\My_basic_laptop_agent
git pull origin main
pip install -r requirements.txt
```

---

## 🎯 Next Steps

Now that LocalAgent is set up:

1. **Read the README**: Check [README.md](README.md) for full feature list
2. **Explore Examples**: Try different commands
3. **Customize**: Edit `config.yaml` to change models
4. **Share**: Star the repo and share with friends!

---

## 🆘 Getting Help

If you encounter issues:

1. **Check this guide** - Many issues are covered in Troubleshooting
2. **Read error messages** - They often tell you what's wrong
3. **GitHub Issues** - [Report bugs or ask questions](https://github.com/Aryagithubk/My_basic_laptop_agent/issues)
4. **Ollama Docs** - [ollama.ai/docs](https://ollama.ai/docs)

---

## 📚 Additional Resources

- **Ollama Models**: [ollama.ai/library](https://ollama.ai/library)
- **Python Documentation**: [docs.python.org](https://docs.python.org)
- **Project README**: [README.md](README.md)
- **Technical Docs**: [TECHNICAL.md](TECHNICAL.md)

---

## ✅ Setup Checklist

Use this to track your progress:

- [ ] Python 3.8+ installed and in PATH
- [ ] Git installed
- [ ] Ollama installed and running
- [ ] Repository cloned
- [ ] Virtual environment created
- [ ] Virtual environment activated
- [ ] Dependencies installed
- [ ] llama3.2 model downloaded
- [ ] LocalAgent runs without errors
- [ ] Test file creation works
- [ ] Test app opening works
- [ ] Test web search works

---

<div align="center">

**🎉 Congratulations! You're ready to automate your desktop with AI! 🎉**

If you found this helpful, please ⭐ star the repository!

</div>
