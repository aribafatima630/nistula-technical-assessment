from fastapi import APIRouter

from uuid import uuid4

from app.models.request_models import GuestMessageRequest
from app.models.response_models import GuestMessageResponse

from app.services.normalizer import normalize_message
from app.services.claude_service import generate_ai_reply
from app.services.action_router import determine_action

from app.services.confidence_engine import calculate_confidence

from app.utils.logger import logger

router = APIRouter()


@router.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "service": "nistula-ai-message-handler"
    }


@router.post(
    "/webhook/message",
    response_model=GuestMessageResponse
)
async def handle_guest_message(
    payload: GuestMessageRequest
):

    request_id = str(uuid4())

    logger.info(
        f"Request received | request_id={request_id}"
    )

    normalized_message = normalize_message(payload)

    logger.info(
        f"Message normalized | "
        f"request_id={request_id} | "
        f"message_id={normalized_message.message_id} | "
        f"query_type={normalized_message.query_type}"
    )

    ai_response = await generate_ai_reply(
        normalized_message
    )

    logger.info(
        f"AI reply generated | "
        f"request_id={request_id} | "
        f"message_id={normalized_message.message_id}"
    )

    confidence_score = calculate_confidence(
        query_type=normalized_message.query_type,
        drafted_reply=ai_response["drafted_reply"],
        message_text=normalized_message.message_text
    )

    action = determine_action(
        confidence_score,
        normalized_message.query_type
    )

    logger.info(
        f"Action determined | "
        f"request_id={request_id} | "
        f"message_id={normalized_message.message_id} | "
        f"action={action} | "
        f"confidence={confidence_score}"
    )

    return {
        "message_id": normalized_message.message_id,
        "query_type": normalized_message.query_type,
        "drafted_reply": ai_response["drafted_reply"],
        "confidence_score": confidence_score,
        "action": action
    }