# FlowPilot 🚀

**FlowPilot** is a Python-based automation tool that monitors your Gmail inbox, intelligently categorizes incoming emails, and pushes real-time alerts to Slack for urgent messages — with AI-powered categorization on the way.

---

## 🧠 Overview

Manually triaging email is slow and easy to mess up when something urgent slips through. FlowPilot watches your inbox, sorts messages by category/priority, and fires off a Slack alert the moment something urgent lands — so you never miss what matters.

---

## ✨ Features

- **Gmail Integration** — Secure OAuth2 connection to fetch and read emails
- **Smart Categorization** — Sorts emails into categories (e.g. urgent, informational, spam)
- **Slack Alerts** — Real-time notifications via Slack Incoming Webhooks for urgent emails
- **Secrets Management** — API keys and credentials handled safely via `.env`
- **Robust Error Handling** — Graceful failure handling across the pipeline

### 🔜 Coming Soon (Day 4+)
- Automated email replies
- AI-powered categorization using the Claude API
- SQLite-based tracking/history of processed emails
- Simple dashboard to visualize email activity

---

## 🛠️ Tech Stack

| Component        | Technology              |
|-------------------|--------------------------|
| Language          | Python                  |
| Email Access      | Gmail API (OAuth2)      |
| Notifications     | Slack Incoming Webhooks |
| Config/Secrets    | python-dotenv (`.env`)  |
| Storage (planned) | SQLite                  |
| AI (planned)      | Claude API               |

---

## 📂 Project Structure

```
FlowPilot/
├── day1_basics.py          # Python fundamentals (self-teaching)
├── main.py                 # Core pipeline entry point
├── gmail_client.py         # Gmail OAuth2 + email fetching
├── slack_notifier.py       # Slack webhook integration
├── categorizer.py          # Email categorization logic
├── .env                    # API keys & secrets (not committed)
├── .gitignore
└── README.md
```

> Note: adjust the file names/structure above to match your actual repo layout.

---

## ⚙️ Setup

1. **Clone the repo**
   ```bash
   git clone <your-repo-url>
   cd FlowPilot
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Create a `.env` file in the root directory:
   ```
   GMAIL_CLIENT_ID=your_client_id
   GMAIL_CLIENT_SECRET=your_client_secret
   SLACK_WEBHOOK_URL=your_slack_webhook_url
   ```

5. **Authenticate Gmail**
   - Follow the OAuth2 flow on first run to authorize FlowPilot to access your Gmail account.

---

## ▶️ Usage

```bash
python main.py
```

FlowPilot will fetch recent emails, categorize them, and send a Slack alert for anything flagged as urgent.

---

## Author 
VANSHIKA RAJPUT 
