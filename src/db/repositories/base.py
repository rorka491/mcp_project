from sqlalchemy import delete, func, select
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

    async def delete_by_id(
        self,
        id: int,
    ) -> bool:
        result = await self.session.execute(
            delete(self.model).where(self.model.id == id) # type: ignore
        )
        return result.rowcount > 0
        

    async def paginate(
        self,
        page: int = 1,
        per_page: int = 20,
    ) -> dict:
        page = max(page, 1)
        per_page = max(per_page, 1)
        count_stmt = select(func.count()).select_from(self.model)
        total = (await self.session.execute(count_stmt)).scalar_one()
        stmt = (
            select(self.model)
            .limit(per_page)
            .offset((page - 1) * per_page)
        )
        result = await self.session.execute(stmt)
        items = list(result.scalars().all())
        pages = (total + per_page - 1) // per_page 
        return {
            "items": items,
            "total": total,
            "page": page,
            "per_page": per_page,
            "pages": pages,
        }

    async def update(self, obj: M, **kwargs) -> M:
        for key, value in kwargs.items():
            setattr(obj, key, value)
        return await self.save(obj)

    async def save(self, obj: M) -> M:
        self.session.add(obj)
        await self.session.flush()
        return obj


    