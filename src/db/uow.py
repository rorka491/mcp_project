from src.db.repositories.user import UserRepository
from src.db.transaction import SQLAlchemyTransaction


class UnitOfWork:
    def __init__(
        self,
        transaction: SQLAlchemyTransaction,
        user_repo: UserRepository,
    ) -> None:
        self.transaction = transaction
        self.user_repo = user_repo



