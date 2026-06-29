from sqlalchemy.orm import Session

from app.models.message import Message


def create_message(
    db: Session,
    interview_id,
    role,
    content
):
    message = Message(
        interview_id=interview_id,
        role=role,
        content=content
    )

    db.add(message)
    db.commit()
    db.refresh(message)

    return message


def get_interview_messages(
    db: Session,
    interview_id
):
    return (
        db.query(Message)
        .filter(
            Message.interview_id == interview_id
        )
        .order_by(
            Message.created_at.asc()
        )
        .all()
    )


def delete_messages(
    db,
    interview_id
):
    (
        db.query(Message)
        .filter(
            Message.interview_id == interview_id
        )
        .delete()
    )