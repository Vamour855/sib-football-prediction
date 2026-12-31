
from pydantic import BaseModel, Field


class Standing(BaseModel):
    league_id: int = Field(gt=0)
    season: int = Field(ge=1900)

    team_id: int = Field(gt=0)
    team_name: str

    # Position et points
    position: int = Field(ge=1)
    points: int = Field(ge=0)
    played: int = Field(default=0, ge=0)
    won: int = Field(default=0, ge=0)
    drawn: int = Field(default=0, ge=0)
    lost: int = Field(default=0, ge=0)

    # Buts et différence
    goals_for: int = Field(default=0, ge=0)
    goals_against: int = Field(default=0, ge=0)
    goal_difference: int = 0

    # Forme et classement
    form: str | None = None
    description: str | None = None

    source: str = "api-football"
