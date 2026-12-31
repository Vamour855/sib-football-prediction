
from pydantic import BaseModel, Field


class Team(BaseModel):
    team_id: int = Field(gt=0)
    name: str
    country: str
    founded: int | None = Field(default=None, ge=1800)
    logo_url: str | None = None

    # Statistiques générales
    matches_played: int = Field(default=0, ge=0)
    wins: int = Field(default=0, ge=0)
    draws: int = Field(default=0, ge=0)
    losses: int = Field(default=0, ge=0)

    goals_scored: int = Field(default=0, ge=0)
    goals_conceded: int = Field(default=0, ge=0)

    # Classement
    points: int = Field(default=0, ge=0)
    league_position: int | None = Field(default=None, ge=1)

    source: str = "api-football"
