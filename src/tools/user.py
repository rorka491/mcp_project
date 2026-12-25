from fastmcp import FastMCP
from dishka_fastmcp import inject, FromDishka
from src.db.uow import UnitOfWork
from src.domain.schemas.paginate import PaginatedResult
from src.domain.schemas.user import UserSchema, UserUpdateSchema


def register_tools(mcp: FastMCP):

    @mcp.tool
    @inject
    async def get_all_users(
        uow: FromDishka[UnitOfWork]
    ) -> list[UserSchema]:
        users = await uow.user_repo.get_all()
        return [
            UserSchema.model_validate(user)
            for user in users 
        ]

    @mcp.tool
    @inject
    async def paginate_users(
        uow: FromDishka[UnitOfWork],
        page: int = 1,
        per_page: int = 20,
    ) -> PaginatedResult[UserSchema]:
        data = await uow.user_repo.paginate(
            page=page,
            per_page=per_page,
        )
        return PaginatedResult[UserSchema].model_validate(data)

    @mcp.tool
    @inject
    async def get_user(
        user_id: int, 
        uow: FromDishka[UnitOfWork]
    ) -> UserSchema | None:
        async with uow.transaction:
            user = await uow.user_repo.get_by_id(user_id)
            if user is None:
                return None
        return UserSchema.model_validate(user)

    @mcp.tool
    @inject
    async def update_user(
        user_id: int,
        data: UserUpdateSchema,
        uow: FromDishka[UnitOfWork],
    ) -> UserSchema | None:
        async with uow.transaction:
            user = await uow.user_repo.get_by_id(user_id)
            if user is None:
                return None
            user = await uow.user_repo.update(user, **data.model_dump())
        return UserSchema.model_validate(user)
    
    @mcp.tool
    @inject
    async def create_user(
        username: str, 
        uow: FromDishka[UnitOfWork]
    ) -> UserSchema:
        async with uow.transaction:
            user = await uow.user_repo.create(username=username)
        return UserSchema.model_validate(user)