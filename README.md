# Clist Contest Notifier

## Description
This project is using `clist api` to fetch upcoming contests from different platforms and send email and set to google calendar if contest occurs in 24 hours.

## Installation

```bash
pip install -r requirements.txt
OR
uv sync
```


## Configuration

- Set `Google App Password` from your own account for sending emails.

- From `Google cloud console`, make a project and enable `Google Calendar API`. Setup to use Google Calendar API for creating events in google calendar ([Read Docs](https://developers.google.com/workspace/calendar/api/guides/overview)).

- Download the credentails while setup OAuth Consent and copy in the same directory of README.md file (this file) with the name `google_calender_credentials.json`.

- Change the `example.env` file to `.env`. Enter the correct key value pair of .env file.

## Usage

```bash
python main.py
OR
uv run main.py
```

## Features
- Send email and create google calendar events for upcoming contests just by running the a `cron` in linux based system or `Windows Task Scheduler` in windows for every 24 hour automatically.