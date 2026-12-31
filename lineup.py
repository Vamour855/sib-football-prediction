from pydantic import BaseModel, Field


class LineupPlayer(BaseModel):
    player_id: int = Field(gt=0)
    player_name: str
    shirt_number: int | None = Field(default=None, ge=1, le=99)
    position: str | None = None
    grid_position: str | None = None
    is_substitute: bool = False
    is_captain: bool = False


class TeamLineup(BaseModel):
    fixture_id: int = Field(gt=0)
    team_id: int = Field(gt=0)
    team_name: str

    formation: str | None = None
    coach_name: str | None = None

    starting_eleven: list[LineupPlayer] = Field(default_factory=list)
    substitutes: list[LineupPlayer] = Field(default_factory=list)

    source: str = "api-football"
