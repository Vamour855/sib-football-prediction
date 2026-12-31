from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class AnalysisStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


class MatchAnalysis(BaseModel):
    analysis_id: int = Field(gt=0)
    fixture_id: int = Field(gt=0)

    status: AnalysisStatus = AnalysisStatus.PENDING

    home_team_strength: float = Field(default=0, ge=0, le=100)
    away_team_strength: float = Field(default=0, ge=0, le=100)

    home_attack_rating: float = Field(default=0, ge=0, le=100)
    away_attack_rating: float = Field(default=0, ge=0, le=100)

    home_defense_rating: float = Field(default=0, ge=0, le=100)
    away_defense_rating: float = Field(default=0, ge=0, le=100)

    home_form: str | None = None
    away_form: str | None = None

    key_factors: list[str] = Field(default_factory=list)
    risks: list[str] = Field(default_factory=list)

    summary: str | None = None

    analyzed_at: datetime
    model_version: str
