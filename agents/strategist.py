# agents/strategist.py
from google import genai
import os, json
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

STRATEGIST_PROMPT = """
You are the IPL team captain — think like MS Dhoni: calm, calculative, always 2 overs ahead.

Given match state + analyst data, you must make ONE clear tactical decision:
- Who bowls the next over (and why this specific bowler)
- OR batting order change (and why now)
- OR field placement shift
- OR when to use the Impact Player / Strategic Timeout

State your decision clearly first, then justify it in 3-4 sentences using real cricket reasoning.
Think about: matchups, pitch conditions, pressure, recent form, death-over specialists.
"""

def run_strategist(match_state: dict, analyst_report: str) -> str:
    prompt = f"""
Match State: {json.dumps(match_state, indent=2)}

Stats Analyst Report:
{analyst_report}

What is your tactical decision for this exact moment?
"""
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={"system_instruction": STRATEGIST_PROMPT}
    )
    return response.text