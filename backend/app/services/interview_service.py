from app.repositories.interview_repository import (
    create_interview,
    get_user_interviews,
    get_interview_by_id
)

from app.services.groq_service import (
    generate_interview_question
)

from app.repositories.feedback_repository import (
    delete_feedback
)

from app.repositories.message_repository import (
    delete_messages,
    create_message
)

from app.repositories.interview_repository import (
    get_interview_by_id,
    delete_interview
)


def start_interview(
    db,
    user_id,
    category
):
    interview = create_interview(
        db,
        user_id,
        category
    )

    question = generate_interview_question(
        category
    )

    create_message(
        db,
        interview.id,
        "assistant",
        question
    )

    return {
        "interview": interview,
        "first_question": question
    }


def list_interviews(
    db,
    user_id
):
    return get_user_interviews(
        db,
        user_id
    )


def fetch_interview(
    db,
    interview_id
):
    return get_interview_by_id(
        db,
        interview_id
    )

def remove_interview(
    db,
    interview_id,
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

    # Delete feedback first
    delete_feedback(
        db,
        interview_id
    )

    # Delete all messages
    delete_messages(
        db,
        interview_id
    )

    # Finally delete interview
    delete_interview(
        db,
        interview
    )

    return {
        "message": "Interview deleted successfully"
    }