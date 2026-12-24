from sqlalchemy import select
from uuid import UUID


class BaseRepository[M]:
    model: type[M]

    def __init__(self, session) -> None:
        self.session = session

    async def create(self, *args, **kwargs) -> M: ...

    async def get_by_id(self, id) -> M | None:
        return await self.session.get(self.model, id)

    async def get_all(self) -> list[M]:
        stmt = select(self.model)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def save(self, obj: M) -> M:
        self.session.add(obj)
        await self.session.flush()
        return obj


    