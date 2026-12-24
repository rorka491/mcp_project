from src.db.models.user import User
from src.db.repositories.base import BaseRepository


class UserRepository(BaseRepository[User]):
    model = User

    async def create(self, username: str) -> User:
        user = User(username=username)
        return await self.save(user)





