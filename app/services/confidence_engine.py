def calculate_confidence(
    query_type: str,
    drafted_reply: str,
    message_text: str
):

    confidence = 0.75

    # Strong deterministic queries
    if query_type in [
        "pre_sales_availability",
        "pre_sales_pricing",
        "post_sales_checkin"
    ]:
        confidence += 0.15

    # Medium confidence operational requests
    if query_type == "special_request":
        confidence -= 0.10

    # High-risk complaints
    if query_type == "complaint":
        confidence -= 0.35

    uncertain_phrases = [
        "might",
        "may",
        "possibly",
        "not sure",
        "human agent"
    ]

    if any(
        phrase in drafted_reply.lower()
        for phrase in uncertain_phrases
    ):
        confidence -= 0.20

    confidence = max(0.0, min(confidence, 1.0))

    return round(confidence, 2)