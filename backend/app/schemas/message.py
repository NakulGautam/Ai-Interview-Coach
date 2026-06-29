from pydantic import BaseModel


class CreateMessageRequest(BaseModel):
    interview_id: str
    content: str