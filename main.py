from feedback_batch_processor import process_feedback_batch

from analytics_engine import load_feedback

from report_generator import generate_report, save_report

from email_sender import send_email

import time


def main():
    print("\n⚡Starting SaaS Feedback Intelligence Pipeline....\n")

    #Step 1: Process raw Feedback
    print("Step 1️⃣ Processing feedback batch...")
    process_feedback_batch()

    time.sleep(2)

    #Step 2: Load analyzed Feedback
    print("\nStep 2️⃣ Loading analyzed feedback...")
    data = load_feedback()

    time.sleep(2)

    #Step 3: Generate intelligence report:
    print("\nStep 3️⃣ Generating intelligence report...")
    report = generate_report(data)

    time.sleep(2)

    #Step 4: Save report:
    print("\nStep 4️⃣ Saving report....")
    save_report(report)

    time.sleep(2)

    #Step 5: Send Email:
    print("\nStep 5️⃣ Sending report email...")
    try:
        send_email(report)
        print("\nReport sent Successfully! ")
    except Exception as e:
        print(f"An Unknow error occurred: {e}")

    print("\n🎊 Pipeline Completed successfully! ")

if __name__ == "__main__":
    main()