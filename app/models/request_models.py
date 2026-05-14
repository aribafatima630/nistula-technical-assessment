from pydantic import BaseModel, Field
from datetime import datetime
from typing import Literal, Optional

class GuestMessageRequest(BaseModel):

    source: Literal[
        "whatsapp",
        "booking_com",
        "airbnb",
        "instagram",
        "direct"
    ]

    guest_name: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

    message: str = Field(
        ...,
        min_length=1,
        max_length=2000
    )

    timestamp: datetime

    booking_ref: Optional[str] = None

    property_id: str