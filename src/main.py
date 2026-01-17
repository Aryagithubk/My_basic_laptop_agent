import planner
import executor
from colorama import Fore, Style, init
import sys

# Initialize colorama
init(autoreset=True)

def main():
    print(f"{Fore.GREEN}Welcome to LocalAgent (Ollama-powered)")
    print(f"{Fore.CYAN}Type 'exit' or 'quit' to close.")
    
    agent_planner = planner.Planner()
    agent_executor = executor.Executor()
    
    previous_context = ""
    
    while True:
        try:
            user_input = input(f"\n{Fore.WHITE}User (LocalAgent)> ").strip()
            if user_input.lower() in ['exit', 'quit']:
                break
                
            if not user_input:
                continue
                
            print(f"{Fore.YELLOW}Thinking...")
            
            # Generate plan
            plan = agent_planner.generate_plan(user_input, previous_context)
            
            if not plan:
                print(f"{Fore.RED}Could not generate a plan. Ensure Ollama is running.")
                continue
                
            # Execute plan
            execution_log = agent_executor.execute_plan(plan)
            
            # Update context for next turn
            previous_context = execution_log
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"{Fore.RED}An error occurred: {e}")

if __name__ == "__main__":
    main()
