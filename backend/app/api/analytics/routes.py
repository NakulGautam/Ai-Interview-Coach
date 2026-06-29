from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.api.dependencies import get_current_user

from app.models.user import User

from app.schemas.analytics import (
    AnalyticsResponse
)

from app.services.analytics_service import (
    generate_user_analytics
)

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get(
    "/dashboard",
    response_model=AnalyticsResponse
)
def dashboard(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return generate_user_analytics(
        db,
        current_user.id
    )