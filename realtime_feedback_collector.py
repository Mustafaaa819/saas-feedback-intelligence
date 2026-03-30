from feedback_analyzer import analyze_feedback
import json
import os

#User Feedback
feedback = input("Enter User feedback: ")

#Send Feedback to AI
analysis = analyze_feedback(feedback)

#Print Result:
print("\nAI Analysis: ")
print(json.dumps(analysis, indent=4))

file_path = "data/feedback.json"

if os.path.exists(file_path):
    try:
        with open(file_path, "r") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        data = []
else:
    data = []

data.append(analysis)
with open(file_path, "w") as file:
    json.dump(data, file, indent=4)

print("\nFeedback Saved successfully! ")
