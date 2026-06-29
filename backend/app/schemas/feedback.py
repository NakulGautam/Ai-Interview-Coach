from pydantic import BaseModel
from pydantic import ConfigDict


class FeedbackResponse(BaseModel):
    technical_score: float
    communication_score: float
    confidence_score: float

    strengths: str
    weaknesses: str
    recommendations: str

    overall_feedback: str

    model_config = ConfigDict(
        from_attributes=True
    )