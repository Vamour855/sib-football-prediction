
from datetime import date

from pydantic import BaseModel, Field


class Player(BaseModel):
    player_id: int = Field(gt=0)
    name: str
    firstname: str | None = None
    lastname: str | None = None
    age: int | None = Field(default=None, ge=15, le=60)
    nationality: str | None = None
    date_of_birth: date | None = None

    # Équipe et poste
    team_id: int = Field(gt=0)
    position: str | None = None
    shirt_number: int | None = Field(default=None, ge=1, le=99)

    # Performances
    appearances: int = Field(default=0, ge=0)
    minutes_played: int = Field(default=0, ge=0)
    goals: int = Field(default=0, ge=0)
    assists: int = Field(default=0, ge=0)
    shots: int = Field(default=0, ge=0)
    shots_on_target: int = Field(default=0, ge=0)
    yellow_cards: int = Field(default=0, ge=0)
    red_cards: int = Field(default=0, ge=0)

    # Disponibilité
    is_injured: bool = False
    is_suspended: bool = False

    photo_url: str | None = None
    source: str = "api-football"
