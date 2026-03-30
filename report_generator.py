from analytics_engine import *
from datetime import datetime

data = load_feedback()

#Generating Report:
def generate_report(data):
    timestamp = datetime.now().strftime("%Y_%m_%d %H:%M:%S")

    report = "# 🚀 SaaS Product Intelligence Report\n\n"

    report += f"_Report generated on : {timestamp}_\n\n"

    report += "## 🧠 CEO Summary\n"
    report += ceo_summary(data) + "\n\n"
    report += "##📄 Category Issues\n"



    category_data = category_percentage(data)

    for category, percent in category_data.items():
        report += f"- {category}: {percent}% of users\n"


    report += "\n## 😊 Sentiment Overview\n"

    sentiment_data = sentiment_percentages(data)

    for sentiment, percent in sentiment_data.items():
        report += f"- {sentiment}: {percent}%\n"


    report += "\n## 📉 Churn Risk\n"

    report += f"- {churn_percentage(data)}% of users are at risk of churning\n"


    report += "\n## 🔥 Top Product Issues\n"

    issues = top_issues(data)

    for issue, count in issues:
        report += f"- {issue} ({count} reports)\n"


    report += "\n## 🤖 AI Recommendations\n"

    recs = generate_recommendation(data)

    for rec in recs:
        report += f"- {rec}\n"

    return report



def save_report(report):
    with open("weekly_report.md", "w", encoding="utf-8") as file:
        file.write(report)


if __name__ == '__main__':
    data = load_feedback()
    report = generate_report(data)
    save_report(report)
    print(f"☑️Weekly report generated: weekly_report.md")

