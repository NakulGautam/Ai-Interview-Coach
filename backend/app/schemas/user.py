from pydantic import BaseModel
from pydantic import ConfigDict


class UserResponse(BaseModel):
    id: str
    name: str
    email: str

    model_config = ConfigDict(
        from_attributes=True
    )