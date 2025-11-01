# 🤖 Slack Bot Token Setup

## What You Need

You need the **Bot User OAuth Token** that starts with `xoxb-`

## Quick Steps

1. **Go to**: https://api.slack.com/apps
2. **Click** your app
3. **Go to**: OAuth & Permissions (left sidebar)
4. **Add these scopes**:
   - `chat:write`
   - `chat:write.public`
   - `channels:read`
5. **Click**: "Install to Workspace" (at top)
6. **Copy**: The Bot User OAuth Token (starts with `xoxb-`)

## Example Token Format

```
xoxb-XXXXXXXXXXXX-XXXXXXXXXXXXX-XXXXXXXXXXXXXXXXXXXXXXXX
```

## Add to .env File

Edit your `.env` file:
```bash
SLACK_BOT_TOKEN=xoxb-your-actual-token-here
```

Or run this command and paste your token when prompted:
```bash
./add_slack_token.sh
```

## Test It

```bash
source venv/bin/activate
python test_setup.py
```

You should see:
```
✓ Slack connection successful
```

## Screenshots Reference

### 1. OAuth & Permissions Page
- Left sidebar → OAuth & Permissions
- Scroll down to "Scopes"
- Add bot scopes

### 2. Install Button
- Scroll to top
- Green button: "Install to Workspace"
- Click "Allow"

### 3. Bot Token
- After installation
- You'll see: "Bot User OAuth Token"
- Starts with `xoxb-`
- Click Copy button

## What Token Looks Like

❌ **Wrong** (these are NOT the bot token):
- App ID: `A090Z24QPQF`
- Client ID: `9048995408900.9033072839831`
- Client Secret: `ab8f5c0dc1e6aba92b523928f9dbbc25`
- Signing Secret: `4579f0a5d2e53a919c6cc8d16e9afc9c`

✅ **Correct** (this is the bot token):
- Bot User OAuth Token: `xoxb-1234567890-1234567890123-abc...`

## Need Help?

Run the test to see current status:
```bash
python test_setup.py
```

