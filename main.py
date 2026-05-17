# main.py
from orchestrator import run_captain_cool

# Example match state — this is what a user would input
match_state = {
    "innings": 2,
    "over": 15,
    "ball": 2,
    "batting_team": "Mumbai Indians",
    "bowling_team": "Chennai Super Kings",
    "score": "142/4",
    "target": 185,
    "runs_needed": 43,
    "balls_remaining": 29,
    "wickets_remaining": 6,
    "striker": "Hardik Pandya",
    "non_striker": "Tim David",
    "bowlers": {
        "Deepak Chahar": {"overs_used": 3},
        "Pathirana": {"overs_used": 3},
        "Jadeja": {"overs_used": 3},
        "Theekshana": {"overs_used": 2},
        "Simarjeet": {"overs_used": 2}
    },
    "pitch": "flat with dew setting in",
    "venue": "Wankhede Stadium",
    "impact_player_available": True,
    "strategic_timeout_used": False,
    "powerplay_score": "58/1"
}

if __name__ == "__main__":
    result = run_captain_cool(match_state)
    
    print("\n" + "="*60)
    print("📊 ANALYST REPORT")
    print("="*60)
    print(result["analyst_report"])
    
    print("\n" + "="*60)
    print("🧠 INITIAL CAPTAIN'S DECISION")
    print("="*60)
    print(result["initial_decision"])
    
    print("\n" + "="*60)
    print("😈 DEVIL'S ADVOCATE")
    print("="*60)
    print(result["challenge"])
    
    print("\n" + "="*60)
    print("🔄 CAPTAIN'S FINAL CALL")
    print("="*60)
    print(result["final_decision"])
    
    print("\n" + "="*60)
    print("🎙️ MATCH COMMENTARY")
    print("="*60)
    print(result["commentary"])