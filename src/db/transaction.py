from types import TracebackType
from sqlalchemy.ext.asyncio import AsyncSession


class SQLAlchemyTransaction:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def begin(self) -> None:
        if self.session.in_transaction():
            raise RuntimeError("Транзакция уже открыта")
        await self.session.begin()

    async def commit(self) -> None:
        await self.session.commit()

    async def rollback(self) -> None:
        await self.session.rollback()

    async def __aenter__(self) -> AsyncSession:
        await self.begin()
        return self.session

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        if exc_type is None:
            await self.commit()
        else:
            await self.rollback()