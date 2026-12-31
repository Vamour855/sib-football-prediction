
from datetime import date

from pydantic import BaseModel, Field


class Injury(BaseModel):
    injury_id: int = Field(gt=0)
    player_id: int = Field(gt=0)
    team_id: int = Field(gt=0)

    # Nature de l'indisponibilité
    injury_type: str
    reason: str | None = None
    body_part: str | None = None

    # Dates et disponibilité
    start_date: date
    expected_return_date: date | None = None
    actual_return_date: date | None = None

    is_available: bool = False
    is_confirmed: bool = False

    # Source et fiabilité
    source: str = "api-football"
    last_updated: date | None = None
