from pydantic import BaseModel, ConfigDict
from src.domain.schemas.paginate import PaginatedResult


class UserSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str


class UserUpdateSchema(BaseModel):
    username: str | None
    