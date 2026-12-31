
from pydantic import BaseModel, Field


class Referee(BaseModel):
    referee_id: int = Field(gt=0)
    name: str
    nationality: str | None = None

    # Expérience
    age: int | None = Field(default=None, ge=18, le=100)
    years_of_experience: int = Field(default=0, ge=0)

    # Statistiques d'arbitrage
    matches_officiated: int = Field(default=0, ge=0)
    yellow_cards_per_match: float = Field(default=0.0, ge=0)
    red_cards_per_match: float = Field(default=0.0, ge=0)
    penalties_per_match: float = Field(default=0.0, ge=0)
    fouls_per_match: float = Field(default=0.0, ge=0)

    # Informations complémentaires
    photo_url: str | None = None
    source: str = "api-football"
