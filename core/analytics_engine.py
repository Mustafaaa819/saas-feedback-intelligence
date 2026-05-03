
def generate_analytics(results: list[dict]) -> dict:
    """
    Takes list of analyzed feedback dicts,
    return aggregated stats for the dashboard.
    """

    total = len(results)
    if total == 0:
        return {}

    #Counting Sentiments:
    sentiments = {"Positive": 0, "Neutral": 0, "Negative": 0}
    churn_risks = {"Low": 0, "Medium": 0, "High": 0}
    categories = {}

    high_churn_users = []

    for r in results:
        if not isinstance(r, dict):
            continue
        s = r.get("sentiment", "Neutral")
        c = r.get("churn_risk", "Low")
        cat = r.get("category", "General")

        if s in sentiments:
            sentiments[s] += 1
        if c in churn_risks:
            churn_risks[c] += 1
        categories[cat] = categories.get(cat, 0) + 1

        if c == "High":
            high_churn_users.append({
                "user_id": r.get("user_id"),
                "key_issue": r.get("key_issue"),
                "feedback": r.get("original_feedback")
            })
    return {
        "total_feedback": total,
        "sentiments": sentiments,
        "churn_risks": churn_risks,
        "categories": categories,
        "high_churn_users": high_churn_users,
        "churn_rate_percent": round((churn_risks["High"] / total) * 100, 1)
    }