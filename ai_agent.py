"""Main entry point for customer support call processing."""
from models import CallInput, CallResult
from call_processor import CallProcessor

# Test cases
test_call = {
    "case_id": "discord_account_access",
    "transcript": "assistant: Hi! Thanks for reaching out to Discord support. How can I help you today?\nuser: Hey, I can't log into my account. I've tried resetting my password but I'm not receiving the email.\nassistant: I'm sorry to hear that. Let me help you recover your account. Can you verify the email address associated with your account?\nuser: Yeah, it's myemail@example.com. I've checked spam and everything.\nassistant: I understand. Let me send you an account recovery email with a special link that should work. You should receive it within the next few minutes.",
    "tool_calls": [
        {"name": "send_account_recovery"}
    ],
    "expected_case_type": "Account Management",
    "expected_intent": "Account Recovery",
    "expected_disposition": "account recovery sent"
}

test_call_2 = {
    "case_id": "nike_return_request",
    "transcript": "assistant: Hello! Welcome to Nike customer service. What can I help you with today?\nuser: Hi, I need to return a pair of shoes I ordered last week. They don't fit properly.\nassistant: I'd be happy to help with that return. Let me pull up your order information.\nuser: The order number is NIKE-12345. I'd like to exchange them for a size 10 instead.\nassistant: Perfect! I can process that exchange for you. However, since this involves a size change, I'll need to escalate this to our returns specialist who can handle the exchange and make sure we have the right size in stock. I'll also send you a follow-up email with the return label and next steps.",
    "tool_calls": [
        {"name": "send_followup_email"},
        {"name": "escalate_to_tier2"}
    ],
    "expected_case_type": "Returns/Refunds",
    "expected_intent": "Exchange Request",
    "expected_disposition": "escalated with followup"
}


def main():
    """Main processing function."""
    # Initialize the processor
    processor = CallProcessor()
    
    # Process test call
    call_input = CallInput(**test_call_2)
    result = processor.process_call(call_input)
    
    # Display results
    print("=" * 60)
    print("Processing Result:")
    print("=" * 60)
    print(f"Case ID: {result.case_id}")
    print(f"Case Type: {result.case_type}")
    print(f"Intent: {result.intent}")
    print(f"Summary: {result.summary}")
    print(f"Disposition: {result.disposition}")
    print("\n" + "=" * 60)
    print("Supabase Payload:")
    print("=" * 60)
    print(result.to_dict())
    
    # Uncomment when Supabase is ready:
    # from supabase_client import upsert_to_supabase
    # response = upsert_to_supabase(result.to_dict(), table_name="jonathan_test")
    # print("\nSupabase Response:")
    # print(response)


if __name__ == "__main__":
    main()