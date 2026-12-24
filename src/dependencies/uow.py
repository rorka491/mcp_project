from dishka import Provider, Scope, provide
from src.db.repositories.user import UserRepository
from src.db.transaction import SQLAlchemyTransaction
from src.db.uow import UnitOfWork

class UowProvider(Provider):

    @provide(scope=Scope.REQUEST)
    def uow(
        self, 
        transaction: SQLAlchemyTransaction,
        user_repo: UserRepository,
    ) -> UnitOfWork:
        return UnitOfWork(
            transaction=transaction,
            user_repo=user_repo,
        )