from sqlalchemy import func

from app.models.feedback import Feedback
from app.models.interview import Interview

from app.repositories.progress_repository import (
    get_user_progress,
    create_user_progress,
    update_user_progress
)

def generate_user_analytics(
    db,
    user_id
):
    result = (
        db.query(
            func.count(Interview.id),
            func.avg(Feedback.technical_score),
            func.avg(Feedback.communication_score),
            func.avg(Feedback.confidence_score)
        )
        .join(
            Feedback,
            Feedback.interview_id == Interview.id
        )
        .filter(
            Interview.user_id == user_id
        )
        .first()
    )

    total_interviews = result[0] or 0

    avg_technical = round(result[1] or 0, 2)
    avg_communication = round(result[2] or 0, 2)
    avg_confidence = round(result[3] or 0, 2)

    progress = get_user_progress(
        db,
        user_id
    )

    if not progress:
        progress = create_user_progress(
            db,
            user_id
        )

    update_user_progress(
        db,
        progress,
        total_interviews,
        avg_technical,
        avg_communication,
        avg_confidence
    )

    return progress