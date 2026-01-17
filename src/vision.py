import uiautomation as auto
import time

# Some uiautomation versions are noisy
try:
    auto.Logger.SetLogFile(None)
except:
    pass

def get_ui_tree(depth=3):
    """
    Inspects the currently active window and returns a simplified tree of controls.
    Returns: List of dicts {name, control_type, left, top, width, height}
    """
    try:
        # Get the focused element or the active window
        root = auto.GetFocusedControl()
        if not root:
            root = auto.GetForegroundWindow()
            
        if not root:
            return {"success": False, "error": "No active window found."}
            
        controls = []
        
        # Helper to traverse
        def traverse(element, current_depth):
            if current_depth > depth:
                return
            
            # Defensive check: ensure element is an object with properties
            if not hasattr(element, "ControlTypeName"):
                 return

            if not element.IsOffscreen:
                 # Check specific control types we care about?
                 # For now, capture anything with a Name or useful Type.
                 try:
                     name = element.Name
                     control_type = element.ControlTypeName
                 except AttributeError:
                     # If for some reason access fails
                     return
                 
                 is_interactable = control_type in ["ButtonControl", "EditControl", "HyperlinkControl", "MenuItemControl", "TabItemControl", "ListItemControl", "PaneControl", "WindowControl", "ImageControl", "GroupControl"]
                 
                 if (name and name.strip()) or is_interactable:
                     try:
                         rect = element.BoundingRectangle
                         controls.append({
                             "name": name,
                             "type": control_type,
                             "rect": [rect.left, rect.top, rect.right, rect.bottom],
                             "center": [(rect.left + rect.right)//2, (rect.top + rect.bottom)//2]
                         })
                     except:
                         pass

            # Traverse children
            try:
                child = element.GetFirstChildControl()
                while child:
                    traverse(child, current_depth + 1)
                    child = child.GetNextSiblingControl()
            except:
                pass
                
        traverse(root, 0)
        
        # Deduplicate and limit
        # Simple dedupe by name+type
        seen = set()
        unique_controls = []
        for c in controls:
            key = (c['name'], c['type'])
            if key not in seen:
                seen.add(key)
                unique_controls.append(c)
                
        return {"success": True, "controls": unique_controls[:50], "window_title": root.Name}
    except Exception as e:
        return {"success": False, "error": f"Traversal Error: {str(e)}"}

def find_element_by_name(name, control_type=None):
    """
    Finds a specific element in the active window by fuzzy name matching.
    """
    try:
        root = auto.GetForegroundWindow()
        # auto.WalkTree or similar can be slow, but let's try a search.
        # depth=5 is usually enough for most apps.
        
        found = None
        
        def traverse(element, depth):
            nonlocal found
            if found: return
            if depth > 5: return
            
        def traverse(element, depth):
            nonlocal found
            if found: return
            if depth > 5: return
            
            # Defensive check
            if not hasattr(element, "ControlTypeName"):
                return
            
            try:
                if element.Name and name.lower() in element.Name.lower():
                    if control_type:
                        if control_type.lower() in element.ControlTypeName.lower():
                            found = element
                            return
                    else:
                        found = element
                        return
            except:
                pass
            
            try:
                child = element.GetFirstChildControl()
                while child:
                    traverse(child, depth+1)
                    if found: return
                    child = child.GetNextSiblingControl()
            except:
                pass
        
        traverse(root, 0)
        
        if found:
            rect = found.BoundingRectangle
            return {
                "success": True,
                "name": found.Name,
                "rect": [rect.left, rect.top, rect.right, rect.bottom],
                "center": [(rect.left + rect.right)//2, (rect.top + rect.bottom)//2]
            }
        
        return {"success": False, "error": f"Element '{name}' not found."}
        
    except Exception as e:
        return {"success": False, "error": str(e)}
