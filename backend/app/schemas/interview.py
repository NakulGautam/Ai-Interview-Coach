from pydantic import BaseModel


class CreateInterviewRequest(BaseModel):
    category: str