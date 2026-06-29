from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.api.dependencies import get_current_user

from app.models.user import User

from app.schemas.feedback import FeedbackResponse

from app.schemas.interview import (
    CreateInterviewRequest
)

from app.services.interview_service import (
    start_interview,
    list_interviews,
    fetch_interview
)

from app.services.feedback_service import (
    generate_feedback
)

from app.services.interview_service import (
    remove_interview
)

from datetime import datetime

router = APIRouter(
    prefix="/interviews",
    tags=["Interviews"]
)


@router.post("")
def create_interview(
    payload: CreateInterviewRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    result = start_interview(
        db,
        current_user.id,
        payload.category
)

    interview = result["interview"]

    return {
        "interview_id": str(interview.id),
        "category": interview.category,
        "status": interview.status,
        "first_question": result["first_question"]
    }


@router.get("")
def get_interviews(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    interviews = list_interviews(
        db,
        current_user.id
    )

    return interviews


@router.get("/{interview_id}")
def get_interview(
    interview_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    interview = fetch_interview(
        db,
        interview_id
    )

    if not interview:
        raise HTTPException(
            status_code=404,
            detail="Interview not found"
        )

    return interview


@router.post("/{interview_id}/complete",
    response_model=FeedbackResponse)
def complete_interview(
    interview_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    interview = fetch_interview(
        db,
        interview_id
)
    

    if not interview:
        raise HTTPException(
            status_code=404,
            detail="Interview not found"
        )

    
    if interview.status == "COMPLETED":
        raise HTTPException(
        status_code=400,
        detail="Interview already completed"
    )

    feedback = generate_feedback(
        db,
        interview_id
    )

    interview.status = "COMPLETED"
    interview.completed_at = datetime.utcnow()

    db.commit()

    return feedback

@router.delete("/{interview_id}")
def delete_interview_route(
    interview_id: str,
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db)
):

    print("Interview ID:", interview_id)
    print("Current User:", current_user.id)
    
    return remove_interview(
        db,
        interview_id,
        current_user.id
    )