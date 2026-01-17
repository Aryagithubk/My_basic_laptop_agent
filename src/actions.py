import subprocess
import os
import shutil
import platform

import webbrowser
import utils

APP_ALIASES = {
    "paint": "mspaint",
    "calc": "calc",
    "calculator": "calc",
    "notepad": "notepad",
    "edge": "msedge",
    "chrome": "chrome",
    "chrom": "chrome", "crhome": "chrome", # Typos
    "firefox": "firefox",
    "brave": "brave",
    "word": "winword", "msword": "winword",
    "excel": "excel", "msexcel": "excel",
    "powerpoint": "powerpnt", "mspowerpoint": "powerpnt",
    "explorer": "explorer",
    # Code editors
    "vscode": "code",
    "vs code": "code",
    "visual studio code": "code",
    "code": "code",
    "code editor": "code",
    "sublime": "sublime_text",
    "atom": "atom",
    "notepad++": "notepad++",
    "notepadplusplus": "notepad++"
}

def run_cmd(command):
    """Runs a shell command and returns the output."""
    print(f"Executing: {command}")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            return {"success": True, "stdout": result.stdout.strip()}
        else:
            return {"success": False, "stdout": result.stdout.strip(), "stderr": result.stderr.strip(), "returncode": result.returncode}
    except Exception as e:
        return {"success": False, "error": str(e)}

def open_app(app_name, force_new=True):
    """Attempts to open an application. force_new tries to open a new instance."""
    if not app_name:
        return {"success": False, "error": "App name is required for OPEN_APP action"}
    
    try:
        # Check for aliases
        exe_name = APP_ALIASES.get(app_name.lower(), app_name)
        
        flags = ""
        if force_new:
            if "chrome" in exe_name or "msedge" in exe_name:
                flags = "--new-window"
            # Notepad opens new by default on run, but let's be safe
            
        # On Windows, 'start' is robust. We use title "" to avoid issues.
        if flags:
            cmd = f'start "" "{exe_name}" {flags}'
        else:
            cmd = f'start "" "{exe_name}"'
            
        subprocess.run(cmd, shell=True, check=True)
        return {"success": True, "message": f"Attempted to launch {exe_name} (requested: {app_name})"}
    except Exception as e:
        return {"success": False, "error": f"Failed to open app '{app_name}': {str(e)}"}

def create_file(path, content=""):
    """Creates a file with content using smart path resolution."""
    if not path:
        return {"success": False, "error": "Path is required for CREATE_FILE action"}
    
    try:
        full_path = utils.smart_path(path)
        
        # Ensure parent dir exists
        parent_dir = os.path.dirname(full_path)
        if parent_dir:  # Only create if there's a parent directory
            os.makedirs(parent_dir, exist_ok=True)
        
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content if content else "")
        return {"success": True, "message": f"Created file at {full_path}"}
    except Exception as e:
        return {"success": False, "error": f"Failed to create file: {str(e)}"}

def create_directory(path):
    """Creates a directory using smart path resolution."""
    if not path:
        return {"success": False, "error": "Path is required for CREATE_DIR action"}
    
    try:
        full_path = utils.smart_path(path)
        
        if os.path.isdir(full_path):
            return {"success": True, "message": f"Directory already exists at {full_path}"}

        os.makedirs(full_path, exist_ok=True)
        return {"success": True, "message": f"Created directory at {full_path}"}
    except Exception as e:
        return {"success": False, "error": f"Failed to create directory: {str(e)}"}

def web_search(query, browser=None):
    """Performs a web search using the webbrowser module."""
    url = f"https://www.google.com/search?q={query}"
    
    try:
        if not browser:
             webbrowser.open(url)
             return {"success": True, "message": f"Opened default browser for '{query}'"}
        
        # Try to get specific browser controller
        # Common keys: 'google-chrome', 'firefox', 'windows-default', 'edge'
        # Windows specifics can be tricky with webbrowser.get().
        # Often it's safer to just launch the exe with the URL if specific browser needed.
        
        exe_name = APP_ALIASES.get(browser.lower(), browser)
        
        # Try launching via subprocess for specific browser to force it
        # This works if the browser is in PATH or alias maps to a valid command like 'msedge'
        try:
            cmd = f'start "" "{exe_name}" "{url}"'
            subprocess.run(cmd, shell=True, check=True)
            return {"success": True, "message": f"Opened {browser} for '{query}'"}
        except:
             # Fallback to default
             webbrowser.open(url)
             return {"success": True, "message": f"Could not force {browser}, opened default for '{query}'"}
             
    except Exception as e:
        return {"success": False, "error": str(e)}
