import os
import re

def smart_path(input_path):
    """
    Resolves paths based on user intent.
    - 'downloads', 'desktop', 'documents': Maps to user's system folders.
    - '/localagent/...': Maps to the project root.
    - Relative paths: Maps to the current working directory.
    - User expansion (~): Supported.
    """
    if not input_path:
        return os.getcwd()

    # Normalize the path first
    # Remove common prefixes like './', 'in ', 'to ', etc.
    normalized = input_path.strip()
    normalized = re.sub(r'^(in\s+|to\s+|at\s+)', '', normalized, flags=re.IGNORECASE)
    normalized = normalized.lstrip('./\\')
    
    # Check if this is a special folder keyword (possibly with subdirs)
    input_lower = normalized.lower()
    user_home = os.path.expanduser("~")
    
    # SYSTEM FOLDERS - handle both exact match and paths starting with these keywords
    special_folders = {
        'downloads': os.path.join(user_home, "Downloads"),
        'download': os.path.join(user_home, "Downloads"),
        'desktop': os.path.join(user_home, "Desktop"),
        'documents': os.path.join(user_home, "Documents"),
        'document': os.path.join(user_home, "Documents"),
    }
    
    # Check if the path starts with a special folder keyword
    for keyword, folder_path in special_folders.items():
        if input_lower == keyword:
            # Exact match - return the folder itself
            return folder_path
        elif input_lower.startswith(keyword + '/') or input_lower.startswith(keyword + '\\'):
            # Path like "desktop/test.js" -> join with actual desktop folder
            remaining_path = normalized[len(keyword):].lstrip('/\\')
            return os.path.join(folder_path, remaining_path)
    
    # PROJECT RELATIVE PATHS
    project_root = os.path.dirname(os.path.abspath(__file__))
    
    if input_lower.startswith("/localagent") or input_lower.startswith("\\localagent"):
        # Strip the prefix and join with project root
        clean_path = normalized[11:].lstrip("/\\")
        return os.path.join(project_root, clean_path)

    # USER EXPANSION
    expanded_path = os.path.expanduser(normalized)
    
    # ABSOLUTE PATHS
    if os.path.isabs(expanded_path):
        return expanded_path
        
    # RELATIVE PATHS (Default)
    # Default to current working directory
    return os.path.abspath(os.path.join(os.getcwd(), expanded_path))
