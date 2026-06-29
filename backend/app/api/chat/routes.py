from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.api.dependencies import (
    get_current_user
)

from app.schemas.chat import ChatRequest

from app.services.chat_service import (
    process_chat
)

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post("/message")
def send_message(
    payload: ChatRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    response = process_chat(
        db,
        payload.interview_id,
        payload.message,
        current_user.id
    )

    return {
        "response": response
    }