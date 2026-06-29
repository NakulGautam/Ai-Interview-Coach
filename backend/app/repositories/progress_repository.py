from app.models.user_progress import UserProgress


def get_user_progress(
    db,
    user_id
):
    return (
        db.query(UserProgress)
        .filter(UserProgress.user_id == user_id)
        .first()
    )


def create_user_progress(
    db,
    user_id
):
    progress = UserProgress(
        user_id=user_id
    )

    db.add(progress)
    db.commit()
    db.refresh(progress)

    return progress


def update_user_progress(
    db,
    progress,
    total_interviews,
    technical_score,
    communication_score,
    confidence_score
):
    progress.total_interviews = total_interviews
    progress.average_technical_score = technical_score
    progress.average_communication_score = communication_score
    progress.average_confidence_score = confidence_score

    db.commit()
    db.refresh(progress)

    return progress