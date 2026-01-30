# SAP Documentation Monitor

An automated Python tool that monitors SAP Help Portal documentation pages and sends email notifications when changes are detected.

## What Does This Project Do?

This tool automatically:
1. **Fetches** SAP documentation from specified URLs
2. **Extracts** all meaningful text content from the page
3. **Compares** current content with previous snapshots
4. **Detects** any changes (additions, modifications, or deletions)
5. **Sends** professional email notifications to multiple recipients when changes occur
6. **Updates** the snapshot for future comparisons

## Workflow

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Fetch Page (using Selenium for JavaScript-rendered pages)│
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│ 2. Parse Content (extract all visible text)                 │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│ 3. Compare with Previous Snapshot                           │
└──────────────────────┬──────────────────────────────────────┘
                       │
              ┌────────▼────────┐
              │ Changes Found?  │
              └────┬────────┬───┘
                   │        │
              Yes  │        │ No
                   │        │
      ┌────────────▼──┐  ┌──▼──────────────┐
      │ Send Email    │  │ Display "No     │
      │ Notification  │  │ Changes"        │
      └────────────┬──┘  └─────────────────┘
                   │
      ┌────────────▼──────────────┐
      │ Update Snapshot           │
      └───────────────────────────┘
```

## Project Structure & File Descriptions

```
sap-doc-monitor/
│
├── main.py                          # MAIN EXECUTION FILE
│   └── Orchestrates the entire workflow
│   └── Formats email messages with change summaries
│   └── Handles initial snapshot creation
│
├── config/
│   ├── settings.py                  # CONFIGURATION FILE
│   │   └── URL to monitor
│   │   └── Email credentials (sender, receivers, SMTP)
│   │   └── Snapshot file path
│   │
│   └── settings.example.py          # TEMPLATE FILE
│       └── Example configuration for reference
│
├── fetcher/
│   └── fetch_page.py                # WEB SCRAPING MODULE
│       └── Uses requests library for simple pages
│       └── Uses Selenium (headless Chrome) for JavaScript-heavy SAP pages
│       └── Returns complete HTML content
│
├── parser/
│   └── parse_content.py             # CONTENT EXTRACTION MODULE
│       └── Extracts ALL visible text from HTML
│       └── Captures headings, paragraphs, lists, divs, spans
│       └── Preserves structure with markers ([H1], [H2], etc.)
│       └── Removes scripts, styles, and non-content elements
│
├── comparator/
│   └── compare_content.py           # CHANGE DETECTION MODULE
│       └── Uses difflib to compare old vs new content
│       └── Returns unified diff showing additions/removals
│       └── Line-by-line comparison
│
├── notifier/
│   └── send_email.py                # EMAIL NOTIFICATION MODULE
│       └── Sends formatted email notifications
│       └── Supports multiple recipients (comma-separated)
│       └── Uses SMTP (Gmail) for delivery
│
├── snapshots/
│   └── previous_content.txt         # STORED SNAPSHOT
│       └── Contains last fetched content
│       └── Used for comparison on next run
│       └── Auto-created on first run
│
├── test_email.py                    # EMAIL TESTING UTILITY
│   └── Tests email configuration
│   └── Sends test email to verify SMTP settings
│   └── Run: python test_email.py
│
└── test_documentation.html          # LOCAL TEST FILE
    └── Sample HTML for testing without internet
    └── Edit this file to simulate documentation changes
```

## Installation

**1. Clone the Repository:**
```bash
git clone <repository-url>
cd sap-doc-monitor
```

**2. Install Python 3.7+**

**3. Create Virtual Environment (Recommended):**
```bash
python -m venv .venv

# Activate on Windows:
.venv\Scripts\activate

# Activate on Linux/Mac:
source .venv/bin/activate
```

**4. Install Required Libraries:**
```bash
pip install -r requirements.txt
```

**5. Chrome Browser:**
- Selenium requires Chrome/Chromium
- ChromeDriver downloads automatically

## Configuration

**Create `config/settings.py` from the example:**
```bash
# Copy the example file
cp config/settings.example.py config/settings.py
```

**Edit `config/settings.py`:**

```python
# URL to Monitor
DOCUMENT_URL = "https://help.sap.com/docs/..."

# Email Settings
EMAIL_SENDER = "your-gmail@gmail.com"
EMAIL_PASSWORD = "your-app-password"  # Gmail App Password
EMAIL_RECEIVER = "recipient1@example.com, recipient2@example.com"

# SMTP Settings (Gmail)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
```

**Gmail App Password Setup:**
1. Enable 2-Factor Authentication on Google Account
2. Go to: Google Account → Security → 2-Step Verification → App passwords
3. Generate password for "Mail"
4. Use generated password in `EMAIL_PASSWORD`

## How to Use

**First Run (Create Initial Snapshot):**
```bash
python main.py
```
Output: "Initial snapshot saved."

**Subsequent Runs (Detect Changes):**
```bash
python main.py
```
- If changes detected: Email sent + snapshot updated
- If no changes: "No changes detected since last run."

**Test Email Configuration:**
```bash
python test_email.py
```

## Email Notification Format

When changes are detected, recipients receive:

```
Subject: SAP Documentation Update - Action Required

SAP Documentation Update Detected!
=====================================

URL: https://help.sap.com/docs/...
Date: 2026-01-30 13:45:20

SUMMARY:
--------
Total Meaningful Changes: 5 modifications detected
New Content Added: 3 items
Content Removed: 2 items

✅ NEW CONTENT ADDED:
============================================================
1. New feature: Real-time Alerts
2. Enhanced monitoring capabilities
3. Version updated to 2.0

❌ CONTENT REMOVED:
============================================================
1. Deprecated feature removed
2. Old configuration step

=====================================
This is an automated notification from SAP Documentation Monitor.
```

## For Other Users

**To use this project:**

1. **Clone the Repository:**
   ```bash
   git clone <repository-url>
   cd sap-doc-monitor
   ```

2. **Set Up Virtual Environment:**
   ```bash
   python -m venv .venv
   
   # Windows:
   .venv\Scripts\activate
   
   # Linux/Mac:
   source .venv/bin/activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Update Configuration:**
   ```bash
   # Create your settings file from the example
   cp config/settings.example.py config/settings.py
   ```
   - Open `config/settings.py`
   - Set your SAP documentation URL
   - Add your email credentials (Gmail App Password)
   - Add recipient email addresses

5. **Run Initial Setup:**
   ```bash
   python main.py
   ```

4. **Set Up Automated Monitoring** (Optional):
   - **Windows:** Use Task Scheduler to run daily/weekly
   - **Linux/Mac:** Use cron jobs
   - Example: Run every Monday at 10 AM

5. **Monitor Multiple URLs:**
   - Create separate folders for each URL
   - Each with its own `settings.py` and snapshot

## Troubleshooting

**"Extracted 0 characters"**
- SAP pages need Selenium (JavaScript rendering)
- Solution: Already handled automatically for help.sap.com URLs

**Email Not Received**
- Check spam/junk folder
- Verify Gmail App Password is correct
- For organizational emails: Ask IT to whitelist sender

**"No changes detected" but page changed**
- Delete `snapshots/previous_content.txt`
- Run `python main.py` again

## Requirements

- Python 3.7+
- selenium >= 4.0.0
- beautifulsoup4 >= 4.9.0
- requests >= 2.25.0
- Chrome/Chromium browser

## Notes

- **Selenium automatically downloads ChromeDriver** (no manual setup needed)
- **Supports multiple recipients** (comma-separated in EMAIL_RECEIVER)
- **Works with any public URL** (not just SAP)
- **Detects every visible text change** on the page

## License

MIT License - See [LICENSE](LICENSE) file for details
