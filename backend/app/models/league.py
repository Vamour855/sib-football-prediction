
from pydantic import BaseModel, Field


class League(BaseModel):
    league_id: int = Field(gt=0)
    name: str
    country: str
    season: int = Field(ge=1900)
    league_type: str = "League"
    logo_url: str | None = None

    # Classement et calendrier
    total_teams: int = Field(default=0, ge=0)
    current_round: str | None = None
    is_current: bool = True

    # Source des données
    source: str = "api-football"
