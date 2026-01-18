from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import smtplib
import os
from config import settings

EMAIL_FROM = settings.EMAIL_FROM
EMAIL_TO = settings.EMAIL_TO
EMAIL_PASSWORD = settings.EMAIL_PASSWORD
EMAIL_SMTP_SERVER = settings.EMAIL_SMTP_SERVER
EMAIL_SMTP_PORT = int(settings.EMAIL_SMTP_PORT)
LOCAL_TIMEZONE = settings.LOCAL_TIMEZONE


def utc_to_local(utc_time_str: str) -> str:
    """Converts a UTC time string to local time string."""
    from datetime import datetime
    import pytz

    timezone = pytz.timezone(LOCAL_TIMEZONE)

    utc_time = datetime.strptime(utc_time_str, "%Y-%m-%dT%H:%M:%S")
    utc_time = utc_time.replace(tzinfo=pytz.utc)
    local_tz = timezone
    local_time = utc_time.astimezone(local_tz)

    return local_time.strftime("%Y-%m-%d %I:%M:%S %p")


def get_email_format(contest: dict) -> str:
    """Returns the HTML email format for the contest notification."""

    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <title>Coding Contest Reminder</title>
</head>
<body style="margin:0; padding:0; background-color:#f4f6f8; font-family: Arial, Helvetica, sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" style="background-color:#f4f6f8; padding:20px;">
    <tr>
      <td align="center">
        <table width="600" cellpadding="0" cellspacing="0" style="background-color:#ffffff; border-radius:8px; overflow:hidden; box-shadow:0 2px 8px rgba(0,0,0,0.05);">
          
          <tr>
            <td style="background-color:#1f2937; color:#ffffff; padding:20px; text-align:center;">
              <h2 style="margin:0; font-size:22px;">🚀 Coding Contest Reminder</h2>
            </td>
          </tr>

          <tr>
            <td style="padding:24px; color:#111827;">
              <p style="margin-top:0; font-size:15px;">
                This is a reminder for the upcoming coding contest from
                <strong>Clist API Service</strong>.
              </p>

              <table width="100%" cellpadding="6" cellspacing="0" style="border-collapse:collapse; margin-top:16px;">
                <tr>
                  <td style="font-weight:bold; width:150px;">Contest Name</td>
                  <td>{contest["event"]}</td>
                </tr>
                <tr>
                  <td style="font-weight:bold;">Platform</td>
                  <td>{contest["host"]}</td>
                </tr>
                <tr>
                  <td style="font-weight:bold;">Start Time</td>
                  <td>{utc_to_local(contest["start"])}</td>
                </tr>
                <tr>
                  <td style="font-weight:bold;">End Time</td>
                  <td>{utc_to_local(contest["end"])}</td>
                </tr>
                <tr>
                  <td style="font-weight:bold;">Duration</td>
                  <td>{contest["duration"] / 3600} hours</td>
                </tr>
              </table>

              <div style="text-align:center; margin-top:24px;">
                <a href="{contest["href"]}"
                   style="background-color:#2563eb; color:#ffffff; padding:12px 20px; text-decoration:none; border-radius:6px; font-weight:bold; display:inline-block;">
                  View Contest
                </a>
              </div>

              <p style="margin-top:24px; font-size:14px; color:#374151;">
                Best of luck, and happy coding! 🎯
              </p>
            </td>
          </tr>

          <tr>
            <td style="background-color:#f9fafb; padding:14px; text-align:center; font-size:12px; color:#6b7280;">
              This reminder was generated automatically using the Clist API.
            </td>
          </tr>

        </table>
      </td>
    </tr>
  </table>
</body>
</html>
"""


def send_email(contest: dict) -> None:
    """Sends an email notification about the upcoming contest."""

    msg = MIMEMultipart()
    msg["From"] = EMAIL_FROM
    msg["To"] = EMAIL_TO
    msg["Subject"] = f"Contest Reminder: {contest['event']}"

    msg.attach(MIMEText(get_email_format(contest), "html"))

    with smtplib.SMTP_SSL(EMAIL_SMTP_SERVER, EMAIL_SMTP_PORT) as server:
        server.login(EMAIL_FROM, EMAIL_PASSWORD)
        server.send_message(msg)


def send_bulk_emails(contests: list) -> None:
    """Sends email notifications for a list of contests."""

    for contest in contests:
        send_email(contest)
