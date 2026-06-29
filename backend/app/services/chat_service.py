from app.repositories.message_repository import (
    create_message,
    get_interview_messages
)

from app.repositories.interview_repository import (
    get_interview_by_id
)

from app.services.groq_service import (
    generate_ai_response
)

def process_chat(
    db,
    interview_id,
    user_message,
    user_id
):
    interview = get_interview_by_id(
        db,
        interview_id
    )

    if not interview:
        raise ValueError(
            "Interview not found"
        )

    if interview.user_id != user_id:
        raise ValueError(
        "Unauthorized access"
    )

    create_message(
        db,
        interview_id,
        "user",
        user_message
    )

    messages = get_interview_messages(
        db,
        interview_id
    )

    history = []

    for msg in messages:
        history.append(
            {
                "role": msg.role,
                "content": msg.content
            }
        )

    ai_response = generate_ai_response(
        interview.category,
        history
    )

    create_message(
    db,
    interview_id,
    "assistant",
    ai_response
)

    interview.questions_asked += 1
    db.commit()

    return ai_response