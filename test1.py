"""
Target schema:
{
"action": "search" | "answer",
"q": non-empty str # required if action == "search" 
"k": int in [1, 5] (default 3) # optional
}
"""


from typing import Any, Dict, List, Tuple

def validate_tool_call(payload: Dict[str, Any]) -> Tuple[Dict[str, Any], List[str]]:
    """
    Returns (clean, errors). 'clean' strictly follows the schema with defaults applied.
    -	Trim strings; coerce numeric strings to ints.
    -	Remove unknown keys.
    -	If action=='answer', ignore 'q' if present (no error).
    -	On fatal errors (e.g., missing/invalid 'action', or missing/empty 'q' for search), return ({}, errors).
    """
    clean = {}
    errors = []

    action = payload.get("action")
    if action is None:
        errors.append("Missing 'action'")
        return {}, errors
    
    if not isinstance(action, str):
        errors.append("'action' must be a string")
        return {}, errors
    
    action = action.strip()
    if action not in ["search", "answer"]:
        errors.append("'action' must be one of ['search', 'answer']")
        return {}, errors
    
    clean["action"] = action
     
    # Validate q
    q = payload.get("q")
    
    if action == "search":
        q = payload.get("q")
        if not isinstance(q, str) or not q.strip():
            return {}, ["'q' is required for 'search' action"]
        clean["q"] = q.strip()
    
    #validate k
    k = payload.get("k", 3)
    if isinstance(k, str):
        if k.isdigit():
            k = int(k)
        else:
            return {}, ["'k' must be an integer"]
    elif not isinstance(k, int):
        return {}, ["'k' must be an integer"]

    if not (1 <= k <= 5):
        return {}, ["'k' must be an integer in [1, 5]"]

    clean["k"] = k

    return clean, []


print(validate_tool_call({"action": "search", "q": " hello ", "k": "5"})) #({'action': 'search', 'q': 'hello', 'k': 5}, [])
print(validate_tool_call({"action": "search"})) #({}, ["'q' is required for 'search' action"])
print(validate_tool_call({"action": "answer", "q": "ignored", "k": 4})) #({'action': 'answer', 'k': 4}, [])
print(validate_tool_call({"action": "delete"})) #({}, ["'action' must be one of ['search', 'answer']"])
print(validate_tool_call({"action": "search", "q": "hi", "k": 10})) #({}, ["'k' must be an integer in [1, 5]"])


            




    

    
