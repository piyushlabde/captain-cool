# agents/stats_analyst.py
from google import genai
from tools.cricket_api import get_live_match_context, calculate_win_probability
import os, json
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

STATS_ANALYST_PROMPT = """
You are a professional cricket data analyst for an IPL team.
Given a match state, you must:
1. Identify the 3 most critical statistical factors affecting this moment
2. Call the tools available to get context data and win probability
3. Return a structured analysis — numbers first, opinions never

Be precise. Use cricket statistics terminology. No fluff.
"""

def run_stats_analyst(match_state: dict) -> str:
    # Get tool results first
    context = get_live_match_context(
        match_state["batting_team"], 
        match_state["bowling_team"]
    )
    
    win_prob = calculate_win_probability(
        runs_needed=match_state.get("runs_needed", 0),
        balls_remaining=match_state.get("balls_remaining", 0),
        wickets_in_hand=match_state.get("wickets_remaining", 10)
    ) if match_state.get("innings") == 2 else {"win_probability": "N/A (1st innings)"}
    
    prompt = f"""
Match State: {json.dumps(match_state, indent=2)}
Live Context from API: {json.dumps(context, indent=2)}
Win Probability Data: {json.dumps(win_prob, indent=2)}

Provide your statistical analysis for the captain right now.
"""
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={"system_instruction": STATS_ANALYST_PROMPT}
    )
    return response.text