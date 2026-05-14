-- NISTULA UNIFIED MESSAGING PLATFORM SCHEMA


-- EXTENSIONS

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

--TABLES:
-- GUESTS 

CREATE TABLE guests (

    guest_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    full_name VARCHAR(255) NOT NULL,

    email VARCHAR(255),

    phone_number VARCHAR(30),

    preferred_channel VARCHAR(50),

    total_stays INTEGER DEFAULT 0,

    notes TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- PROPERTIES

CREATE TABLE properties (

    property_id VARCHAR(50) PRIMARY KEY,

    property_name VARCHAR(255) NOT NULL,

    city VARCHAR(100),

    state VARCHAR(100),

    country VARCHAR(100),

    max_guests INTEGER,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- RESERVATIONS 

CREATE TABLE reservations (

    reservation_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    booking_reference VARCHAR(100) UNIQUE NOT NULL,

    guest_id UUID NOT NULL,

    property_id VARCHAR(50) NOT NULL,

    source_channel VARCHAR(50) NOT NULL,

    check_in_date DATE,

    check_out_date DATE,

    guest_count INTEGER,

    booking_status VARCHAR(50),

    total_amount NUMERIC(12,2),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_reservation_guest
        FOREIGN KEY (guest_id)
        REFERENCES guests(guest_id),

    CONSTRAINT fk_reservation_property
        FOREIGN KEY (property_id)
        REFERENCES properties(property_id)
);


-- CONVERSATIONS

CREATE TABLE conversations (

    conversation_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    guest_id UUID NOT NULL,

    reservation_id UUID,

    property_id VARCHAR(50) NOT NULL,

    source_channel VARCHAR(50) NOT NULL,

    conversation_status VARCHAR(50) DEFAULT 'active',

    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    last_message_at TIMESTAMP,

    CONSTRAINT fk_conversation_guest
        FOREIGN KEY (guest_id)
        REFERENCES guests(guest_id),

    CONSTRAINT fk_conversation_reservation
        FOREIGN KEY (reservation_id)
        REFERENCES reservations(reservation_id),

    CONSTRAINT fk_conversation_property
        FOREIGN KEY (property_id)
        REFERENCES properties(property_id)
);


-- AGENTS

CREATE TABLE agents (

    agent_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    full_name VARCHAR(255) NOT NULL,

    email VARCHAR(255) UNIQUE,

    role VARCHAR(50),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- MESSAGES

CREATE TABLE messages (

    message_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    conversation_id UUID NOT NULL,

    guest_id UUID NOT NULL,

    reservation_id UUID,

    source_channel VARCHAR(50) NOT NULL,

    direction VARCHAR(20) NOT NULL,
    -- inbound / outbound

    message_text TEXT NOT NULL,

    query_type VARCHAR(100),

    message_status VARCHAR(50),
    -- received / drafted / sent / failed

    ai_generated BOOLEAN DEFAULT FALSE,

    auto_sent BOOLEAN DEFAULT FALSE,

    edited_by_agent BOOLEAN DEFAULT FALSE,

    agent_id UUID,

    confidence_score NUMERIC(3,2),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_message_conversation
        FOREIGN KEY (conversation_id)
        REFERENCES conversations(conversation_id),

    CONSTRAINT fk_message_guest
        FOREIGN KEY (guest_id)
        REFERENCES guests(guest_id),

    CONSTRAINT fk_message_reservation
        FOREIGN KEY (reservation_id)
        REFERENCES reservations(reservation_id),

    CONSTRAINT fk_message_agent
        FOREIGN KEY (agent_id)
        REFERENCES agents(agent_id)
);


-- AI MESSAGE METADATA

CREATE TABLE ai_message_metadata (

    metadata_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    message_id UUID NOT NULL UNIQUE,

    ai_model VARCHAR(100),

    prompt_version VARCHAR(50),

    response_latency_ms INTEGER,

    retry_count INTEGER DEFAULT 0,

    fallback_triggered BOOLEAN DEFAULT FALSE,

    escalation_reason TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_ai_metadata_message
        FOREIGN KEY (message_id)
        REFERENCES messages(message_id)
);


-- MESSAGE AUDIT LOGS

CREATE TABLE message_audit_logs (

    audit_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    message_id UUID NOT NULL,

    event_type VARCHAR(100),
    -- created / edited / escalated / auto_sent

    event_description TEXT,

    created_by VARCHAR(100),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_audit_message
        FOREIGN KEY (message_id)
        REFERENCES messages(message_id)
);


-- INDEXES
-- Performance optimization for production workloads

CREATE INDEX idx_messages_conversation
ON messages(conversation_id);

CREATE INDEX idx_messages_guest
ON messages(guest_id);

CREATE INDEX idx_messages_created_at
ON messages(created_at);

CREATE INDEX idx_conversations_guest
ON conversations(guest_id);

CREATE INDEX idx_reservations_booking_reference
ON reservations(booking_reference);

CREATE INDEX idx_ai_metadata_message
ON ai_message_metadata(message_id);


-- DESIGN DECISIONS:

-- 1. I separated conversations and messages because a single
--    guest can send multiple messages over time across different channels.

-- 2. AI-related fields are stored in a separate table so it is
--    easier to track AI performance, retries, latency, and escalations.

-- 3. The schema supports multiple properties because the platform
--    may expand beyond a single villa in the future.

-- 4. Audit logs were added to track important actions like
--    escalations, edits by agents, and auto-sent replies.

-- 5. Reservation ID is optional because some guests may ask
--    questions before making a booking.


-- HARDEST DESIGN DECISION:

-- The hardest part was deciding whether to keep all guest
-- communication in one messages table or create a separate
-- conversations table.

-- At first, storing everything in one table looked simpler.
-- But while thinking about real usage, I realized that one
-- guest can interact through multiple channels like Instagram,
-- WhatsApp, and Booking.com over a long period of time.

-- Keeping conversations separate makes it easier to group
-- related messages together and helps later if the platform
-- adds analytics, escalation tracking, AI learning, or
-- agent handoff features.

-- Even though it adds one more table, it makes the system
-- cleaner and easier to scale in the future.

-- I wanted the schema to stay simple enough to maintain,
-- while still being flexible for future features.