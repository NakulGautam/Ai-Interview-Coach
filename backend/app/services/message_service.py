from app.repositories.message_repository import (
    create_message,
    get_interview_messages
)


def save_message(
    db,
    interview_id,
    role,
    content
):
    return create_message(
        db,
        interview_id,
        role,
        content
    )


def fetch_messages(
    db,
    interview_id
):
    return get_interview_messages(
        db,
        interview_id
    )