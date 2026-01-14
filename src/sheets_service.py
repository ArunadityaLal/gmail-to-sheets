from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import os, pickle
from config import SHEETS_SCOPES, SPREADSHEET_ID


def get_sheets_service():
    creds = None
    if os.path.exists("token_sheets.pkl"):
        with open("token_sheets.pkl", "rb") as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials/credentials.json", SHEETS_SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token_sheets.pkl", "wb") as token:
            pickle.dump(creds, token)

    return build("sheets", "v4", credentials=creds)

def append_row(service, row):
    body = {"values": [row]}
    service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A:D",
        valueInputOption="RAW",
        body=body
    ).execute()
