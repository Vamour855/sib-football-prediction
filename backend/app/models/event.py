from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class MatchEventType(str, Enum):
    GOAL = "goal"
    OWN_GOAL = "own_goal"
    PENALTY = "penalty"
    MISSED_PENALTY = "missed_penalty"
    YELLOW_CARD = "yellow_card"
    RED_CARD = "red_card"
    SECOND_YELLOW = "second_yellow"
    SUBSTITUTION = "substitution"
    VAR = "var"


class MatchEvent(BaseModel):
    event_id: int = Field(gt=0)
    fixture_id: int = Field(gt=0)
    team_id: int = Field(gt=0)
    player_id: int | None = Field(default=None, gt=0)
    player_name: str | None = None
    assist_player_id: int | None = Field(default=None, gt=0)
    assist_player_name: str | None = None

    event_type: MatchEventType
    detail: str | None = None
    elapsed_minute: int = Field(ge=0)
    extra_minute: int | None = Field(default=None, ge=0)

    comments: str | None = None
    event_time: datetime | None = None

    source: str = "api-football"
