from app.repositories.message_repository import (
    get_interview_messages
)

from app.repositories.interview_repository import (
    get_interview_by_id
)

from app.repositories.feedback_repository import (
    create_feedback
)

from app.services.groq_service import (
    evaluate_interview
)


def generate_feedback(
    db,
    interview_id
):
    interview = get_interview_by_id(
        db,
        interview_id
    )

    messages = get_interview_messages(
        db,
        interview_id
    )

    transcript = ""

    for msg in messages:
        transcript += (
            f"{msg.role}: {msg.content}\n"
        )

    result = evaluate_interview(
        interview.category,
        transcript
    )

    feedback = create_feedback(
        db,
        interview_id,
        result["technical_score"],
        result["communication_score"],
        result["confidence_score"],
        result["strengths"],
        result["weaknesses"],
        result["recommendations"],
        result["overall_feedback"]
    )

    return feedback