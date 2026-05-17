from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from orchestrator import run_captain_cool

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class MatchState(BaseModel):
    innings: int
    over: int
    ball: int
    batting_team: str
    bowling_team: str
    score: str
    target: int
    runs_needed: int
    balls_remaining: int
    wickets_remaining: int
    striker: str
    non_striker: str
    pitch: str
    venue: str
    impact_player_available: bool
    strategic_timeout_used: bool
    powerplay_score: str = "0/0"
    bowlers: dict = {}

@app.post("/analyze")
async def analyze(match: MatchState):
    result = run_captain_cool(match.dict())
    return result

@app.get("/health")
async def health():
    return {"status": "Captain Cool is ready"}