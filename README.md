# Nistula AI Messaging Platform
Backend system built for the Nistula technical assessment.

This project simulates a real-world hospitality messaging workflow where guest messages from multiple channels are received, normalized into a unified format, processed using AI, and routed based on confidence and operational risk.

# The system is designed with production-oriented thinking in mind:

- structured request validation
- unified message handling
- AI-generated replies
- confidence-based routing
- escalation workflows
- database schema for long-term scalability

# Features
- FastAPI backend with async API handling
- Unified guest message normalization
- Multi-channel support
  - WhatsApp
  - Airbnb
  - Booking.com
  - Instagram
  - Direct
- AI-generated guest replies using Claude API
- Query classification engine
- Confidence scoring engine
- Intelligent action routing
- Structured error handling
- Logging support
- PostgreSQL production-ready schema
- Swagger API documentation

# Project Structure

app/
│
├── models/
│   ├── request_models.py
│   ├── response_models.py
│   └── unified_message.py
│
├── routes/
│   └── webhook.py
│
├── services/
│   ├── classifier.py
│   ├── normalizer.py
│   ├── claude_service.py
│   ├── confidence_engine.py
│   └── action_router.py
│
├── middleware/
│   └── error_handler.py
│
├── utils/
│   ├── prompts.py
│   └── logger.py
│
├── config.py
└── main.py

schema.sql
thinking.md
requirements.txt
.env.example
README.md

# System Flow
1. Guest message is received through /webhook/message
2. Payload is validated using Pydantic
3. Message is normalized into a unified schema
4. Query type is classified
5. Claude generates a draft reply using property context
6. Confidence score is calculated
7. System decides:
    auto_send
    agent_review
    escalate
8. Structured response is returned

# Supported Query Types
    Query Type	                                       Example
pre_sales_availability	                       Villa availability questions
pre_sales_pricing	                           Pricing or rate questions
post_sales_checkin	                           WiFi, check-in, check-out
special_request	Early                          check-in, airport transfer
complaint	                                   AC issue, refund request
general_enquiry	                               Pets, parking, facilities


# Confidence Scoring Logic

The system uses deterministic confidence scoring instead of AI-generated confidence values to keep routing decisions predictable and operationally safe.

A base confidence score of 0.75 is assigned to every response and adjusted using predefined business rules based on query type and response quality.

- Availability, pricing, and check-in queries receive higher confidence because they rely on structured property data.
- Special requests receive slightly lower confidence due to operational dependency.
- Complaints receive significantly lower confidence because they require human judgement and escalation handling.

The system also reduces confidence if the AI reply contains uncertainty phrases such as “might”, “possibly”, or “not sure”.

Routing logic:

- Above 0.85 → auto_send
- Between 0.60 - 0.85 → agent_review
- Below 0.60 → escalate

This approach balances fast automation for low-risk queries while ensuring sensitive situations remain under human supervision.

# Query Classification Logic

The classifier uses keyword-based intent detection with operational priority handling.

- Example:

Complaint intents override all other categories
Special requests are prioritized above normal check-in queries

This was added to handle overlapping intents such as:

    “Can you arrange early check-in?”

which should be treated as a special request instead of a standard informational query.

# API Endpoint

- POST /webhook/message

Example Request:

{
  "source": "whatsapp",
  "guest_name": "Ananya Kapoor",
  "message": "The AC is not working properly and we have elderly guests staying with us. Please resolve this urgently.",
  "timestamp": "2026-05-05T23:45:00Z",
  "booking_ref": "NIS-2024-3012",
  "property_id": "villa-b1"
}

Example Response:

{
  "message_id": "55f9790b-1f74-4512-8f4f-fd242cbd77bc",
  "query_type": "complaint",
  "drafted_reply": "Hi Ananya, I’m very sorry about the AC issue, especially with elderly guests staying at the villa. I’ve marked this as urgent and immediately escalated it to our support team for quick assistance. A team member will contact you shortly to help resolve this as soon as possible.",
  "confidence_score": 0.4,
  "action": "escalate"
}

# Error Handling

The project includes:

- global exception handling
- request validation
- structured fallback responses
- Claude API retry handling
- safe fallback reply if AI generation fails

Validation failures return proper HTTP 422 responses.
Unexpected server issues return structured HTTP 500 responses.

# Database Design

The PostgreSQL schema was designed to support:

- unified guest profiles
- multi-channel conversations
- AI metadata tracking
- agent actions
- escalation workflows
- future multi-property scaling


# The API was manually tested using Swagger UI with multiple scenarios:

- Availability enquiry
- Pricing enquiry
- Complaint escalation
- Check-in questions
- Special requests
- Validation failures
- Unsupported source handling

# Setup Instructions

1. Clone Repository
git clone https://github.com/aribafatima630/nistula-technical-assessment.git
cd nistula-technical-assessment

2. Create Virtual Environment
- Windows
python -m venv venv
venv\Scripts\activate

- Mac/Linux
python3 -m venv venv
source venv/bin/activate

3. Install Dependencies
pip install -r requirements.txt

4. Configure Environment Variables
Create .env

ANTHROPIC_API_KEY=your_api_key
CLAUDE_MODEL=claude-sonnet-4-20250514
APP_ENV=development

5. Run Server
uvicorn app.main:app --reload

# Server runs on:

http://127.0.0.1:8000

# Swagger docs:

http://127.0.0.1:8000/docs

# Future Improvements

With more time, I would add:

- PostgreSQL integration using SQLAlchemy
- Background job queues
- Real WhatsApp/Instagram integrations
- Authentication and role-based access
- Docker deployment
- Automated unit and integration testing

# Tech Stack
- Python
- FastAPI
- Pydantic
- PostgreSQL
- Anthropic Claude API
- Uvicorn

# Author
Ariba Fatima