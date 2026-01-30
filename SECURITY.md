# Security Policy

## Sensitive Information

This project requires sensitive credentials to function. Please follow these guidelines:

### Configuration Files

- **NEVER** commit `config/settings.py` to version control
- This file is already listed in `.gitignore`
- Always use `config/settings.example.py` as a template

### Email Credentials

- Use Gmail App Passwords, not your main account password
- Never share your App Password publicly
- Generate unique App Passwords for each application
- Revoke App Passwords when no longer needed

### Setting Up Email Credentials

1. Enable 2-Factor Authentication on your Google Account
2. Go to: [Google Account → Security → 2-Step Verification → App passwords](https://myaccount.google.com/apppasswords)
3. Generate a new app password for "Mail"
4. Copy the generated password to `config/settings.py`

## Reporting Security Issues

If you discover a security vulnerability, please email the maintainer directly rather than opening a public issue.

## Best Practices

1. **Environment Variables**: Consider using environment variables for sensitive data in production
2. **Separate Credentials**: Use different credentials for development and production
3. **Regular Rotation**: Periodically rotate your App Passwords
4. **Access Control**: Limit who has access to production credentials

## What's Safe to Share

✅ Safe:
- `config/settings.example.py` (template with placeholder values)
- All code files
- README and documentation
- `requirements.txt`

❌ Never Share:
- `config/settings.py` (contains real credentials)
- Email passwords or App Passwords
- API keys or tokens
- Any file containing real email addresses or URLs you want to keep private
