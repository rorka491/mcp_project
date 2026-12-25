from dishka_fastmcp import inject, FromDishka
from fastmcp import FastMCP
from src.clients.openweather import OpenWeatherClient
from src.domain.schemas.weather import WeatherSchema

def register_tools(mcp: FastMCP):

    @mcp.tool
    @inject
    async def get_weather(
        city: str, 
        client: FromDishka[OpenWeatherClient],
        units: str = "metric",
        lang: str = "ru",
    ):
        """Текущая погода в городе."""
        weather = await client.get_current(
            city=city, 
            units=units,
            lang=lang,
        )
        return WeatherSchema.model_validate(weather)

    