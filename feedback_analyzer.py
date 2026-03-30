import os
import json
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

#Creating Claude Client
client = Anthropic(
    api_key = os.getenv("ANTHROPIC_API_KEY")
)

#Defining Core Function:
def analyze_feedback(feedback):
    prompt = f"""
You are a SaaS product analyst.

Analyze the user feedback below.

Classify it into ONE of these categories:

Bug
Feature Request
Pricing
UX/UI
Performance
Integration
Support
Other

Also determine:
sentiment (Positive, Neutral, Negative)
churn_risk (Low, Medium, High)
key_issue (short phrase)
summary (Short explanation)

Return ONLY valid JSON in this format:

{{
"category": "",
"sentiment": "",
"churn_risk": "",
"key_issue": "",
"summary": ""
}}
User feedback:
{feedback}
"""
    # Calling Claude:
    response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=500,
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    # Clean the AI Text:
    ai_text = response.content[0].text
    clean_text = ai_text.replace("```json", "").replace("```", "").strip()

    # Conver JSON to Python:
    result = json.loads(clean_text)
    return result



