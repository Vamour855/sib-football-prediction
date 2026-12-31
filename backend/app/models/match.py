
from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class MatchStatus(str, Enum):
    SCHEDULED = "scheduled"
    LIVE = "live"
    FINISHED = "finished"
    POSTPONED = "postponed"
    CANCELLED = "cancelled"


class Match(BaseModel):
    fixture_id: int = Field(gt=0)
    league_id: int = Field(gt=0)
    league_name: str
    season: int
    home_team_id: int = Field(gt=0)
    home_team_name: str
    away_team_id: int = Field(gt=0)
    away_team_name: str
    kickoff: datetime
    status: MatchStatus = MatchStatus.SCHEDULED
    home_goals: int | None = Field(default=None, ge=0)
    away_goals: int | None = Field(default=None, ge=0)
    venue: str | None = None
    source: str = "api-football"
