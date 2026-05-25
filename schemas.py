from pydantic import BaseModel

class BowlingInput(BaseModel):
    bowler_name: str
    overs: float
    maidens: int
    runs_conceded: int
    wickets: int