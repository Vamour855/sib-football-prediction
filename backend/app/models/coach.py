
from datetime import date

from pydantic import BaseModel, Field


class Coach(BaseModel):
    coach_id: int = Field(gt=0)
    name: str
    firstname: str | None = None
    lastname: str | None = None
    age: int | None = Field(default=None, ge=18, le=100)
    nationality: str | None = None
    birth_date: date | None = None

    # Équipe et carrière
    team_id: int | None = Field(default=None, gt=0)
    career_start_year: int | None = Field(default=None, ge=1900)
    years_at_current_team: int = Field(default=0, ge=0)

    # Informations complémentaires
    photo_url: str | None = None
    source: str = "api-football"
