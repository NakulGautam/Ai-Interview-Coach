from sqlalchemy.orm import Session

from app.models.interview import Interview


def create_interview(
    db: Session,
    user_id,
    category: str
):
    interview = Interview(
        user_id=user_id,
        category=category
    )

    db.add(interview)
    db.commit()
    db.refresh(interview)

    return interview


def get_user_interviews(
    db: Session,
    user_id
):
    return (
        db.query(Interview)
        .filter(
            Interview.user_id == user_id
        )
        .order_by(
            Interview.started_at.desc()
        )
        .all()
    )


def get_interview_by_id(
    db: Session,
    interview_id
):
    return (
        db.query(Interview)
        .filter(
            Interview.id == interview_id
        )
        .first()
    )

def delete_interview(
    db,
    interview
):
    db.delete(interview)
    db.commit()