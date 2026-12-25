from pydantic import BaseModel, ConfigDict


class PaginatedResult[T](BaseModel):
    model_config = ConfigDict(from_attributes=True)

    items: list[T]
    total: int
    page: int
    per_page: int
    pages: int



    