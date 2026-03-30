import csv
from feedback_analyzer import analyze_feedback
import json
import os

input_file = "data/feedback_batch.csv"
output_file = "data/feedback.json"


def process_feedback_batch():
    if os.path.exists(output_file):
        try:
            with open(output_file, "r") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = []
    else:
        data = []

    with open(input_file, "r", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            feedback_text = row["feedback"]
            print(f" Analyzing: {feedback_text}")

            result = analyze_feedback(feedback_text)
            result["user_id"] = row["user_id"]

            data.append(result)

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print(f"\n✅ Batch processing complete. {len(data)} feedback saved to {output_file}")
