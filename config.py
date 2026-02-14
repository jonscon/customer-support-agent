"""Configuration and constants for the customer support call processing system."""

# Intent Taxonomy
# Maps case_type (broad category) to list of possible intents
INTENT_TAXONOMY = {
    "Technical Support": ["Account Access", "Bug Report", "Feature Request", "Performance Issue", "Integration Help"],
    "Billing": ["Payment Issue", "Refund Request", "Subscription Change", "Invoice Question", "Payment Method Update"],
    "Account Management": ["Account Deletion", "Password Reset", "Profile Update", "Account Recovery", "Privacy Settings"],
    "Product Inquiry": ["Product Information", "Availability Check", "Size/Compatibility", "Warranty Question", "Product Comparison"],
    "Returns/Refunds": ["Return Request", "Refund Status", "Exchange Request", "Return Policy Question", "Damaged Item"],
    "Other": ["General Inquiry", "Feedback", "Escalation Request", "Document Request", "Partnership Inquiry"]
}

# Disposition mapping
# Maps tuple of tool call names (sorted) to disposition string
# Uses tuples as keys for reliable matching regardless of order
TOOL_CALL_DISPOSITIONS = {
    # Special case: combination of two tool calls
    ("escalate_to_tier2", "send_followup_email"): "escalated with followup",
    # Single tool calls
    ("create_support_ticket",): "ticket created",
    ("send_followup_email",): "followup email sent",
    ("process_refund",): "refund processed",
    ("warm_transfer",): "transferred to specialist",
    ("send_account_recovery",): "account recovery sent",
}

# OpenRouter API Configuration
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_MODEL = "arcee-ai/trinity-large-preview:free"

