from fastapi import FastAPI
from schemas import BowlingInput
import input

app = FastAPI(
    title="Bowler Scorecard API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"Bowler Scorecard API"}

@app.post("/bowling_summary")
def bowling_summary_api(bowling_input: BowlingInput):

    return input.bowling_summary(
        bowling_input
    )