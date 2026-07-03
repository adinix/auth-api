from pydantic import BaseModel,Field

class UserAuth(BaseModel):
    username: str = Field(min_length=3, max_length=20, pattern="^[a-zA-Z0-9_]+$")
    password: str = Field(min_length=8, max_length=128)
