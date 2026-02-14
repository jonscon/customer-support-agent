"""Main call processing workflow."""
from typing import Optional
from models import CallInput, CallResult
from llm_client import LLMClient
from disposition import determine_disposition

class CallProcessor:
    """Processes customer support call transcripts."""
    
    def __init__(self, llm_client: Optional[LLMClient] = None):
        """
        Initialize the call processor.
        
        Args:
            llm_client: Optional LLMClient instance. If None, creates a new one.
        """
        self.llm_client = llm_client or LLMClient()
    
    def process_call(self, call_input: CallInput) -> CallResult:
        """
        Process a call and return structured result.
        
        Args:
            call_input: CallInput dataclass with call information
            
        Returns:
            CallResult dataclass with all processed information
        """
        # Step 1: Determine disposition from tool calls (deterministic logic)
        disposition = determine_disposition(call_input.tool_calls)
        
        # Step 2: First API call - Classify case type and intent
        classification = self.llm_client.classify_case_and_intent({
            "case_id": call_input.case_id,
            "transcript": call_input.transcript,
            "tool_calls": call_input.tool_calls
        })
        
        # Step 3: Second API call - Generate summary
        summary = self.llm_client.generate_summary(call_input.transcript)
        
        # Step 4: Build and return result
        return CallResult(
            case_id=call_input.case_id,
            case_type=classification["case_type"],
            intent=classification["intent"],
            summary=summary,
            disposition=disposition,
            transcript=call_input.transcript
        )

