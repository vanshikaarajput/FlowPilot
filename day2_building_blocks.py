
#  BUSINESS COMMUNICATIONS AUTOMATION — DAY 2
#  Topic: Files, Errors & Libraries


print("=== SECTION 1: WORKING WITH FILES ===\n")


with open("email_log.txt", "w") as log_file:
    log_file.write("=== EMAIL AUTOMATION LOG ===\n")
    log_file.write("Started processing emails...\n")
    log_file.write("Email 1: Processed from ceo@client.com\n")
    log_file.write("Email 2: Processed from hr@company.com\n")

print("✅ Log file created: email_log.txt")

with open("email_log.txt", "a") as log_file:
    log_file.write("Email 3: Processed from sales@lead.com\n")

print("✅ New entry added to log")


with open("email_log.txt", "r") as log_file:
    contents = log_file.read()

print("\n📄 Contents of email_log.txt:")
print(contents)

import datetime  
def log_email(sender, subject, action_taken):
    """Saves a record of every email action to a log file."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] FROM: {sender} | SUBJECT: {subject} | ACTION: {action_taken}\n"

    with open("email_log.txt", "a") as log_file:
        log_file.write(log_entry)

    print(f"  Logged → {log_entry.strip()}")

log_email("ceo@client.com",  "URGENT: Contract review",   "Slack alert sent to manager")
log_email("hr@company.com",  "Monthly Newsletter",         "Queued for review")
log_email("sales@lead.com",  "Interested in your product", "Auto-reply sent")

print("\n=== SECTION 2: ERROR HANDLING ===\n")

try:
    with open("file_that_doesnt_exist.txt", "r") as f:
        data = f.read()

except FileNotFoundError:
    print("⚠️  Log file not found. Creating a new one...")
    with open("file_that_doesnt_exist.txt", "w") as f:
        f.write("New log started.\n")
    print("✅ New file created successfully.\n")


def safe_read_email(email_dict, key):
    """
    Safely reads a value from an email dictionary.
    Returns None instead of crashing if the key doesn't exist.
    """
    try:
        return email_dict[key]

    except KeyError:
        print(f"  ⚠️  Field '{key}' not found in email data.")
        return None


email_good = {"from": "client@startup.com", "subject": "Hello", "body": "Test"}

email_bad  = {"from": "unknown@test.com"}

print("Reading from a complete email:")
print(f"  Subject: {safe_read_email(email_good, 'subject')}")
print(f"  Body:    {safe_read_email(email_good, 'body')}")

print("\nReading from an incomplete email:")
print(f"  Subject: {safe_read_email(email_bad, 'subject')}")  # missing!
print(f"  Body:    {safe_read_email(email_bad, 'body')}")    # missing!

print()

def send_slack_alert(message):
    """
    Simulates sending a Slack alert.
    'finally' runs no matter what — success OR failure.
    """
    try:
        import random
        if random.random() < 0.5:
            raise ConnectionError("Slack API timed out")  # fake error

        print(f"  ✅ Slack alert sent: '{message}'")

    except ConnectionError as e:
        print(f"  ❌ Failed to send Slack alert: {e}")
        print(f"  📋 Falling back → logged to file instead")
        log_email("SYSTEM", "Slack alert failed", str(e))

    finally:
        print(f"  🔁 Alert attempt complete (logged regardless of outcome)\n")


print("Testing Slack alerts with error handling:")
send_slack_alert("URGENT: New contract from CEO")
send_slack_alert("Server backup failed")
send_slack_alert("New lead from website")


print("=== SECTION 3: IMPORTING LIBRARIES ===\n")


import datetime   # dates and times
import json       # reading/writing JSON data (what APIs send you)
import os         # interact with your computer's file system
import random     # random numbers (useful for testing)

now = datetime.datetime.now()
print(f"Current time: {now.strftime('%Y-%m-%d %H:%M:%S')}")


email_from_api = '{"from": "ceo@client.com", "subject": "URGENT", "priority": "high"}'

parsed_email = json.loads(email_from_api)  # converts JSON string → Python dict
print(f"\nParsed email from API:")
print(f"  From:     {parsed_email['from']}")
print(f"  Subject:  {parsed_email['subject']}")
print(f"  Priority: {parsed_email['priority']}")

if os.path.exists("email_log.txt"):
    size = os.path.getsize("email_log.txt")
    print(f"\n✅ email_log.txt exists ({size} bytes)")
else:
    print("\n⚠️  email_log.txt not found")


try:
    import requests
    print("\n✅ 'requests' library is installed — you're API-ready!")
    REQUESTS_AVAILABLE = True
except ImportError:
    print("\n⚠️  'requests' not installed yet.")
    print("   Run this in your terminal:  pip install requests")
    REQUESTS_AVAILABLE = False


print("\n=== SECTION 4: YOUR FIRST REAL API CALL ===\n")

if REQUESTS_AVAILABLE:

    def fetch_random_user():
        """
        Calls a free public API and returns a fake user.
        Think of this as 'fetching a contact from your CRM'.
        """
        try:
            print("📡 Calling API: randomuser.me ...")
            response = requests.get("https://randomuser.me/api/", timeout=5)

            
            if response.status_code == 200:
                data    = response.json()   # converts API response to Python dict
                user    = data["results"][0]

                name    = f"{user['name']['first']} {user['name']['last']}"
                email   = user["email"]
                country = user["location"]["country"]
                phone   = user["phone"]

                print(f"  ✅ API call successful!")
                print(f"  Name:    {name}")
                print(f"  Email:   {email}")
                print(f"  Country: {country}")
                print(f"  Phone:   {phone}")

                return {"name": name, "email": email, "country": country}

            else:
                print(f"  ❌ API returned error: {response.status_code}")
                return None

        except requests.exceptions.Timeout:
            print("  ❌ API timed out. Try again.")
            return None

        except requests.exceptions.ConnectionError:
            print("  ❌ No internet connection.")
            return None

    # Fetch 2 fake contacts (like fetching 2 leads from your CRM)
    print("Fetching fake contacts from API:\n")
    for i in range(2):
        print(f"Contact {i+1}:")
        contact = fetch_random_user()
        if contact:
            //Simulate sending them a welcome email
            log_email(contact["email"], "Welcome to our platform!", "Welcome email sent")
        print()

else:
    print("⏭️  Skipping API section — install 'requests' first")
    print("   Run:  pip install requests\n")


print("=== SECTION 5: UPGRADED AUTOMATION ENGINE ===\n")
print("Simulating your automation with logs + error handling...\n")

# --- The full config at the top (easy to change) ---
LOG_FILE       = "email_log.txt"
URGENT_WORDS   = ["urgent", "asap", "critical", "emergency", "important"]
AUTO_REPLY_MSG = "Thank you for reaching out. We'll respond within 2 hours."

# --- Reusable functions (clean and professional) ---

def is_urgent(subject):
    """Returns True if subject contains any urgent keyword."""
    return any(word in subject.lower() for word in URGENT_WORDS)

def log_action(sender, subject, action):
    """Logs every action with a timestamp."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {action} | FROM: {sender} | SUBJECT: {subject}\n"
    try:
        with open(LOG_FILE, "a") as f:
            f.write(entry)
    except Exception as e:
        print(f"  ⚠️  Could not write to log: {e}")

def process_email(email):
    """The brain of the automation — decides what to do with each email."""
    sender  = email.get("from",    "unknown")
    subject = email.get("subject", "no subject")
    body    = email.get("body",    "")

    print(f"📨 Processing: '{subject}' from {sender}")

    try:
        if is_urgent(subject):
            //Urgent path
            print(f"   🚨 URGENT detected → Slack alert + priority log")
            log_action(sender, subject, "SLACK_ALERT_SENT")
            //In real project: send_slack_message("manager", subject)

        elif "invoice" in subject.lower() or "payment" in subject.lower():
            //Finance path
            print(f"   💰 Finance email → forwarded to accounts team")
            log_action(sender, subject, "FORWARDED_TO_ACCOUNTS")

        elif "unsubscribe" in body.lower():
            //Unsubscribe path
            print(f"   🚫 Unsubscribe request → removed from list")
            log_action(sender, subject, "UNSUBSCRIBED")

        else:
            //Default path
            print(f"   📋 Standard email → auto-reply sent + queued for review")
            log_action(sender, subject, f"AUTO_REPLY_SENT: {AUTO_REPLY_MSG}")

    except Exception as e:

        print(f"   ❌ Error processing this email: {e}")
        log_action(sender, subject, f"PROCESSING_ERROR: {e}")

    print()  //blank line between emails


# --- Simulated incoming emails (from Gmail API in real project) ---
incoming_emails = [
    {"from": "ceo@bigclient.com",    "subject": "URGENT: Contract expires Friday",       "body": "Please review today"},
    {"from": "billing@vendor.com",   "subject": "Invoice #1042 — Payment Due",           "body": "Amount: $4,200"},
    {"from": "random@newsletter.com","subject": "Your weekly digest",                     "body": "Click here to unsubscribe"},
    {"from": "lead@startup.io",      "subject": "Interested in your services",            "body": "Can we schedule a call?"},
    {"from": "boss@company.com",     "subject": "ASAP — Board presentation needs update", "body": "Change slide 7"},
    {},  # ← broken/empty email — watch how the error handling saves us!
]

print(f"Processing {len(incoming_emails)} incoming emails...\n")
for email in incoming_emails:
    process_email(email)

// the log file at the end
print("=" * 50)
print("📄 FINAL LOG FILE CONTENTS:")
print("=" * 50)
try:
    with open(LOG_FILE, "r") as f:
        print(f.read())
except FileNotFoundError:
    print("No log file found.")



