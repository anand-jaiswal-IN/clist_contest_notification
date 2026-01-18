from config.mail import send_email
from config.calender import create_calendar_event

contest = {
    "duration": 7200,
    "end": "2026-01-21T16:30:00",
    "event": "Starters 222",
    "host": "codechef.com",
    "href": "https://www.codechef.com/START222",
    "id": 64379562,
    "n_problems": None,
    "n_statistics": None,
    "parsed_at": None,
    "problems": None,
    "resource": "codechef.com",
    "resource_id": 2,
    "start": "2026-01-21T14:30:00",
}


def test_send_email():
    try:
        send_email(contest)
        print("Email sent successfully.")
    except Exception as e:
        print(f"Failed to send email: {e}")


def test_calender_event():
    try:
        create_calendar_event(contest)
        print("Calendar event created successfully.")
    except Exception as e:
        print(f"Failed to create calendar event: {e}")


# test_send_email()
# test_calender_event()
