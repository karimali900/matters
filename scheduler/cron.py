# Inside scheduler/cron.py
import asyncio
import json
import os
from datetime import datetime
from alerts.email_alerts import ExecutiveReporter

async def run_daily_executive_report():
    """Compiles the metrics from live_intel.json and emails management."""
    if not os.path.exists("live_intel.json"):
        print("⚠️ [CRON]: No pipeline metrics available to compile.")
        return

    try:
        with open("live_intel.json", "r") as f:
            live_data = json.load(f)

        records_summary = [{
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "topic": live_data.get("active_topic", "General"),
            "text": "Automated system baseline cron snapshot.",
            "sentiment": "Evaluated",
            "trend_score": live_data.get("intel_score", 0),
            "risk_level": live_data.get("threat_level", "LOW"),
            "prediction": "STABLE"
        }]

        reporter = ExecutiveReporter()
        filename = f"daily_report_{datetime.now().strftime('%Y%m%d')}.csv"
        csv_path = reporter.generate_csv_report(filename, records_summary)

        reporter.send_executive_email(
            report_filepath=csv_path,
            summary_stats={
                "primary_topic": live_data.get("active_topic", "N/A"),
                "max_trend_score": live_data.get("intel_score", 0),
                "highest_risk": live_data.get("threat_level", "LOW"),
                "final_prediction": "PROCESSED"
            },
            recipient_email="90.karim@gmail.com" # 👈 Change to your client/management email
        )
    except Exception as e:
        print(f"❌ [CRON ERROR]: Failed to generate scheduled email: {e}")

async def start_cron_scheduler():
    """An infinite background loop that triggers every 24 hours (or custom intervals)."""
    print("⏰ [CRON]: Scheduler daemon active and tracking background time...")

    while True:
        # For testing, you can change this to trigger every 60 seconds.
        # For production midnight execution: check if current time matches target hour.
        await asyncio.sleep(86400) # Sleep for 24 hours
        await run_daily_executive_report()
