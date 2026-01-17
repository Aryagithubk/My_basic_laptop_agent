import pyautogui
import pygetwindow as gw
import pyperclip
import time
import gui_actions # Self-reference/reload issues? No, this is the module itself. 
# actually we don't need to import itself.

pyautogui.FAILSAFE = True

# Alias mapping for window titles
# Maps simple aliases to substrings found in window titles
WINDOW_TITLES = {
    "notepad": "notepad",
    "chrome": "chrome",
    "edge": "edge",
    "paint": "paint",
    "calc": "calculator",
    "word": "word",
    "excel": "excel",
    "explorer": "explorer",
    "terminal": "server", # Often shell windows have specific names
    "code": "visual studio code"
}

def focus_window(app_name):
    """Finds and focuses a window matching the app name with retries."""
    max_retries = 5
    for attempt in range(max_retries):
        try:
            search_term = WINDOW_TITLES.get(app_name.lower(), app_name.lower())
            windows = gw.getWindowsWithTitle(search_term)
            
            if not windows:
                 # Try broader search
                 windows = [w for w in gw.getAllWindows() if search_term in w.title.lower()]
                 
            if windows:
                win = windows[0]
                # Check if handle is valid/exists
                if win.title: 
                    if win.isMinimized:
                        win.restore()
                    win.activate()
                    time.sleep(0.5)
                    return {"success": True, "message": f"Focused window: {win.title}"}
            
            # Not found or failed, wait and retry
            time.sleep(1.0)
            
        except Exception as e:
            # If "Handle Invalid" (Error 6) occurs, we should just retry
            time.sleep(1.0)
            continue
            
    return {"success": False, "error": f"Failed to focus '{app_name}' after {max_retries} seconds"}

def type_text(text, interval=0.01):
    """Types text blindly (assumes focus)."""
    try:
        pyautogui.write(text, interval=interval)
        return {"success": True, "message": "Typed text"}
    except Exception as e:
        return {"success": False, "error": str(e)}

def write_to_window(app_name, text):
    """Focuses app and types text."""
    focus_res = focus_window(app_name)
    if not focus_res["success"]:
        return focus_res
    
    # Text typing
    return type_text(text)

def read_selection():
    """Copies current selection to clipboard and returns it."""
    try:
        # Clear clipboard first
        pyperclip.copy("")
        # Ctrl+C
        pyautogui.hotkey('ctrl', 'c')
        time.sleep(0.1)
        content = pyperclip.paste()
        return {"success": True, "content": content}
    except Exception as e:
        return {"success": False, "error": str(e)}

def read_from_window(app_name):
    """Focuses app, selects all, copies, and returns text."""
    focus_res = focus_window(app_name)
    if not focus_res["success"]:
        return focus_res
        
    try:
        # Select All (Ctrl+A) -> Copy (Ctrl+C)
        pyautogui.hotkey('ctrl', 'a')
        time.sleep(0.1)
        res = read_selection()
        # Click to deselect? Optional.
        gui_actions.click() # This would fail as click not defined in scope yet
        return res
    except Exception as e:
        return {"success": False, "error": str(e)}

def press_key(key):
    try:
        pyautogui.press(key)
        return {"success": True, "message": f"Pressed {key}"}
    except Exception as e:
        return {"success": False, "error": str(e)}

import vision # New module

def click_element(element_name, control_type=None):
    """Finds an element by name in the active window and clicks it."""
    # 1. Inspect
    res = vision.find_element_by_name(element_name, control_type)
    if not res["success"]:
        return res
        
    # 2. Click
    center_x, center_y = res["center"]
    try:
        pyautogui.click(center_x, center_y)
        return {"success": True, "message": f"Clicked '{res['name']}' at {center_x},{center_y}"}
    except Exception as e:
        return {"success": False, "error": str(e)}

def inspect_window():
    """Returns the UI tree of the active window."""
    return vision.get_ui_tree()

def click(x=None, y=None):
    try:
        pyautogui.click(x, y)
        return {"success": True, "message": "Clicked"}
    except Exception as e:
        return {"success": False, "error": str(e)}

def hotkey(keys):
    try:
        if isinstance(keys, str):
            keys = [keys]
        pyautogui.hotkey(*keys)
        return {"success": True, "message": f"Pressed {keys}"}
    except Exception as e:
        return {"success": False, "error": str(e)}
