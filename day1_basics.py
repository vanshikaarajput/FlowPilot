# ============================================================
#  BUSINESS COMMUNICATIONS AUTOMATION — DAY 1
#  Topic: Python Basics
#  How to run: open terminal → type → python day1_basics.py
# ============================================================
# 
#  HOW TO USE THIS FILE:
#  → Read each section slowly
#  → Run the file and see what prints
#  → Change values and run again
#  → The PROJECT NOTE on each section tells you
#    WHY this matters for your automation project
# ============================================================



# ────────────────────────────────────────────────────────────
# SECTION 1: VARIABLES
# A variable is just a box that stores information
# ────────────────────────────────────────────────────────────

business_name = "TechCorp"        # stores text  (called a STRING)
email_count   = 42                # stores a number (called an INTEGER)
is_automated  = True              # stores yes/no (called a BOOLEAN)
response_time = 1.5               # stores a decimal (called a FLOAT)

print("=== SECTION 1: VARIABLES ===")
print(business_name)
print(email_count)
print(is_automated)
print(response_time)

# PROJECT NOTE:
# In your automation project, variables will hold things like:
# → sender_email = "client@gmail.com"
# → message_body = "Your order is confirmed"
# → is_urgent    = True
# These get passed around your system when automating messages



# ────────────────────────────────────────────────────────────
# SECTION 2: STRINGS (text) — used EVERYWHERE in communications
# ────────────────────────────────────────────────────────────

first_name   = "Aryan"
company      = "StartupX"
deal_status  = "closed"

# f-strings let you plug variables INTO text (super useful)
message = f"Hi {first_name}, your deal with {company} has been {deal_status}."

print("\n=== SECTION 2: STRINGS ===")
print(message)

# You can also do operations on strings
subject = "  Meeting Reminder  "
print(subject.strip())       # removes extra spaces → "Meeting Reminder"
print(subject.upper())       # → "  MEETING REMINDER  "
print(subject.lower())       # → "  meeting reminder  "
print(len(subject))          # counts characters → 20

# PROJECT NOTE:
# Every automated email/message your system sends will use f-strings
# Example: f"Dear {client_name}, your invoice of ${amount} is due on {date}"



# ────────────────────────────────────────────────────────────
# SECTION 3: IF / ELSE — making decisions automatically
# ────────────────────────────────────────────────────────────

print("\n=== SECTION 3: IF / ELSE ===")

email_priority = "high"   # try changing this to "low" or "medium" and rerun

if email_priority == "high":
    print("🚨 URGENT: Notify manager on Slack immediately")
elif email_priority == "medium":
    print("📧 Send a follow-up email within 2 hours")
else:
    print("📋 Log it and respond by end of day")

# PROJECT NOTE:
# This is literally how your automation will decide what to do:
# "IF this email is marked urgent → THEN send Slack alert"
# "IF deal is closed → THEN send congratulations email"
# That logic = the core of your whole project



# ────────────────────────────────────────────────────────────
# SECTION 4: LISTS — storing multiple items
# ────────────────────────────────────────────────────────────

print("\n=== SECTION 4: LISTS ===")

# A list holds multiple values in one variable
team_members   = ["Alice", "Bob", "Charlie", "Diana"]
pending_emails = ["client1@gmail.com", "client2@gmail.com", "client3@gmail.com"]

print(team_members)
print(pending_emails[0])    # get first item  → "client1@gmail.com"
print(pending_emails[-1])   # get last item   → "client3@gmail.com"
print(len(pending_emails))  # count items     → 3

# Loop through a list (do something for each item)
print("\nSending emails to all pending clients:")
for email in pending_emails:
    print(f"  → Sending automated follow-up to: {email}")

# PROJECT NOTE:
# When your system fetches all unread emails, they come as a LIST
# Your code will loop through the list and process each email one by one
# pending_emails = fetch_emails()
# for email in pending_emails:
#     send_reply(email)



# ────────────────────────────────────────────────────────────
# SECTION 5: DICTIONARIES — the most important data structure
# ────────────────────────────────────────────────────────────

print("\n=== SECTION 5: DICTIONARIES ===")

# A dictionary stores KEY → VALUE pairs (like a real dictionary: word → meaning)
# This is EXACTLY how APIs send data to your app (called JSON)

email = {
    "from"    : "client@startup.com",
    "to"      : "you@yourcompany.com",
    "subject" : "Project Update",
    "body"    : "Hi, just wanted to check on the project status.",
    "priority": "high",
    "is_read" : False
}

# Access values using the key
print(email["from"])
print(email["subject"])
print(email["priority"])

# Check a value and act on it
if email["is_read"] == False:
    print(f"\n📬 New unread email from {email['from']}")
    print(f"   Subject: {email['subject']}")
    print(f"   Priority: {email['priority'].upper()}")

# PROJECT NOTE:
# This 'email' dictionary is almost EXACTLY what Gmail API sends your app
# When your automation receives an email, it will look just like this dict
# You'll read email["from"], email["subject"] and decide what to do with it



# ────────────────────────────────────────────────────────────
# SECTION 6: FUNCTIONS — reusable blocks of logic
# ────────────────────────────────────────────────────────────

print("\n=== SECTION 6: FUNCTIONS ===")

# A function is a block of code you can call over and over
# You define it once, use it anywhere

def send_notification(recipient, message, channel):
    """
    This function simulates sending a notification.
    In your real project, this will actually call Slack/Email APIs.
    """
    print(f"[{channel.upper()}] Sending to {recipient}: '{message}'")

def check_priority(email_subject):
    """
    Checks if an email is urgent based on keywords in the subject.
    Returns True if urgent, False if not.
    """
    urgent_keywords = ["urgent", "asap", "critical", "emergency"]
    subject_lower   = email_subject.lower()

    for keyword in urgent_keywords:
        if keyword in subject_lower:
            return True   # found an urgent keyword

    return False          # no urgent keywords found


# --- Now USE the functions ---

send_notification("Alice",   "New client just signed up!", "slack")
send_notification("Bob",     "Your invoice is overdue",    "email")
send_notification("Manager", "Server is down!",            "sms")

print()
test_subjects = [
    "Quick question about pricing",
    "URGENT: Server is down!",
    "Weekly report attached",
    "ASAP — Client needs callback"
]

for subject in test_subjects:
    if check_priority(subject):
        print(f"🚨 HIGH PRIORITY → '{subject}'")
    else:
        print(f"✅ Normal         → '{subject}'")

# PROJECT NOTE:
# Your entire project is basically a collection of functions like these:
# → fetch_emails()          reads emails from Gmail
# → send_slack_message()    posts to a Slack channel
# → check_priority()        decides urgency (you just built this!)
# → log_activity()          saves what happened to your database
# Functions make your code clean, reusable, and professional



# ────────────────────────────────────────────────────────────
# SECTION 7: PUTTING IT ALL TOGETHER — mini automation simulation
# ────────────────────────────────────────────────────────────

print("\n=== SECTION 7: MINI AUTOMATION (putting it all together) ===")
print("Simulating your future automation system...\n")

# Pretend these came from Gmail API
incoming_emails = [
    {"from": "ceo@client.com",    "subject": "URGENT: Contract review needed", "body": "Please review ASAP"},
    {"from": "hr@company.com",    "subject": "Monthly newsletter",              "body": "Here is the newsletter"},
    {"from": "sales@lead.com",    "subject": "Interested in your product",      "body": "Can we schedule a call?"},
    {"from": "it@internal.com",   "subject": "CRITICAL: Database backup failed","body": "Immediate action needed"},
]

def process_email(email):
    """Decides what to do with each incoming email automatically"""

    is_urgent = check_priority(email["subject"])

    if is_urgent:
        # Urgent → notify manager on Slack
        send_notification("manager@company.com", f"URGENT email from {email['from']}: {email['subject']}", "slack")
    else:
        # Not urgent → log it for later
        print(f"[LOG] Queued for review: '{email['subject']}' from {email['from']}")


# Process all incoming emails automatically
for email in incoming_emails:
    process_email(email)

# PROJECT NOTE:
# THIS is your automation engine in its simplest form.
# In the real project, incoming_emails won't be a fake list —
# it will be fetched LIVE from Gmail API.
# And send_notification won't just print —
# it will actually send a Slack message or email.
# But the LOGIC you see here? That stays exactly the same.



# ============================================================
#  ✅ DAY 1 COMPLETE — What you learned:
#
#  1. Variables     → store data (emails, names, statuses)
#  2. Strings       → build messages using f-strings
#  3. If/Else       → make decisions automatically
#  4. Lists         → handle multiple emails at once
#  5. Dictionaries  → understand how API data looks (JSON)
#  6. Functions     → build reusable automation blocks
#  7. Mini project  → simulated a real email automation flow
#
#  🎯 YOUR TASK BEFORE DAY 2:
#  → Add a new email to "incoming_emails" in Section 7
#  → Add a new urgent keyword in the check_priority() function
#  → Change the notification channels and rerun
#  → Try breaking things. Fix them. That's real learning.
#
#  NEXT UP — DAY 2:
#  → Working with files (read/write logs)
#  → Error handling (what if the API fails?)
#  → Importing libraries (using other people's code)
# ============================================================
