from datetime import datetime, timedelta, timezone
import requests
import json
from config.clist import get_complete_uri
import glob
from dateutil.parser import isoparse
from config import settings
from os import path

endpoint = "/contest"

FOLDER_NAME = "recent_contests"


def get_response(uri: str) -> dict:
    """Fetches the response from the given URI and returns it as a JSON dictionary."""
    response = requests.get(uri)
    return response.json()


def save_response_as_json(
    response_json: dict, file_name: str, folder_name: str = FOLDER_NAME
) -> None:
    """Saves the response JSON to a file in the specified folder (default is 'recent_contests')."""
    with open(f"./{folder_name}/{file_name}.json", "w") as file:
        json.dump(response_json, file, indent=2)


def get_all_contests_and_save_json() -> list:
    """Extracts and returns the list of contests from the response JSON."""

    CONTESTS_HOST = settings.CONTESTS_HOST.split(",")

    queries = {}

    for host in CONTESTS_HOST:
        key = f"{host.replace('.', '_')}_contests"
        queries[key] = {"upcoming": "true", "host": host}

    responses: list[list[dict]] = []

    for name, query in queries.items():
        uri = get_complete_uri(endpoint, query)
        response_json = get_response(uri)["objects"]

        responses.append(response_json)

        # save each response to a separate file
        save_response_as_json(response_json, name)

    return responses


def contest_under_24_hours() -> list:
    """Fetches contests (from the recent_contests folder) that are starting within the next 24 hours."""

    now = datetime.now(timezone.utc)
    next_24h = now + timedelta(hours=24)
    next_24h_upcoming_contests = []

    folder_path = path.join(".", FOLDER_NAME)
    files = glob.glob(f"{folder_path}/*.json")

    for file in files:
        with open(file, "r") as f:
            contests = json.load(f)

            for contest in contests:
                start_time = isoparse(
                    contest["start"],
                ).astimezone(timezone.utc)
                if now <= start_time <= next_24h:
                    next_24h_upcoming_contests.append(contest)

    return next_24h_upcoming_contests
