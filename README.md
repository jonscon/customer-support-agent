# Customer Support AI Agent

### This system is an AI-powered system to design to process call-center transcripts in real-time. These call center transcripts mimic a typical customer support call. The system analyzes call transcripts to classify case types, determine intent, generate summaries, and derive deterministic dispositions for downstream systems.

## Features

- **Intelligent Classification**: Uses LLM to classify calls into case types (Technical Support, Billing, Account Management, Product Inquiry, Returns/Refunds, Other).
- **Intent Detection**: Determines specific intent based on case type taxonomy
- **Automatic Summarization**: Generates concise 2-3 sentence summaries
- **Deterministic Disposition**: Rule-based disposition logic based on tool call patterns
- **Modular Architecture**: Clean separation of concerns for maintainability and testability

## Architecture

The codebase follows a modular design pattern with clear separation of concerns:

- **`config.py`** - Centralized constants and configuration (intent taxonomy, disposition mappings, API settings)
- **`models.py`** - Type-safe data models using Python dataclasses (`CallInput`, `CallResult`)
- **`disposition.py`** - Deterministic business logic for disposition mapping based on tool calls
- **`llm_client.py`** - AI API client with separated classification and summarization calls
- **`call_processor.py`** - Main orchestration workflow that coordinates all processing steps
- **`ai_agent.py`** - Entry point and test execution
- **`supabase_client.py`** - Database integration (ready for deployment when API keys are available)

## Technical Highlights

- **Type Safety**: Leverages Python dataclasses and type hints for better IDE support and error prevention
- **Separation of Concerns**: API calls split into distinct methods for classification vs. summarization, allowing independent optimization
- **Dependency Injection**: Flexible architecture allowing for easy testing and customization
- **Error Handling**: Robust handling of edge cases and API responses with sensible defaults
- **Code Quality**: Modular structure enables unit testing, mocking, and future enhancements

## Setup and Dependencies

### Prerequisites

- Python 3.8+
- OpenRouter API key
  - To create an API key, please see the [OpenRouter documentation](https://openrouter.ai/docs/api/reference/authentication) for detailed instructions (requires creation of an OpenRouter account).

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies in virtual environment:
```bash
pip install openai python-dotenv supabase
```

3. Create a `.env` file in the root directory:
```bash
OPENROUTER_API_KEY=your_openrouter_api_key_here
# SUPABASE_URL=your_supabase_url_here  # Optional, for future use
# SUPABASE_API_KEY=your_supabase_key_here  # Optional, for future use
```

4. Run the main script:
```bash
python3 ai_agent.py
```

## Usage

### Basic Usage

```python
from models import CallInput
from call_processor import CallProcessor

# Initialize processor
processor = CallProcessor()

# Create call input
call_input = CallInput(
    case_id="test1",
    transcript="assistant: Hi! Thanks for reaching out...\nuser: I can't log into my account...",
    tool_calls=[{"name": "send_account_recovery"}]
)

# Process the call
result = processor.process_call(call_input)

# Access results
print(f"Case Type: {result.case_type}")
print(f"Intent: {result.intent}")
print(f"Summary: {result.summary}")
print(f"Disposition: {result.disposition}")

# Convert to dictionary for database storage
payload = result.to_dict()
```

### Input Format

The system expects call data in the following format:

```python
{
    "case_id": "string",
    "transcript": "string (agent + caller turns)",
    "tool_calls": [
        {"name": "tool_name"}
    ]
}
```

### Output Format

The processor returns a `CallResult` object with:

- `case_id`: Unique identifier for the call
- `case_type`: Classification (Technical Support, Billing, Account Management, Product Inquiry, Returns/Refunds, Other)
- `intent`: Specific intent based on case type taxonomy
- `summary`: 2-3 sentence summary of the call
- `disposition`: Deterministic disposition based on tool calls
- `transcript`: Original transcript

## Intent Taxonomy

The system uses the following taxonomy for classification:

- **Technical Support**: Account Access, Bug Report, Feature Request, Performance Issue, Integration Help
- **Billing**: Payment Issue, Refund Request, Subscription Change, Invoice Question, Payment Method Update
- **Account Management**: Account Deletion, Password Reset, Profile Update, Account Recovery, Privacy Settings
- **Product Inquiry**: Product Information, Availability Check, Size/Compatibility, Warranty Question, Product Comparison
- **Returns/Refunds**: Return Request, Refund Status, Exchange Request, Return Policy Question, Damaged Item
- **Other**: General Inquiry, Feedback, Escalation Request, Document Request, Partnership Inquiry

## Disposition Logic

Dispositions are determined deterministically based on tool calls:

- `escalate_to_tier2` + `send_followup_email` → `escalated with followup`
- `create_support_ticket` → `ticket created`
- `send_followup_email` → `followup email sent`
- `process_refund` → `refund processed`
- `warm_transfer` → `transferred to specialist`
- `send_account_recovery` → `account recovery sent`
- Otherwise → `other`

## Example Use Cases

The system is designed to handle customer support scenarios across various B2C industries:

- **Tech/SaaS Companies** (e.g., Discord, Slack): Account access issues, bug reports, feature requests
- **E-commerce** (e.g., Nike, Amazon): Product inquiries, returns, refunds, order status
- **Subscription Services**: Billing issues, subscription changes, account management
- **General Customer Support**: Any customer service interaction requiring classification and routing

## Future Enhancements

- [ ] Supabase integration for persistent storage
- [ ] Enhanced error handling and retry logic
- [ ] Unit tests and integration tests
- [ ] Logging and monitoring
- [ ] Support for multiple languages

## Tech Stack
- Python3

## License

This project is open source and available for review and demonstration purposes.

