import os
from dotenv import load_dotenv
from google import genai
from agents.stats_analyst import run_stats_analyst
from agents.strategist import run_strategist
from agents.devil_advocate import run_devil_advocate
from agents.commentator import run_commentator

load_dotenv()
client = genai.Client(api_key=os.getenv("AIzaSyA9mAeWioq1SHyq3ea8XWV2k9NhPe3DoK8"))

def run_captain_cool(match_state: dict) -> dict:
    print("\n🔍 Stats Analyst working...")
    analyst_report = run_stats_analyst(match_state)
    
    print("🧠 Strategist proposing decision...")
    strategist_decision = run_strategist(match_state, analyst_report)
    
    print("😈 Devil's Advocate challenging...")
    devils_challenge = run_devil_advocate(match_state, strategist_decision)
    
    print("🔄 Strategist defending / revising...")
    strategist_final = run_strategist(
        match_state,
        f"Your initial decision was:\n{strategist_decision}\n\nThe assistant coach challenged:\n{devils_challenge}\n\nNow defend or revise your call. Be direct."
    )
    
    print("🎙️ Commentator presenting...")
    final_commentary = run_commentator(
        match_state,
        strategist_decision,
        devils_challenge,
        strategist_final
    )
    
    return {
        "analyst_report": analyst_report,
        "initial_decision": strategist_decision,
        "challenge": devils_challenge,
        "final_decision": strategist_final,
        "commentary": final_commentary
    }