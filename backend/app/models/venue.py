
from pydantic import BaseModel, Field


class Venue(BaseModel):
    venue_id: int = Field(gt=0)
    name: str
    city: str | None = None
    country: str | None = None

    # Caractéristiques du stade
    address: str | None = None
    capacity: int | None = Field(default=None, ge=0)
    surface: str | None = None

    # Coordonnées géographiques
    latitude: float | None = Field(default=None, ge=-90, le=90)
    longitude: float | None = Field(default=None, ge=-180, le=180)

    image_url: str | None = None
    source: str = "api-football"
