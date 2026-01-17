import ollama
import json
import yaml
import os

class Planner:
    def __init__(self, config_path="config.yaml"):
        self.config = self._load_config(config_path)
        self.model_name = self.config.get("default_model", "llama3.2")
        # You could extend this to support different backends based on config

    def _load_config(self, path):
        if not os.path.exists(path):
            return {}
        with open(path, 'r') as f:
            return yaml.safe_load(f)

    def generate_plan(self, user_query, previous_context=None):
        """
        Generates a list of steps based on the user query.
        previous_context: Output/Status of previous commands to inform next steps.
        """
        
        system_prompt = """
You are a Desktop Automation Agent that converts user requests into executable action steps.

=== DECISION RULES (Priority Order) ===

1. **Creating/Writing Files** → Use CREATE_FILE
   - Keywords: "create file", "write file", "make file", "save code"
   - Examples: "create test.js", "write hello.py with code", "make config.yaml"
   
2. **Web Search** → Use WEB_SEARCH
   - Keywords: "search", "google", "find online", "look up"
   - Do NOT use OPEN_APP + browser for searches
   
3. **Typing in ALREADY OPEN Apps** → Use WRITE_TO_WINDOW
   - Keywords: "type in notepad", "write in editor"
   - Must specify app is already open or in use
   
4. **Opening Applications** → Use OPEN_APP
   - Examples: "open notepad", "launch chrome", "start calculator"

=== AVAILABLE ACTIONS ===

**File Operations:**
- CREATE_FILE: {"action": "CREATE_FILE", "path": "desktop/file.js", "content": "code here", "description": "..."}
- CREATE_DIR: {"action": "CREATE_DIR", "path": "desktop/folder", "description": "..."}

**Application Control:**
- OPEN_APP: {"action": "OPEN_APP", "app_name": "notepad", "description": "..."}
- FOCUS_WINDOW: {"action": "FOCUS_WINDOW", "app_name": "notepad", "description": "..."}

**GUI Interaction:**
- WRITE_TO_WINDOW: {"action": "WRITE_TO_WINDOW", "app_name": "notepad", "text": "hello", "description": "..."}
- READ_FROM_WINDOW: {"action": "READ_FROM_WINDOW", "app_name": "notepad", "description": "..."}
- INSPECT_WINDOW: {"action": "INSPECT_WINDOW", "description": "..."}
- CLICK_ELEMENT: {"action": "CLICK_ELEMENT", "element_name": "File", "description": "..."}
- PRESS: {"action": "PRESS", "key": "enter", "description": "..."}
- HOTKEY: {"action": "HOTKEY", "keys": ["ctrl", "s"], "description": "..."}

**Web & System:**
- WEB_SEARCH: {"action": "WEB_SEARCH", "query": "search term", "browser": "chrome", "description": "..."}
- CMD: {"action": "CMD", "command": "dir", "description": "..."}

=== PATH RESOLUTION ===
Special keywords (case-insensitive):
- "desktop" → User's Desktop folder
- "downloads" → User's Downloads folder  
- "documents" → User's Documents folder

Examples:
- "desktop/test.js" → User Desktop/test.js
- "downloads/file.txt" → User Downloads/file.txt

=== CRITICAL RULES ===
1. To CREATE files → Use CREATE_FILE (not WRITE_TO_WINDOW)
2. To SEARCH web → Use WEB_SEARCH (not OPEN_APP)
3. Return ONLY raw JSON, no markdown code blocks
4. Keep descriptions brief and clear

=== EXAMPLE REQUESTS ===

Input: "create test.js in desktop with hello world function"
Output:
{
  "plan": [
    {"action": "CREATE_FILE", "path": "desktop/test.js", "content": "function helloWorld() {\n  console.log('Hello World!');\n}\n\nhelloWorld();", "description": "Creating test.js on Desktop"}
  ]
}

Input: "open notepad and type hello"
Output:
{
  "plan": [
    {"action": "OPEN_APP", "app_name": "notepad", "description": "Opening Notepad"},
    {"action": "WRITE_TO_WINDOW", "app_name": "notepad", "text": "hello", "description": "Typing in Notepad"}
  ]
}

Input: "search for python tutorials"
Output:
{
  "plan": [
    {"action": "WEB_SEARCH", "query": "python tutorials", "description": "Searching for python tutorials"}
  ]
}
"""
        
        # Incorporate history/context if needed
        full_prompt = f"Current Working Directory: {os.getcwd()}\n"
        full_prompt += f"User Request: {user_query}\n"  # current working directory: /downloads, user request: create sample.txt in desktop folder.
        if previous_context:
            full_prompt += f"Context from previous actions: {previous_context}\n"
            # current working directory: C:\Users\User\OneDrive\Desktop\Agent_work\LocalAgent, user request: create sample.txt in desktop folder.

        try:
            # now  sending prompt to ollama having system prompt and user prompt
            response = ollama.chat(model=self.model_name, messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': full_prompt},
            ], format='json')
            
            # Parse the response
            # sample response from ollama ={ "message": {"role": "assistant", "content": "{\"plan\": [{\"action\": \"CREATE_DIR\", \"path\": \"my_folder\", \"description\": \"Creating folder\"}, {\"action\": \"CREATE_FILE\", \"path\": \"my_folder/note.txt\", \"content\": \"hello\", \"description\": \"Creating note\"}]}"
           
            if not response or 'message' not in response:
                print("Error: Invalid response from Ollama.")
                return []
            
            content = response['message'].get('content', '')
            if not content:
                print("Error: Empty response from Ollama.")
                return []
                
            try:
                plan_data = json.loads(content)
                plan = plan_data.get("plan", [])
                
                if not isinstance(plan, list):
                    print("Error: Plan is not a list. Received:", type(plan))
                    return []
                
                if not plan:
                    print("Warning: Plan is empty. The LLM may not have understood the request.")
                    
                return plan
            except json.JSONDecodeError as je:
                print(f"Error parsing JSON plan from model: {je}")
                print(f"Raw content: {content[:200]}...")  # Show first 200 chars for debugging
                return []
                
        except Exception as e:
            print(f"Error communicating with Ollama: {e}")
            print("Make sure Ollama is running with: ollama serve")
            return []
