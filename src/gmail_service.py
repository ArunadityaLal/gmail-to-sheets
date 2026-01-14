from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import os, pickle
from config import GMAIL_SCOPES



def get_gmail_service():
    creds = None
    if os.path.exists("token_gmail.pkl"):
        with open("token_gmail.pkl", "rb") as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials/credentials.json", GMAIL_SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token_gmail.pkl", "wb") as token:
            pickle.dump(creds, token)

    return build("gmail", "v1", credentials=creds)
