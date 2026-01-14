import base64
from bs4 import BeautifulSoup

def extract_email_data(message):
    headers = message["payload"]["headers"]
    data = {}

    for h in headers:
        if h["name"] == "From":
            data["from"] = h["value"]
        elif h["name"] == "Subject":
            data["subject"] = h["value"]
        elif h["name"] == "Date":
            data["date"] = h["value"]

    body = ""
    parts = message["payload"].get("parts", [])
    for part in parts:
        if part["mimeType"] == "text/plain":
            body = base64.urlsafe_b64decode(
                part["body"]["data"]
            ).decode("utf-8", errors="ignore")

        elif part["mimeType"] == "text/html" and not body:
            html = base64.urlsafe_b64decode(
                part["body"]["data"]
            ).decode("utf-8", errors="ignore")
            body = BeautifulSoup(html, "html.parser").get_text()

    data["content"] = body.strip()
    return data
