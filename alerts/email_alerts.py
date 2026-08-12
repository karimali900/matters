# Inside alerts/email_alerts.py
import csv
import os
import smtplib
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

class ExecutiveReporter:
    def __init__(self, export_dir="data/exports"):
        self.export_dir = export_dir
        os.makedirs(self.export_dir, exist_ok=True)

    def generate_csv_report(self, filename, records):
        """Generates a structured CSV report from processed pipeline items."""
        filepath = os.path.join(self.export_dir, filename)

        # Define field headers matching your data properties
        headers = ["Timestamp", "Topic", "Processed Text", "Sentiment", "Trend Score", "Risk Level", "Prediction"]

        with open(filepath, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            for row in records:
                writer.writerow([
                    row.get("timestamp", ""),
                    row.get("topic", ""),
                    row.get("text", ""),
                    row.get("sentiment", ""),
                    row.get("trend_score", 0),
                    row.get("risk_level", "none"),
                    row.get("prediction", "STABLE")
                ])
        print(f"📄 [REPORTER]: CSV export written to {filepath}")
        return filepath

    def send_executive_email(self, report_filepath, summary_stats, recipient_email):
        """Compiles a polished HTML executive summary and sends it with the attached CSV."""

        # ⚠️ Change these values to your production SMTP relay settings or environment variables
        SMTP_SERVER = "smtp.gmail.com"
        SMTP_PORT = 587
        SENDER_EMAIL = "90.karim@gmail.com"
        SENDER_PASSWORD = "rakpehjuldjyzazr"

        # Create multi-part message container
        msg = MIMEMultipart("mixed")
        msg["Subject"] = f"📊 REALTIME INTEL REPORT: {summary_stats.get('primary_topic', 'System Status').upper()}"
        msg["From"] = f"Intel Core Engine <{SENDER_EMAIL}>"
        msg["To"] = recipient_email

        # 1. Compile the HTML body report for management
        html_content = f"""
        <html>
        <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6;">
            <div style="background-color: #0f172a; padding: 20px; text-align: center; color: #ffffff;">
                <h1 style="margin: 0; font-size: 24px;">REALTIME INTEL EXEC SUMMARY</h1>
                <p style="margin: 5px 0 0 0; color: #38bdf8;">Automated System Status Distribution</p>
            </div>
            <div style="padding: 20px; border: 1px solid #e2e8f0; border-top: none;">
                <p>Hello Management Team,</p>
                <p>The processing cycle has completed. Here is the operational summary snapshot:</p>

                <table style="width: 100%; border-collapse: collapse; margin: 20px 0;">
                    <tr style="background-color: #f8fafc;">
                        <th style="padding: 10px; border: 1px solid #cbd5e1; text-align: left;">Metric Domain</th>
                        <th style="padding: 10px; border: 1px solid #cbd5e1; text-align: left;">Value / Level</th>
                    </tr>
                    <tr>
                        <td style="padding: 10px; border: 1px solid #cbd5e1;"><b>Primary Active Focus Topic</b></td>
                        <td style="padding: 10px; border: 1px solid #cbd5e1; color: #0284c7;"><b>{summary_stats.get('primary_topic', 'N/A')}</b></td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; border: 1px solid #cbd5e1;"><b>Max Calculated Trend Score</b></td>
                        <td style="padding: 10px; border: 1px solid #cbd5e1;">{summary_stats.get('max_trend_score', 0)}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; border: 1px solid #cbd5e1;"><b>Critical Threat Status</b></td>
                        <td style="padding: 10px; border: 1px solid #cbd5e1; color: #dc2626; font-weight: bold;">{summary_stats.get('highest_risk', 'NONE').upper()}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; border: 1px solid #cbd5e1;"><b>System Forecast Status</b></td>
                        <td style="padding: 10px; border: 1px solid #cbd5e1; font-weight: bold;">{summary_stats.get('final_prediction', 'STABLE')}</td>
                    </tr>
                </table>

                <p style="background-color: #fff9db; padding: 10px; border-left: 4px solid #fab005;">
                    💡 <b>System Notice:</b> Full audit lists containing historical event logs, dialect mapping, and semantic vector clusters have been compiled into the attached report.
                </p>

                <br>
                <p style="font-size: 12px; color: #64748b;">This is an automated delivery from your trends execution cluster. Do not reply directly.</p>
            </div>
        </body>
        </html>
        """
        msg.attach(MIMEText(html_content, "html"))

        # 2. Attach the generated CSV file
        try:
            with open(report_filepath, "rb") as f:
                attachment = MIMEApplication(f.read(), _subtype="csv")
                attachment.add_header("Content-Disposition", "attachment", filename=os.path.basename(report_filepath))
                msg.attach(attachment)
        except Exception as e:
            print(f"❌ Failed to attach report file: {e}")
            return False

        # 3. Send email via SMTP relay
        try:
            print(f"📨 [SMTP]: Connecting to server {SMTP_SERVER}...")
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.starttls()  # Secure Connection
                server.login(SENDER_EMAIL, SENDER_PASSWORD)
                server.sendmail(SENDER_EMAIL, recipient_email, msg.as_string())
            print(f"🚀 [SMTP]: Executive report successfully delivered to {recipient_email}")
            return True
        except Exception as e:
            print(f"❌ [SMTP ERROR]: Delivery failed: {e}")
            return False
