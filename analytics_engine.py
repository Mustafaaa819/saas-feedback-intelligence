import json

#Loading Feedback
def load_feedback():
    with open("data/feedback.json", "r") as file:
        data = json.load(file)

    return data

#Count Feedback per Category:
def category_counts(data):
    counts = {}

    for item in data:
        category = item["category"]

        if category in counts:
            counts[category] += 1

        else:
            counts[category] = 1

    return counts

#Sentiments Summary:
def sentiment_summary(data):
    counts = {
        "Positive": 0,
        "Negative": 0,
        "Neutral": 0,
    }

    for item in data:
        sentiment = item["sentiment"]

        counts[sentiment] += 1
    return counts


#High Churn Users:
def high_churn_users(data):
    risky_users = []

    for item in data:

        if item["churn_risk"] == "High":
            risky_users.append(item)

    return risky_users

#Counting key_issues:
def issue_counts(data):
    counts = {}

    for item in data:
        issue = item["key_issue"]

        if issue in counts:
            counts[issue] += 1
        else:
            counts[issue] = 1

    return counts



#Top Issues:
def top_issues(data, top_n = 3):
    counts = issue_counts(data)

    sorted_issues = sorted(
        counts.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return sorted_issues[:top_n]




#Generating Category% Analytics
def category_percentage(data):
    counts = category_counts(data)

    total = len(data)

    percentages = {}

    for category, count in counts.items():
        percent = (count/total)*100

        percentages[category] = round(percent, 2)

    return percentages


#Sentiment Percentages:
def sentiment_percentages(data):
    counts = sentiment_summary(data)

    total = len(data)

    percentages = {}

    for sentiment, count in counts.items():
        percent = (count/total)*100

        percentages[sentiment] = round(percent, 2)

    return percentages


#Churn percentages:
def churn_percentage(data):
    total = len(data)

    high_risk = len(high_churn_users(data))

    percent = (high_risk/total)*100

    return round(percent, 2)


#AI Recommendation Function:
def generate_recommendation(data):
    sentiment_data = sentiment_percentages(data)
    churn = churn_percentage(data)
    issues = top_issues(data)

    negative = sentiment_data["Negative"]

    recommendation = []

    #Sentiment Check:
    if negative > 50:
        recommendation.append(
            "user Sentiment is largely negative. Investigate product pain points immediately."
        )

    if churn > 40:
        recommendation.append(
            "High Churn risk detected. Prioritize fixing major user frustrations. "
        )


    if issues:
        main_issue = issues[0][0]

        recommendation.append(
            f"The most reported problem is '{main_issue}'. Addressing this could significantly improve user satisfaction."
        )

    return recommendation



#1 line CEO summary:
def ceo_summary(data):

    sentiment = sentiment_percentages(data)
    churn = churn_percentage(data)
    issues = top_issues(data)

    negative = sentiment["Negative"]

    main_issue = issues[0][0] if issues else "user complaints"

    summary = ""

    if churn > 50:
        summary = f"⚠️ Product health is at risk. {churn}% of users may churn, mainly due to '{main_issue}'."

    elif negative > 50:
        summary = f"⚠️ User frustration is rising. {negative}% negative sentiment driven by '{main_issue}'."

    else:
        summary = f"✅ Product sentiment is relatively stable, though '{main_issue}' remains the most reported issue."

    return summary






if __name__ == '__main__':
    data = load_feedback()

    print("\nCategory Percentages: ")
    category_data = category_percentage(data)
    for category, percent in category_data.items():
        print(f"📄 {category}: {percent}%")

    print("\nSentiment Analysis: ")
    sentiment_data = sentiment_percentages(data)
    for sentiment, percent in sentiment_data.items():
        print(f"•  {sentiment}: {percent}%")

    print("\nChurn Percentage: ")
    print(f"📉 Churn Risk Users:  {churn_percentage(data)}%")

    print("\nTop Product Issues: ")
    issues = top_issues(data)

    for issue, count in issues:
        print(f"🈸 {issue}: {count} reports.")

    print("\nAI Recommendation: ")
    recommendations = generate_recommendation(data)

    for rec in recommendations:
        print(f"→ {rec}")


















