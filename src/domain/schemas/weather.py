from pydantic import BaseModel, ConfigDict, Field


class WeatherSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    city: str
    temp: float
    feels_like: float
    humidity: int = Field(ge=0, le=100)
    wind_speed: float = Field(ge=0)
    description: str