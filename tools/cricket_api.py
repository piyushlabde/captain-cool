import requests

def get_live_match_context(team1: str, team2: str) -> dict:
    """
    Fetches live/recent match data.
    We use cricapi.com — free tier available.
    Sign up at cricapi.com for a free key.
    """
    # Free fallback if no API key — returns realistic mock data
    # Replace with real API call once you have cricapi key
    
    mock_data = {
        "venue_avg_score": 165,
        "pitch_type": "batting friendly",
        "dew_factor": "heavy after over 15",
        "team1_vs_team2_h2h": f"{team1} won 6 of last 10 vs {team2}",
        "powerplay_avg": "52 runs",
        "death_over_economy": {team1: 9.2, team2: 10.1}
    }
    return mock_data

def calculate_win_probability(
    runs_needed: int,
    balls_remaining: int, 
    wickets_in_hand: int
) -> dict:
    """Simple win probability calculator — this counts as a tool call!"""
    
    required_rr = (runs_needed / balls_remaining) * 6
    
    # Simplified model
    if wickets_in_hand >= 6 and required_rr <= 8:
        prob = 75
    elif wickets_in_hand >= 4 and required_rr <= 10:
        prob = 55
    elif wickets_in_hand >= 3 and required_rr <= 12:
        prob = 35
    else:
        prob = 15
    
    return {
        "win_probability": prob,
        "required_run_rate": round(required_rr, 2),
        "assessment": "Gettable" if prob > 50 else "Difficult" if prob > 30 else "Very tough"
    }
