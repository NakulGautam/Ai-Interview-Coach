import uuid

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.core.database import Base


class UserProgress(Base):
    __tablename__ = "user_progress"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False
    )

    total_interviews = Column(
        Integer,
        default=0
    )

    average_technical_score = Column(
        Integer,
        default=0
    )

    average_communication_score = Column(
        Integer,
        default=0
    )

    average_confidence_score = Column(
        Integer,
        default=0
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )