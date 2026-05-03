import csv
import io
import time
from core.analyzer import analyze_feedback

# Gemini free tier = 15 RPM → must wait at least 4s between calls.
# 5s gives a safe margin.
_REQUEST_GAP = 5
# On 429, wait 30s then 60s before giving up.
_RETRY_WAITS = [30, 60]


def process_csv(file_contents: bytes) -> list[dict]:
    """
    Takes raw CSV bytes (from uploaded file),
    returns list of analyzed feedback dicts.
    """

    results = []
    decoded = file_contents.decode("utf-8")
    reader = csv.DictReader(io.StringIO(decoded))

    for row in reader:
        user_id = row.get("user_id", "unknown")
        feedback_text = row.get("feedback", "")

        if not feedback_text.strip():
            continue

        # Enforce rate limit gap before every API call
        time.sleep(_REQUEST_GAP)

        analysis = _call_with_retry(user_id, feedback_text)
        analysis["original_feedback"] = feedback_text
        results.append(analysis)

    return results


def _call_with_retry(user_id: str, feedback_text: str) -> dict:
    """Calls analyze_feedback with exponential backoff on 429."""
    for attempt, wait in enumerate([0] + _RETRY_WAITS):
        if wait:
            print(f"[batch_processor] 429 hit for user_id={user_id}, retrying in {wait}s (attempt {attempt+1})...")
            time.sleep(wait)
        try:
            return analyze_feedback(user_id, feedback_text)
        except Exception as e:
            is_rate_limit = "429" in str(e)
            if is_rate_limit and attempt < len(_RETRY_WAITS):
                continue
            print(f"[batch_processor] Row failed for user_id={user_id}: {e}")
            return {
                "user_id": user_id,
                "sentiment": "Error",
                "churn_risk": "Unknown",
                "category": "Unknown",
                "key_issue": "Analysis failed",
                "summary": str(e)
            }

