from typing import AsyncIterable
from dishka import Provider, Scope, provide
from src.clients.openweather import OpenWeatherClient

class ClientsProvider(Provider):

    @provide(scope=Scope.APP)
    async def openweather(self) -> AsyncIterable[OpenWeatherClient]:
        async with OpenWeatherClient() as client:
            yield client