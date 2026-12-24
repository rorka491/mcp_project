from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.repositories.user import UserRepository

class RepositoryProvider(Provider):

    @provide(scope=Scope.REQUEST)
    def user_repo(self, session: AsyncSession) -> UserRepository:
        return UserRepository(session)