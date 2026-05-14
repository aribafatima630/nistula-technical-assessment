import re


QUERY_TYPES = {
    "pre_sales_availability": [
        "available",
        "availability",
        "vacant",
        "free on",
        "dates"
    ],

    "pre_sales_pricing": [
        "rate",
        "price",
        "pricing",
        "cost",
        "charges",
        "tariff"
    ],

    "post_sales_checkin": [
        "check in",
        "check-in",
        "wifi",
        "password",
        "checkout",
        "check out"
    ],

    "special_request": [
        "early check in",
        "early check-in",
        "late checkout",
        "airport transfer",
        "chef",
        "decoration"
    ],

    "complaint": [
        "not working",
        "bad",
        "unhappy",
        "refund",
        "issue",
        "problem",
        "unacceptable",
        "dirty"
    ],

    "general_enquiry": [
        "parking",
        "pets",
        "location",
        "pool",
        "breakfast"
    ]
}


def classify_query(message: str) -> str:

    message = message.lower()

    scores = {}

    for query_type, keywords in QUERY_TYPES.items():

        score = 0

        for keyword in keywords:

            if re.search(rf"\b{re.escape(keyword)}\b", message):
                score += 1

        scores[query_type] = score

    # Highest operational priority
    if scores.get("complaint", 0) > 0:
        return "complaint"

    # Special requests should override check-in
    if scores.get("special_request", 0) > 0:
        return "special_request"

    best_match = max(scores, key=scores.get)

    if scores[best_match] == 0:
        return "general_enquiry"

    return best_match