from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase): ...

class BaseModelPK(Base): 
    __abstract__ = True

    id: Mapped[int] = mapped_column(primary_key=True)
