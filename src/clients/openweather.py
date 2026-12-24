import httpx
from src.config import settings
from src.domain.models import Weather
from src.exceptions import WeatherAPIError


class OpenWeatherClient:
    def __init__(self, timeout: float = 10.0):
        self.api_key = settings.open_weather_api_key
        self._client = httpx.AsyncClient(base_url=settings.base_url, timeout=timeout)

    async def get_current(self, city: str, units: str = "metric", lang: str = "ru") -> Weather:
        params = {"q": city, "appid": self.api_key, "units": units, "lang": lang}

        try:
            resp = await self._client.get("/weather", params=params)
        except httpx.HTTPError as e:
            raise WeatherAPIError(f"Сетевая ошибка: {e}") from e

        if resp.status_code == 401:
            raise WeatherAPIError("Неверный API-ключ")
        if resp.status_code == 404:
            raise WeatherAPIError(f"Город не найден: {city}")
        if resp.status_code != 200:
            raise WeatherAPIError(f"HTTP {resp.status_code}: {resp.text}")

        data = resp.json()
        return Weather(
            city=data["name"],
            temp=data["main"]["temp"],
            feels_like=data["main"]["feels_like"],
            humidity=data["main"]["humidity"],
            wind_speed=data["wind"]["speed"],
            description=data["weather"][0]["description"],
        )

    async def aclose(self) -> None:
        await self._client.aclose()

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        await self.aclose()