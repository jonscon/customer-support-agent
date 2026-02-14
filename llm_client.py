"""LLM API client for OpenRouter."""
from openai import OpenAI
from dotenv import load_dotenv
import os
import json
from typing import Dict
from config import INTENT_TAXONOMY, OPENROUTER_BASE_URL, DEFAULT_MODEL

load_dotenv()

class LLMClient:
    """Client for making LLM API calls via OpenRouter."""
    
    def __init__(self, model: str = DEFAULT_MODEL):
        """
        Initialize the LLM client.
        
        Args:
            model: Model name to use (defaults to config value)
        """
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        self.base_url = OPENROUTER_BASE_URL
        self.model = model
        self.client = OpenAI(
            base_url=self.base_url,
            api_key=self.api_key,
        )
    
    def classify_case_and_intent(self, call_data: Dict) -> Dict[str, str]:
        """
        First API call: Classify case type and determine intent.
        
        Args:
            call_data: Dictionary containing case_id, transcript, tool_calls
            
        Returns:
            Dictionary with 'case_type' and 'intent' keys
        """
        # Build taxonomy string for the prompt
        taxonomy_str = "\n".join([
            f"{case_type}: {intents}" 
            for case_type, intents in INTENT_TAXONOMY.items()
        ])
        
        system_prompt = f"""You are a customer support AI agent. Analyze the provided call transcript and tool calls.

Intent Taxonomy (case_type on left, intents on right):
{taxonomy_str}

Your task:
1. First, determine the case_type from: Technical Support, Billing, Account Management, Product Inquiry, Returns/Refunds, Other
2. Then, choose the most appropriate intent from the list associated with that case_type

Return ONLY valid JSON with keys: "case_type" and "intent". Both values should be strings.
No explanations, no markdown, just JSON."""

        user_prompt = f"""Call Information:
{json.dumps(call_data, indent=2)}

Determine the case_type and intent based on the transcript and tool calls."""

        response = self.client.chat.completions.create(
            model=self.model,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )
        
        result = json.loads(response.choices[0].message.content)
        return {
            "case_type": result.get("case_type", "Other"),
            "intent": result.get("intent", "General Inquiry")
        }
    
    def generate_summary(self, transcript: str) -> str:
        """
        Second API call: Generate a 2-3 sentence summary.
        
        Args:
            transcript: The call transcript text
            
        Returns:
            Summary string (2-3 sentences)
        """
        system_prompt = """You are a customer support call summarization agent. 
Generate a concise 2-3 sentence summary of the call transcript.
Focus on the caller's main request and the outcome of the call.

Return ONLY valid JSON with a single key "summary" containing the summary text as a string.
No explanations, no markdown, just JSON."""

        user_prompt = f"""Transcript:
{transcript}

Generate a 2-3 sentence summary."""

        response = self.client.chat.completions.create(
            model=self.model,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )
        
        result = json.loads(response.choices[0].message.content)
        return result.get("summary", "Summary not available")

