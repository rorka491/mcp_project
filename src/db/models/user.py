from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from src.db.models.base import BaseModelPK



class User(BaseModelPK):
    __tablename__ = "users"

    username: Mapped[str] = mapped_column(String(64), unique=True)