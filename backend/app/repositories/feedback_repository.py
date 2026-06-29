from app.models.feedback import Feedback


def create_feedback(
    db,
    interview_id,
    technical_score,
    communication_score,
    confidence_score,
    strengths,
    weaknesses,
    recommendations,
    overall_feedback
):

    feedback = Feedback(
        interview_id=interview_id,
        technical_score=technical_score,
        communication_score=communication_score,
        confidence_score=confidence_score,
        strengths=strengths,
        weaknesses=weaknesses,
        recommendations=recommendations,
        overall_feedback=overall_feedback
    )

    db.add(feedback)
    db.commit()
    db.refresh(feedback)

    return feedback


def delete_feedback(
    db,
    interview_id
):
    feedback = (
        db.query(Feedback)
        .filter(
            Feedback.interview_id == interview_id
        )
        .first()
    )

    if feedback:
        db.delete(feedback)
        db.commit()