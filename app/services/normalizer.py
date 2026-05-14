from uuid import uuid4

from app.services.classifier import classify_query
from app.models.unified_message import UnifiedMessage


def normalize_message(payload):

    query_type = classify_query(payload.message)

    normalized_data = UnifiedMessage(
        message_id=str(uuid4()),
        source=payload.source,
        guest_name=payload.guest_name,
        message_text=payload.message,
        timestamp=payload.timestamp.isoformat(),
        booking_ref=payload.booking_ref,
        property_id=payload.property_id,
        query_type=query_type
    )

    return normalized_data