from dishka_fastmcp import FromDishka
from fastmcp import FastMCP
from dishka_fastmcp import inject
from src.db.uow import UnitOfWork
from src.domain.schemas.user import UserSchema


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
    async def create_user(
        username: str, 
        uow: FromDishka[UnitOfWork]
    ) -> UserSchema:
        async with uow.transaction:
            user = await uow.user_repo.create(username=username)
        return UserSchema.model_validate(user)

    
