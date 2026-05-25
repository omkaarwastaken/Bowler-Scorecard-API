from schemas import BowlingInput

def bowling_summary(bowling: BowlingInput):

    if bowling.overs <= 0:
        return ("overs must be greater than 0")

    economy_rate = round(
        bowling.runs_conceded / bowling.overs,
        2
    )

    summary = (
        f"{bowling.bowler_name} bowled {bowling.overs} overs, "
        f"conceded {bowling.runs_conceded} runs, "
        f"took {bowling.wickets} wickets "
        f"with an economy rate of {economy_rate}."
    )

    return {
        "bowler_name": bowling.bowler_name,
        "summary": summary,
        "economy_rate": economy_rate
    }