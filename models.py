"""Data models for call processing."""
from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class CallInput:
    """Input structure for call processing."""
    case_id: str
    transcript: str
    tool_calls: List[Dict[str, str]]
    expected_case_type: Optional[str] = None
    expected_intent: Optional[str] = None
    expected_disposition: Optional[str] = None

@dataclass
class CallResult:
    """Result structure from call processing."""
    case_id: str
    case_type: str
    intent: str
    summary: str
    disposition: str
    transcript: str
    status: str = "success"
    
    def to_dict(self) -> dict:
        """Convert to dictionary for Supabase payload."""
        return {
            "case_id": self.case_id,
            "case_type": self.case_type,
            "intent": self.intent,
            "summary": self.summary,
            "disposition": self.disposition,
            "transcript": self.transcript
        }

