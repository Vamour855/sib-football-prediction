
from pydantic import BaseModel, Field


class TeamStatistics(BaseModel):
    fixture_id: int = Field(gt=0)
    team_id: int = Field(gt=0)
    team_name: str

    # Attaque
    goals: int = Field(default=0, ge=0)
    total_shots: int = Field(default=0, ge=0)
    shots_on_target: int = Field(default=0, ge=0)
    shots_off_target: int = Field(default=0, ge=0)
    blocked_shots: int = Field(default=0, ge=0)

    # Jeu collectif
    corners: int = Field(default=0, ge=0)
    fouls: int = Field(default=0, ge=0)
    offsides: int = Field(default=0, ge=0)
    possession_percentage: float = Field(default=0, ge=0, le=100)
    passes: int = Field(default=0, ge=0)
    pass_accuracy: float = Field(default=0, ge=0, le=100)

    # Discipline
    yellow_cards: int = Field(default=0, ge=0)
    red_cards: int = Field(default=0, ge=0)

    source: str = "api-football"
