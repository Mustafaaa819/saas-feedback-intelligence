import anthropic  # pyright: ignore[reportMissingImports]
import json
import os
import re
from dotenv import load_dotenv  # pyright: ignore[reportMissingImports]
import httpx


load_dotenv()

def analyze_feedback(user_id: str, feedback_text: str) -> dict:
    """
    Takes a single feedback string, sends to Claude,
    returns structured analysis as a dict.
    """

    # Client created here so it always picks up the latest env/credentials
    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"), http_client=httpx.Client())

    prompt = f"""
    You are an expert SaaS customer feedback analyst.

    Analyze the following customer feedback and return ONLY a JSON object with these exact keys:
    - "sentiment": one of "Positive", "Neutral", "Negative"
    - "churn_risk": one of "Low", "Medium", "High"
    - "category": one of "Bug", "Feature Request", "Pricing", "Support", "General"
    - "key_issue": a short 5-8 word summary of the core problem
    - "summary": one sentence explaining the issue in detail
    - "user_id": the user id provided

    Feedback: "{feedback_text}"
    User ID: {user_id}

    Return ONLY valid JSON. No explanation. No markdown. Just the JSON object.
    """

    try:
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=300,
            messages=[{
                "role": "user",
                "content": prompt
            }]
        )

        raw = response.content[0].text.strip()
        # Strip markdown code fences if Claude wraps the JSON
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.MULTILINE).strip()
        return json.loads(raw)
    except Exception as e:
        print(f"[analyzer] analyze_feedback failed for user_id={user_id}: {e}")
        raise