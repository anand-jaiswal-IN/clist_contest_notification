import config.settings as settings
from contests import contest_under_24_hours, get_all_contests_and_save_json
from config.mail import send_bulk_emails
from config.calender import create_bulk_calendar_events


get_all_contests_and_save_json()
print('Fetched and saved all contests\' data to "./recent_contests/" folder.')


contests = contest_under_24_hours()
print(f"Found {len(contests)} contests starting within the next 24 hours.")
print("Contests details:")
for contest in contests:
    print(contest)
    print()  # Print a blank line between contests for better readability

print()

send_bulk_emails(contests)
print("Sent email notifications for contests starting within the next 24 hours.")

create_bulk_calendar_events(contests)
print("Created calendar events for contests starting within the next 24 hours.")
