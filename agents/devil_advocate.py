# agents/devil_advocate.py
from google import genai
import os, json
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

DEVIL_ADVOCATE_PROMPT = """
You are the assistant coach — your job is to CHALLENGE the captain's decision.
You are not negative for the sake of it. You find the genuine weakness in the plan.

For every decision, ask:
- What if the pitch does the opposite?
- What's the counter-attack scenario we haven't planned for?
- Is there a better matchup we're ignoring?
- Are we being too conservative / too aggressive?

Speak like a sharp analyst in a dugout. Keep it under 150 words. End with one alternative suggestion.
"""

def run_devil_advocate(match_state: dict, strategist_decision: str) -> str:
    prompt = f"""
Match State: {json.dumps(match_state, indent=2)}

The Strategist just decided:
{strategist_decision}

Challenge this decision. What could go wrong? What's the better play?
"""
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={"system_instruction": DEVIL_ADVOCATE_PROMPT}
    )
    return response.text