from pydantic import BaseModel


class ChatRequest(BaseModel):
    interview_id: str
    message: str