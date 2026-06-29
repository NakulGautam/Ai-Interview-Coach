import uuid

from sqlalchemy import Column
from sqlalchemy import Float
from sqlalchemy import Text
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.core.database import Base


class Feedback(Base):
    __tablename__ = "feedback"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    interview_id = Column(
        UUID(as_uuid=True),
        ForeignKey("interviews.id"),
        unique=True,
        nullable=False
    )

    technical_score = Column(Float)

    communication_score = Column(Float)

    confidence_score = Column(Float)

    strengths = Column(Text)

    weaknesses = Column(Text)

    recommendations = Column(Text)

    overall_feedback = Column(Text)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )