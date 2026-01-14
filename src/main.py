from src.gmail_service import get_gmail_service
from src.sheets_service import get_sheets_service, append_row
from src.email_parser import extract_email_data
from config import STATE_FILE



def load_processed_ids():
    try:
        with open(STATE_FILE) as f:
            return set(f.read().splitlines())
    except FileNotFoundError:
        return set()

def save_processed_id(msg_id):
    with open(STATE_FILE, "a") as f:
        f.write(msg_id + "\n")

gmail = get_gmail_service()
sheets = get_sheets_service()

processed = load_processed_ids()

results = gmail.users().messages().list(
    userId="me",
    q="is:unread"
).execute()

messages = results.get("messages", [])

for msg in messages:
    if msg["id"] in processed:
        continue

    message = gmail.users().messages().get(
        userId="me", id=msg["id"], format="full"
    ).execute()

    data = extract_email_data(message)

    append_row(
        sheets,
        [data["from"], data["subject"], data["date"], data["content"]]
    )

    gmail.users().messages().modify(
        userId="me",
        id=msg["id"],
        body={"removeLabelIds": ["UNREAD"]}
    ).execute()

    save_processed_id(msg["id"])
