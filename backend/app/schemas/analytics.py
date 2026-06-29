from pydantic import BaseModel


class AnalyticsResponse(BaseModel):
    total_interviews: int

    average_technical_score: float
    average_communication_score: float
    average_confidence_score: float