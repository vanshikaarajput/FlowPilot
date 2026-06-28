
#  BUSINESS COMMUNICATIONS AUTOMATION — DAY 3
#  Topic: Real Gmail API + Slack + Secrets + Scheduling


print("=== SECTION 1: ENVIRONMENT VARIABLES (.env) ===\n")



import os
from dotenv import load_dotenv  # pip install python-dotenv


load_dotenv()


slack_webhook = os.getenv("SLACK_WEBHOOK_URL")
gmail_user    = os.getenv("GMAIL_USER")

print(f"SLACK_WEBHOOK_URL loaded: {'✅ Yes' if slack_webhook else '❌ Not set yet'}")
print(f"GMAIL_USER loaded:        {'✅ Yes' if gmail_user    else '❌ Not set yet'}")

print("""
📝 ACTION REQUIRED:
   1. Create a file called   .env   in your FlowPilot folder
   2. Add these lines to it:

      SLACK_WEBHOOK_URL=paste_your_webhook_url_here
      GMAIL_USER=your_email@gmail.com

   We'll get the real values in Sections 2 and 3 below.

   
""")

if not os.path.exists(".gitignore"):
    with open(".gitignore", "w") as f:
        f.write(".env\n")
        f.write("credentials.json\n")
        f.write("token.json\n")
        f.write("__pycache__/\n")
        f.write("*.pyc\n")
    print("✅ Created .gitignore — your secrets are protected from GitHub\n")
else:
    print("✅ .gitignore already exists\n")


# SECTION 2: SLACK — SEND REAL MESSAGES


print("=== SECTION 2: SLACK MESSAGES ===\n")


import requests
import json
import datetime

def send_slack_message(message, webhook_url=None):
    """
    Sends a real message to your Slack channel.
    Uses the webhook URL from your .env file.
    """
    url = webhook_url or os.getenv("SLACK_WEBHOOK_URL")

    if not url or url == "your_slack_webhook_url_here":
        print(f"  ⏭️  [SIMULATED] Slack → '{message}'")
        print(f"      (Set SLACK_WEBHOOK_URL in .env to send for real)\n")
        return False

    try:
        payload  = {"text": message}
        response = requests.post(
            url,
            data=json.dumps(payload),
            headers={"Content-Type": "application/json"},
            timeout=5
        )

        if response.status_code == 200:
            print(f"  ✅ Slack message sent: '{message}'\n")
            return True
        else:
            print(f"  ❌ Slack error {response.status_code}: {response.text}\n")
            return False

    except requests.exceptions.ConnectionError:
        print(f"  ❌ No internet connection — could not send Slack message\n")
        return False

    except Exception as e:
        print(f"  ❌ Unexpected error: {e}\n")
        return False


def send_slack_alert(email_from, email_subject):
    """Formats and sends a proper urgent alert to Slack."""
    timestamp = datetime.datetime.now().strftime("%H:%M on %b %d")
    message   = (
        f"🚨 *URGENT EMAIL ALERT* | {timestamp}\n"
        f"*From:* {email_from}\n"
        f"*Subject:* {email_subject}\n"
        f"_FlowPilot detected this as high priority_"
    )
    send_slack_message(message)



print("Testing Slack integration:")
send_slack_message("👋 FlowPilot is online and monitoring your inbox!")
send_slack_alert("ceo@bigclient.com", "URGENT: Contract expires Friday")


# SECTION 3: GMAIL API — READ REAL EMAILS


print("=== SECTION 3: GMAIL API ===\n")

# Check if Gmail credentials exist
GMAIL_READY = os.path.exists("credentials.json")

if GMAIL_READY:
    print("✅ credentials.json found — Gmail API ready\n")
else:
    print("⚠️  credentials.json not found yet.")
    print("   Follow the setup steps above, then re-run this file.\n")
    print("   For now, we'll use simulated emails to keep moving.\n")


def get_gmail_service():
    """
    Authenticates with Gmail API and returns a service object.
    Opens browser on first run. Fully automatic after that.
    """
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build

    SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
    creds  = None

    # If we already authorized before, load saved token
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    # If no valid token, open browser to authorize
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow  = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)

        # Save token so we don't need to re-authorize next time
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def fetch_unread_emails(max_results=10):
    """
    Fetches unread emails from Gmail.
    Returns a list of email dicts (same format as Day 1 & 2!).
    """
    if not GMAIL_READY:
        # Return simulated emails so code keeps running
        print("📭 [SIMULATED] Using fake emails (add credentials.json for real Gmail)\n")
        return [
            {"from": "ceo@bigclient.com",   "subject": "URGENT: Contract expires Friday", "body": "Please review today", "id": "fake_001"},
            {"from": "billing@vendor.com",   "subject": "Invoice #1042 - Payment Due",     "body": "Amount: $4,200",      "id": "fake_002"},
            {"from": "lead@startup.io",      "subject": "Interested in your services",     "body": "Can we schedule a call?","id": "fake_003"},
        ]

    try:
        service  = get_gmail_service()
        results  = service.users().messages().list(
            userId="me",
            q="is:unread",          # only unread emails
            maxResults=max_results
        ).execute()

        messages     = results.get("messages", [])
        email_list   = []

        for msg in messages:
            msg_data = service.users().messages().get(
                userId="me",
                id=msg["id"],
                format="full"
            ).execute()

            headers = msg_data["payload"]["headers"]

            # Extract sender, subject from headers
            sender  = next((h["value"] for h in headers if h["name"] == "From"),    "Unknown")
            subject = next((h["value"] for h in headers if h["name"] == "Subject"), "No Subject")

            # Extract body text
            import base64
            body = ""
            payload = msg_data.get("payload", {})

            if "parts" in payload:
                for part in payload["parts"]:
                    if part["mimeType"] == "text/plain":
                        data = part["body"].get("data", "")
                        body = base64.urlsafe_b64decode(data).decode("utf-8", errors="ignore")
                        break
            elif "body" in payload:
                data = payload["body"].get("data", "")
                if data:
                    body = base64.urlsafe_b64decode(data).decode("utf-8", errors="ignore")

            email_list.append({
                "id"     : msg["id"],
                "from"   : sender,
                "subject": subject,
                "body"   : body[:500]  # first 500 chars
            })

        print(f"✅ Fetched {len(email_list)} unread emails from Gmail\n")
        return email_list

    except Exception as e:
        print(f"❌ Gmail API error: {e}")
        print("   Check credentials.json and try again.\n")
        return []


# Fetch emails (real or simulated)
print("Fetching unread emails...")
emails = fetch_unread_emails(max_results=5)



print("=== SECTION 4: FULL AUTOMATION PIPELINE ===\n")

LOG_FILE     = "email_log.txt"
URGENT_WORDS = ["urgent", "asap", "critical", "emergency", "important", "immediately"]

def is_urgent(subject):
    return any(word in subject.lower() for word in URGENT_WORDS)

def log_action(sender, subject, action):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry     = f"[{timestamp}] {action} | FROM: {sender} | SUBJECT: {subject}\n"
    try:
        with open(LOG_FILE, "a") as f:
            f.write(entry)
    except Exception as e:
        print(f"  ⚠️  Log write failed: {e}")

def process_email(email):
    """
    Full pipeline for one email.
    Same logic as Day 2 — now connected to real Gmail + Slack.
    """
    sender  = email.get("from",    "unknown")
    subject = email.get("subject", "no subject")
    body    = email.get("body",    "")

    print(f"📨  '{subject}'")
    print(f"    From: {sender}")

    if is_urgent(subject):
        print(f"    🚨 URGENT → Slack alert sent")
        send_slack_alert(sender, subject)
        log_action(sender, subject, "URGENT_SLACK_ALERT_SENT")

    elif "invoice" in subject.lower() or "payment" in subject.lower():
        print(f"    💰 Finance email → forwarded to accounts")
        log_action(sender, subject, "FORWARDED_TO_ACCOUNTS")

    elif "interested" in subject.lower() or "call" in subject.lower():
        print(f"    🤝 Lead email → added to CRM queue")
        log_action(sender, subject, "ADDED_TO_CRM_QUEUE")
        # Next week: auto-reply with calendar link

    else:
        print(f"    📋 Standard → queued for review")
        log_action(sender, subject, "QUEUED_FOR_REVIEW")

    print()

# Run the pipeline on all fetched emails
print(f"Running pipeline on {len(emails)} emails...\n")
for email in emails:
    process_email(email)


print("=== SECTION 5: SCHEDULING ===\n")

# pip install schedule
try:
    import schedule
    import time

    SCHEDULER_AVAILABLE = True
except ImportError:
    SCHEDULER_AVAILABLE = False
    print("⚠️  'schedule' not installed. Run:  pip install schedule\n")


def automation_job():
    """
    This is what runs every hour.
    One function. Complete pipeline. Runs itself.
    """
    print(f"\n{'='*50}")
    print(f"⏰ SCHEDULED RUN — {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*50}\n")

    emails = fetch_unread_emails(max_results=10)
    for email in emails:
        process_email(email)

    print(f"✅ Automation run complete. Next run in 1 hour.\n")


if SCHEDULER_AVAILABLE:
    print("Scheduler is ready. Here's how to use it:\n")
    print("   schedule.every(1).hours.do(automation_job)   # every hour")
    print("   schedule.every().day.at('09:00').do(automation_job)  # every day at 9am")
    print("   schedule.every(30).minutes.do(automation_job)  # every 30 min\n")

    print("Running a quick demo (1 scheduled check, then exits)...\n")

    # Run once immediately to demo
    automation_job()

    # To run on a real schedule, uncomment these lines:
    # schedule.every(1).hours.do(automation_job)
    # while True:
    #     schedule.run_pending()
    #     time.sleep(60)

    print("💡 To run on a real schedule:")
    print("   Uncomment the last 3 lines in Section 5 of this file")
    print("   Then run:  python day3_real_automation.py")
    print("   It will check emails every hour until you press Ctrl+C\n")

else:
    print("Install schedule first:  pip install schedule")
    print("Then re-run this file.\n")

