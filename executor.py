from colorama import Fore, Style, init
import actions
import gui_actions

# Initialize colorama
init(autoreset=True)

class Executor:
    def __init__(self):
        self.auto_mode = False

    def execute_plan(self, plan):
        """
        Executes a list of steps with user permission.
        Returns a context summary of execution.
        """
        results = []
        self.auto_mode = False # Reset auto mode for each new plan
        
        print(f"\n{Fore.CYAN}--- Execution Plan ({len(plan)} steps) ---")
        
        for i, step in enumerate(plan):
            print(f"\n{Fore.YELLOW}Step {i+1}: {step.get('description', 'Unknown Action')}")
            print(f"{Fore.BLUE}Action: {step.get('action')} | Details: {step}")
            
            if not self.auto_mode:
                choice = self._get_permission()
                if choice == 'stop':
                    print(f"{Fore.RED}Execution stopped by user.")
                    break
                elif choice == 'no':
                    print(f"{Fore.MAGENTA}Skipping step.")
                    results.append(f"Step {i+1} Skipped by user.")
                    continue
                elif choice == 'auto':
                    self.auto_mode = True
                    print(f"{Fore.GREEN}Auto-mode enabled for remaining steps.")
            
            # Execute
            try:
                result = self._run_step(step)
                status_color = Fore.GREEN if result.get("success") else Fore.RED
                print(f"{status_color}Result: {result}")
                results.append(f"Step {i+1} Result: {result}")
                
                # Critical Error Stop: If opening an app fails, everything else will fail too.
                if not result.get("success", True) and step.get("action") == "OPEN_APP":
                    print(Fore.RED + "Critical Error: Failed to open application. Aborting plan.")
                    results.append("Execution Aborted due to critical failure.")
                    break
                
            except Exception as e:
                print(f"{Fore.RED}Error executing step: {e}")
                results.append(f"Step {i+1} Error: {str(e)}")
        
        return "\n".join(results)

    def _get_permission(self):
        while True:
            response = input(f"{Fore.WHITE}Execute this step? [Y]es / [N]o / [S]top / [A]uto: ").lower().strip()
            if response in ['y', 'yes', '']:
                return 'yes'
            if response in ['n', 'no']:
                return 'no'
            if response in ['s', 'stop']:
                return 'stop'
            if response in ['a', 'auto']:
                return 'auto'

    def _run_step(self, step):
        action_type = step.get("action", "").upper()
        
        # OS Actions
        if action_type == "CMD":
            command = step.get("command")
            if not command:
                return {"success": False, "error": "Missing 'command' parameter for CMD action"}
            return actions.run_cmd(command)
            
        elif action_type == "OPEN_APP":
            app_name = step.get("app_name")
            if not app_name:
                return {"success": False, "error": "Missing 'app_name' parameter for OPEN_APP action"}
            return actions.open_app(app_name)
            
        elif action_type == "CREATE_FILE":
            path = step.get("path")
            if not path:
                return {"success": False, "error": "Missing 'path' parameter for CREATE_FILE action"}
            return actions.create_file(path, step.get("content", ""))
            
        elif action_type == "CREATE_DIR":
            path = step.get("path")
            if not path:
                return {"success": False, "error": "Missing 'path' parameter for CREATE_DIR action"}
            return actions.create_directory(path)
            
        elif action_type == "WEB_SEARCH":
            query = step.get("query")
            if not query:
                return {"success": False, "error": "Missing 'query' parameter for WEB_SEARCH action"}
            return actions.web_search(query, step.get("browser"))

        # GUI Actions
        elif action_type == "FOCUS_WINDOW":
            app_name = step.get("app_name")
            if not app_name:
                return {"success": False, "error": "Missing 'app_name' parameter for FOCUS_WINDOW action"}
            return gui_actions.focus_window(app_name)
            
        elif action_type == "WRITE_TO_WINDOW":
            app_name = step.get("app_name")
            text = step.get("text")
            if not app_name:
                return {"success": False, "error": "Missing 'app_name' parameter for WRITE_TO_WINDOW action"}
            if text is None:  # Allow empty string but not None
                return {"success": False, "error": "Missing 'text' parameter for WRITE_TO_WINDOW action"}
            return gui_actions.write_to_window(app_name, text)
             
        elif action_type == "READ_FROM_WINDOW":
            app_name = step.get("app_name")
            if not app_name:
                return {"success": False, "error": "Missing 'app_name' parameter for READ_FROM_WINDOW action"}
            return gui_actions.read_from_window(app_name)

        elif action_type == "INSPECT_WINDOW":
            return gui_actions.inspect_window()

        elif action_type == "CLICK_ELEMENT":
            element_name = step.get("element_name")
            if not element_name:
                return {"success": False, "error": "Missing 'element_name' parameter for CLICK_ELEMENT action"}
            return gui_actions.click_element(element_name, step.get("control_type"))
             
        elif action_type == "TYPE":
            text = step.get("text")
            if text is None:
                return {"success": False, "error": "Missing 'text' parameter for TYPE action"}
            return gui_actions.type_text(text)
            
        elif action_type == "PRESS":
            key = step.get("key")
            if not key:
                return {"success": False, "error": "Missing 'key' parameter for PRESS action"}
            return gui_actions.press_key(key)
            
        elif action_type == "HOTKEY":
            keys = step.get("keys")
            if not keys:
                return {"success": False, "error": "Missing 'keys' parameter for HOTKEY action"}
            return gui_actions.hotkey(keys)
            
        elif action_type == "CLICK":
            return gui_actions.click(step.get("x"), step.get("y"))
            
        else:
            return {"success": False, "error": f"Unknown action type: {action_type}"}
