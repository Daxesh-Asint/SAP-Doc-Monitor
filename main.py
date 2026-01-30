from config import settings
from fetcher.fetch_page import fetch_page
from parser.parse_content import extract_text
from comparator.compare_content import compare
from notifier.send_email import send_email
import os
import traceback

def main():
    try:
        print("Fetching SAP documentation...")
        html = fetch_page(settings.DOCUMENT_URL)
        print(f"Fetched {len(html)} characters")
        
        print("Extracting text content...")
        current_text = extract_text(html)
        print(f"Extracted {len(current_text)} characters")

        if not os.path.exists(settings.SNAPSHOT_FILE):
            with open(settings.SNAPSHOT_FILE, "w", encoding="utf-8") as f:
                f.write(current_text)
            print("Initial snapshot saved.")
            return

        with open(settings.SNAPSHOT_FILE, "r", encoding="utf-8") as f:
            old_text = f.read()

        changes = compare(old_text, current_text)

        if changes:
            # Analyze and categorize changes
            added_content = []
            removed_content = []
            
            for change in changes:
                if change.startswith('+') and not change.startswith('+++'):
                    content = change[1:].strip()
                    if len(content) > 5:  # Skip very short changes
                        # Try to parse JSON for better readability
                        try:
                            import json
                            if content.startswith('{') or content.startswith('['):
                                parsed = json.loads(content)
                                content = json.dumps(parsed, indent=2)
                        except:
                            pass
                        added_content.append(content)
                elif change.startswith('-') and not change.startswith('---'):
                    content = change[1:].strip()
                    if len(content) > 5:
                        # Try to parse JSON for better readability
                        try:
                            import json
                            if content.startswith('{') or content.startswith('['):
                                parsed = json.loads(content)
                                content = json.dumps(parsed, indent=2)
                        except:
                            pass
                        removed_content.append(content)
            
            # Create a business-friendly email message
            total_meaningful_changes = len(added_content) + len(removed_content)
            readable_message = f"""
SAP Documentation Update Detected!
=====================================

URL: {settings.DOCUMENT_URL}
Date: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

SUMMARY:
--------
Total Meaningful Changes: {total_meaningful_changes} modifications detected
New Content Added: {len(added_content)} items
Content Removed: {len(removed_content)} items

"""
            
            # Show new content added
            if added_content:
                readable_message += "\n✅ NEW CONTENT ADDED:\n" + "="*60 + "\n"
                for i, content in enumerate(added_content[:10], 1):
                    # Format each item nicely with word wrapping
                    lines = [content[j:j+70] for j in range(0, len(content), 70)]
                    readable_message += f"\n{i}. "
                    readable_message += "\n   ".join(lines)
                    readable_message += "\n"
                if len(added_content) > 10:
                    readable_message += f"\n... and {len(added_content) - 10} more additions\n"
            
            # Show removed content
            if removed_content:
                readable_message += "\n\n❌ CONTENT REMOVED:\n" + "="*60 + "\n"
                for i, content in enumerate(removed_content[:10], 1):
                    # Format each item nicely with word wrapping
                    lines = [content[j:j+70] for j in range(0, len(content), 70)]
                    readable_message += f"\n{i}. "
                    readable_message += "\n   ".join(lines)
                    readable_message += "\n"
                if len(removed_content) > 10:
                    readable_message += f"\n... and {len(removed_content) - 10} more removals\n"
            
            readable_message += f"""

=====================================
💡 WHAT THIS MEANS:
This notification indicates that the SAP documentation has been updated.
Please review the changes above to identify:
  • New features or functionality
  • Updated configuration steps
  • New product capabilities
  • Modified procedures or guidelines

To view the complete updated documentation, visit:
{settings.DOCUMENT_URL}

=====================================
This is an automated notification from SAP Documentation Monitor.
"""
            
            # Only send email if credentials are configured
            if settings.EMAIL_SENDER != "yourgmail@gmail.com":
                try:
                    send_email(
                        "SAP Documentation Update - Action Required",
                        readable_message,
                        settings
                    )
                    print("Email sent successfully.")
                except Exception as e:
                    print(f"Email failed: {e}")
                    print("Tip: Check if organizational email is blocking Gmail SMTP or check spam folder")
            else:
                print("Email not configured. Changes detected:")
                print("=" * 60)
                print(readable_message)
                print("=" * 60)

            with open(settings.SNAPSHOT_FILE, "w", encoding="utf-8") as f:
                f.write(current_text)

            print("Snapshot updated. Changes detected and processed!")
        else:
            print("No changes detected since last run.")
    
    except Exception as e:
        print(f"ERROR: {type(e).__name__}: {e}")
        traceback.print_exc()
        raise

if __name__ == "__main__":
    main()
