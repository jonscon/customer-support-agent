"""Deterministic disposition logic based on tool calls."""
from typing import List, Dict
from config import TOOL_CALL_DISPOSITIONS

def determine_disposition(tool_calls: List[Dict[str, str]]) -> str:
    """
    Determine disposition based on tool calls.
    
    Args:
        tool_calls: List of tool call dictionaries with 'name' key
                   Example: [{"name": "send_followup_email"}, {"name": "escalate_to_tier2"}]
        
    Returns:
        Disposition string, defaults to 'other' if no match found
    """
    if not tool_calls:
        return "other"
    
    # Extract tool names and sort for consistent matching
    # Sorting ensures order doesn't matter (e.g., "A + B" same as "B + A")
    tool_names = tuple(sorted([tc["name"] for tc in tool_calls]))
    
    # Check for exact match in disposition mapping
    if tool_names in TOOL_CALL_DISPOSITIONS:
        return TOOL_CALL_DISPOSITIONS[tool_names]
    
    # If no exact match found, return "other"
    return "other"

