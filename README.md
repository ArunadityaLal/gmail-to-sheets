# Gmail to Google Sheets Automation

**Author:** Arunaditya Lal

## 📖 Overview
This project is a Python automation system that reads unread emails from a Gmail inbox using the Gmail API and logs them into a Google Sheet using the Google Sheets API.

Each email is appended as a new row containing:
- From (sender email)
- Subject
- Date received
- Content (plain text)

OAuth 2.0 authentication is used (no service accounts).

---

## 🏗️ Architecture Overview

Gmail Inbox  
↓ (Gmail API – OAuth 2.0)  
Email Fetch & Parse   
↓  
Duplicate Check (processed_ids.txt)  
↓  
Google Sheets Append (Sheets API)

---

## 📂 Project Structure

gmail-to-sheets/  
│  
├── src/  
│   ├── gmail_service.py  
│   ├── sheets_service.py  
│   ├── email_parser.py  
│   └── main.py  
│  
├── credentials/  
│   └── credentials.json (DO NOT COMMIT)  
│  
├── proofs/  
│   ├── gmail_unread_inbox.png  
│   ├── oauth_consent.png  
│   └── sheet_data.png  
│  
├── config.py  
├── processed_ids.txt  
├── requirements.txt  
├── README.md  
└── .gitignore  

---

## ⚙️ Setup Instructions

### 1. Create Google Cloud Project
- Go to Google Cloud Console
- Create a new project

### 2. Enable APIs
- Enable Gmail API
- Enable Google Sheets API

### 3. Configure OAuth Consent Screen
- User type: External
- App name: gmailToSheets
- Add scopes:
  - Gmail (read/modify)
  - Google Sheets (edit)
- Add your Gmail as a test user

### 4. Create OAuth Credentials
- Create OAuth Client ID
- Application type: Desktop App
- Download credentials.json
- Place it inside credentials/

### 5. Install Dependencies

    pip install -r requirements.txt

### 6. Run the Script

    python -m src.main

---

## ⚙️ Configuration

Before running the script, configure the Google Sheet ID.

Open `config.py` and set:

```python
SPREADSHEET_ID = "your_google_sheet_id_here"
```
The Sheet ID can be found in the Google Sheets URL:
```bash
https://docs.google.com/spreadsheets/d/<SPREADSHEET_ID>/edit
Note: The spreadsheet must be accessible to the Gmail account used during OAuth authentication.
```

## 🔐 OAuth Flow Explanation
- Uses OAuth 2.0 Desktop flow
- First run opens browser for user consent
- Access & refresh tokens are stored locally
- Tokens are reused on subsequent runs

---

## ♻️ Duplicate Prevention Logic
- Each processed email’s Gmail Message ID is stored in processed_ids.txt
- Before appending, the script checks this file
- Prevents duplicate rows across runs

---

## 💾 State Persistence Method
- processed_ids.txt is used to store email IDs
- Lightweight, readable, and persistent across executions
- Chosen for simplicity and transparency

---

## 📸 Proof of Execution
Screenshots included in proofs/:
- Gmail inbox with unread emails
- Google Sheet populated by the script
- OAuth consent screen

---

## 🧠 Challenges Faced
- Handling OAuth permissions for multiple APIs
- Resolving permission and scope issues
- Ensuring no duplicate emails were logged

Solved by:
- Separating Gmail and Sheets services
- Clearing tokens and reauthorizing with correct scopes
- Persisting processed email IDs

---

## ⚠️ Limitations
- Only processes unread inbox emails
- No logging output (silent execution)
- Not optimized for very large inboxes

---

## 🔒 Security Considerations
- credentials.json is not committed
- OAuth tokens are ignored via .gitignore
- No secrets stored in repository

---

## 🎥 Demo Video
```bash
https://drive.google.com/file/d/1Hg2XF3ar0IutL9hI_L1je324DpLiyUbW/view?usp=sharing
```
---

## 🔄 Re-run Behavior
- First run: unread emails → sheet
- Second run: no duplicates, no new rows

---

## ✅ Final Submission Checklist
✔ Public GitHub repository  
✔ README complete  
✔ Proof screenshots committed  
✔ No secrets committed  
✔ Ready for follow-up modification task  
