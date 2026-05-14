import json
import asyncio

from anthropic import Anthropic

from app.config import settings
from app.utils.prompts import PROPERTY_CONTEXT


client = Anthropic(
    api_key=settings.ANTHROPIC_API_KEY
)


async def generate_ai_reply(normalized_message):

    max_retries = 2

    for attempt in range(max_retries + 1):

        try:

            prompt = f"""
You are an AI guest communication assistant for Nistula Luxury Villas.

Your task:
Generate a professional, warm, hospitality-focused guest reply.

You must ONLY respond in valid JSON format.

Property Context:
{PROPERTY_CONTEXT}

Guest Message Details:
Source: {normalized_message.source}
Guest Name: {normalized_message.guest_name}
Message: {normalized_message.message_text}
Query Type: {normalized_message.query_type}

Instructions:
- Be concise but warm
- Sound premium and professional
- Answer ONLY using provided property context
- Never hallucinate unavailable information
- If information is unavailable, politely say a human agent will assist
- Complaints should sound empathetic and urgent

Return ONLY this JSON format:
{{
    "drafted_reply": "..."
}}
"""

            response = await asyncio.to_thread(
                client.messages.create,
                model=settings.CLAUDE_MODEL,
                max_tokens=300,
                temperature=0.2,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            raw_response = response.content[0].text

            cleaned_response = (
                raw_response
                .strip()
                .replace("```json", "")
                .replace("```", "")
            )

            parsed_response = json.loads(cleaned_response)

            return parsed_response

        except Exception as e:

            if attempt == max_retries:

                return {
                    "drafted_reply": (
                        "Thank you for reaching out to Nistula. "
                        "Our support team will get back to you shortly."
                    ),
                    "error": str(e)
                }