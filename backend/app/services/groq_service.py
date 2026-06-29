from groq import Groq
import json
import re

from app.core.config import settings

client = Groq(
    api_key=settings.GROQ_API_KEY
)


def generate_interview_question(category: str):
    prompt = f"""
    You are an experienced technical interviewer.

    Interview Category: {category}

    Ask only ONE interview question.
    Do not provide hints.
    Do not provide answers.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content


def generate_ai_response(
    category: str,
    conversation_history: list
):
    system_prompt = f"""
    You are a professional technical interviewer.

    Interview Category: {category}

    Rules:
    - Ask one question at a time.
    - Analyze the candidate answer.
    - Ask relevant follow-up questions.
    - Maintain interview context.
    - Do not provide answers.
    - Behave like a real interviewer.
    """

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    messages.extend(conversation_history)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0.7
    )

    return response.choices[0].message.content


def evaluate_interview(
    category: str,
    transcript: str
):
    prompt = f"""
You are a senior technical interviewer.

Evaluate this interview.

Category: {category}

Transcript:
{transcript}

Return ONLY valid JSON.

Format:

{{
    "technical_score": integer from 0 to 100,
    "communication_score": integer from 0 to 100,
    "confidence_score": integer from 0 to 100,
    "strengths": "",
    "weaknesses": "",
    "recommendations": "",
    "overall_feedback": ""
}}

Rules:
- technical_score: 0-100 based on technical correctness.
- communication_score: 0-100 based on clarity and explanation.
- confidence_score: 0-100 based on confidence and completeness.
- Scores MUST be integers between 0 and 100.
- Do NOT use a 1-10 scale.
- Return ONLY valid JSON.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    content = response.choices[0].message.content

    print("\n========== GROQ RESPONSE ==========")
    print(content)
    print("===================================\n")

    try:
        return json.loads(content)

    except json.JSONDecodeError:

        # Remove markdown code fences
        cleaned = content.strip()

        cleaned = cleaned.replace(
            "```json",
            ""
        )

        cleaned = cleaned.replace(
            "```",
            ""
        )

        # Extract JSON object
        match = re.search(
            r"\{.*\}",
            cleaned,
            re.DOTALL
        )

        if not match:
            raise ValueError(
                f"Could not extract JSON from Groq response:\n{content}"
            )

        json_text = match.group(0)

        return json.loads(json_text)