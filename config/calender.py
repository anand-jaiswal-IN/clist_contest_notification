from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle
import os
from config import settings

SCOPES = [scope for scope in settings.SCOPES.split(",") if scope]
GOOGLE_CALENDAR_CREDENTIALS_FILE = settings.GOOGLE_CALENDAR_CREDENTIALS_FILE


def get_calendar_service() -> object:
    """Authenticates and returns the Google Calendar service."""
    creds = None

    if os.path.exists("token.pkl"):
        with open("token.pkl", "rb") as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                GOOGLE_CALENDAR_CREDENTIALS_FILE, SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token.pkl", "wb") as token:
            pickle.dump(creds, token)

    return build("calendar", "v3", credentials=creds)


def create_calendar_event(contest: dict) -> None:
    """Creates a calendar event for the given contest."""
    event = {
        "summary": contest["event"],
        "description": f"{contest['host']}\n{contest['href']}",
        "start": {"dateTime": contest["start"], "timeZone": "UTC"},
        "end": {"dateTime": contest["end"], "timeZone": "UTC"},
        "source": {
            "title": "Contest Link",
            "url": contest["href"],
        },
    }

    service = get_calendar_service()

    service.events().insert(calendarId="primary", body=event).execute()


def create_bulk_calendar_events(contests: list) -> None:
    """Creates calendar events for a list of contests."""

    for contest in contests:
        create_calendar_event(contest)
