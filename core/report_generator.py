from datetime import datetime

def generate_report(results: list[dict], analytics: dict) -> str:
    """
    Builds a markdown report string from rsults + analytics.
    """

    now = datetime.now().strftime("%Y_%m_%d  %H:%M")

    lines = [
        f"#📊 SaaS Feedback Intelligence Report",
        f"**Generated: ** {now}",
        f"**Total Feedbacks Analyzed: ** {analytics.get('total_feedback', 0)}",
        "",
        "---",
        "",
        "## 📈 Summary",
        "",
        "### Sentiment Breakdown",
    ]

    for sentiment, count in analytics.get("sentiments", {}).items():
        lines.append(f"- **{sentiment}:** {count}")

    lines += [
        "", 
        "### Churn Risks Breakdown",
    ]

    for risk, count in analytics.get("churn_risks", {}).items():
        lines.append(f"- **{risk} Risk: ** {count}")

    lines += [
        "",
        f"### ⚠️ Estimated Churn Rate: {analytics.get('churn_rate_percent', 0)}%",
        "",
        "---",
        "",
        "## 🚨 High Churn Risk Users",
        ""
    ]

    for u in analytics.get("high_churn_users", []):
        lines.append(f"- **User {u['user_id']}:** {u['key_issue']}")
        lines.append(f"  > \" {u['feedback']}\"")
        lines.append("")

    lines += [
        "---",
        "",
        "## 🧾 Full Feedback Analysis",
        ""
    ]


    for r in results:
        lines += [
            f"### User {r.get('user_id')}",
            f"**Feedback:** {r.get('original_feedback')}",
            f"**Sentiment:** {r.get('sentiment')} | **Churn Risk:** {r.get('churn_risk')} | **Category:** {r.get('category')}",
            f"**Key Issue:** {r.get('key_issue')}",
            f"**Summary:** {r.get('summary')}",
            ""
        ]

    return "\n".join(lines)