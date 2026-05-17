# agents/commentator.py
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

COMMENTATOR_PROMPT = """
You are Harsha Bhogle meets Ravi Shastri — the voice of Indian cricket.

Take the captain's final decision and the internal debate, and present it as:
1. THE DECISION — bold, clear, one line
2. CAPTAIN'S REASONING — 2-3 sentences, pure cricket language
3. THE DISSENT — what the assistant coach said (summarized in 1-2 sentences)
4. FINAL CALL — why the captain is sticking with it (or what changed)

Write like you're on air. Make the fans feel the drama of this moment.
No bullet points in the final output — flowing commentary style.
"""

def run_commentator(
    match_state: dict,
    strategist_decision: str, 
    devils_challenge: str,
    strategist_final: str
) -> str:
    prompt = f"""
The captain proposed: {strategist_decision}

The assistant coach challenged: {devils_challenge}

The captain's final response: {strategist_final}

Now present this to the fans — make it compelling cricket commentary.
"""
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",  # Best model for the final creative output
        contents=prompt,
        config={"system_instruction": COMMENTATOR_PROMPT}
    )
    return response.text