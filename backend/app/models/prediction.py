from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class PredictionStatus(str, Enum):
    PENDING = "pending"
    VALIDATED = "validated"
    PUBLISHED = "published"
    CANCELLED = "cancelled"


class PredictionMarket(str, Enum):
    MATCH_WINNER = "match_winner"
    DOUBLE_CHANCE = "double_chance"
    BOTH_TEAMS_TO_SCORE = "both_teams_to_score"
    OVER_UNDER_GOALS = "over_under_goals"
    CORNERS = "corners"
    TOTAL_SHOTS = "total_shots"
    SHOTS_ON_TARGET = "shots_on_target"
    YELLOW_CARDS = "yellow_cards"
    RED_CARDS = "red_cards"
    FOULS = "fouls"
    OFFSIDES = "offsides"


class Prediction(BaseModel):
    prediction_id: int = Field(gt=0)
    fixture_id: int = Field(gt=0)

    market: PredictionMarket
    selection: str

    probability: float = Field(ge=0, le=100)
    confidence_level: str | None = None

    status: PredictionStatus = PredictionStatus.PENDING

    generated_at: datetime
    validated_at: datetime | None = None
    published_at: datetime | None = None

    model_version: str
    data_source: str = "api-football"

    explanation: str | None = None
