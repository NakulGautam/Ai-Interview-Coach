from pydantic import BaseModel
from pydantic import ConfigDict


class InterviewResponse(BaseModel):
    id: str
    category: str
    status: str

    model_config = ConfigDict(
        from_attributes=True
    )