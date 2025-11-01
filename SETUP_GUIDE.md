# 🚀 Setup Guide - Meeting Assistant

This guide will walk you through setting up the Meeting Assistant from scratch.

## Step 1: Install Python Dependencies

```bash
cd "/Users/shas232/Stripe hackathon/stripe-hackathon"
pip install -r requirements.txt
```

## Step 2: Run Setup Script

```bash
python setup.py
```

This will:
- Check if all packages are installed
- Create necessary directories
- Generate a `.env` template file

## Step 3: Configure OpenAI API (Required)

1. Go to [OpenAI API Keys](https://platform.openai.com/api-keys)
2. Create a new API key
3. Open `.env` file and replace `your_openai_api_key_here` with your actual key:

```bash
OPENAI_API_KEY=sk-proj-abc123...
```

## Step 4: Configure Optional Integrations

### Jira Setup (Optional)

1. **Get API Token:**
   - Go to [Atlassian API Tokens](https://id.atlassian.com/manage-profile/security/api-tokens)
   - Click "Create API token"
   - Give it a name like "Meeting Assistant"
   - Copy the token

2. **Update .env:**
   ```bash
   JIRA_URL=https://your-company.atlassian.net
   JIRA_EMAIL=your-email@company.com
   JIRA_API_TOKEN=ATATT3xFf...your-token
   JIRA_PROJECT_KEY=PROJ  # Your project key
   ```

3. **Find Your Project Key:**
   - Go to your Jira board
   - Look at the ticket numbers (e.g., PROJ-123)
   - The project key is the part before the dash (PROJ)

### Google Calendar Setup (Optional)

1. **Create Google Cloud Project:**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select existing one
   - Enable the Google Calendar API

2. **Create OAuth Credentials:**
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth client ID"
   - Choose "Desktop app"
   - Download the JSON file
   - Rename it to `credentials.json`
   - Place it in the project root directory

3. **First Run:**
   - The first time you run the app, a browser will open
   - Sign in with your Google account
   - Grant calendar permissions
   - The app will save a `token.json` file for future use

4. **Update .env:**
   ```bash
   GOOGLE_CALENDAR_CREDENTIALS_FILE=credentials.json
   GOOGLE_CALENDAR_TOKEN_FILE=token.json
   GOOGLE_CALENDAR_ID=primary  # or specific calendar ID
   ```

### Slack Setup (Optional)

1. **Create Slack App:**
   - Go to [Slack API Apps](https://api.slack.com/apps)
   - Click "Create New App" > "From scratch"
   - Name it "Meeting Assistant"
   - Choose your workspace

2. **Add OAuth Scopes:**
   - Go to "OAuth & Permissions"
   - Under "Bot Token Scopes", add:
     - `chat:write` - To post messages
     - `chat:write.public` - To post in public channels
     - `channels:read` - To list channels

3. **Install to Workspace:**
   - Click "Install to Workspace"
   - Authorize the app
   - Copy the "Bot User OAuth Token" (starts with `xoxb-`)

4. **Update .env:**
   ```bash
   SLACK_BOT_TOKEN=xoxb-your-token-here
   SLACK_DEFAULT_CHANNEL=#general
   ```

5. **Invite Bot to Channels:**
   - In Slack, go to the channel you want to post to
   - Type `/invite @Meeting Assistant`
   - Or mention `@Meeting Assistant` in the channel

## Step 5: Test Your Setup

Run the test script to verify everything is configured correctly:

```bash
python test_setup.py
```

This will check:
- ✓ .env file exists
- ✓ All packages installed
- ✓ Audio devices available
- ✓ OpenAI connection
- ✓ Jira connection (if configured)
- ✓ Google Calendar connection (if configured)
- ✓ Slack connection (if configured)

## Step 6: Run the Assistant

Once tests pass, start the assistant:

```bash
python -m src.main
```

Or:

```bash
./src/main.py
```

## Using the Assistant

1. **Start Recording:**
   - Run the command above
   - The assistant will start capturing your microphone

2. **During Meeting:**
   - Join your Google Meet or any video call
   - Speak normally - the assistant records in the background
   - Audio is transcribed in 30-second chunks

3. **Stop Recording:**
   - Press `Ctrl+C` when the meeting ends
   - The assistant will process the transcript
   - Actions will be created automatically

4. **Review Results:**
   - Check console output for:
     - Complete transcript
     - Meeting summary
     - Extracted action items
     - Created tickets/events/messages

## Troubleshooting

### "No audio devices found"
- Check system microphone permissions
- Make sure your microphone is connected
- Try: `python -c "import sounddevice; print(sounddevice.query_devices())"`

### "OpenAI API error"
- Verify your API key is correct
- Check you have credits in your OpenAI account
- Ensure no extra spaces in the .env file

### "Jira connection failed"
- Double-check your Jira URL (must include https://)
- Verify API token is valid
- Ensure your email matches the Atlassian account

### "Google Calendar authorization failed"
- Delete `token.json` and try again
- Verify `credentials.json` is in the project root
- Check the Calendar API is enabled in Google Cloud

### "Slack API error"
- Verify bot token starts with `xoxb-`
- Check the bot has required permissions
- Ensure bot is invited to the channel

## Configuration Tips

### Adjust Recording Quality
```bash
# .env
AUDIO_CHUNK_DURATION=60  # Longer chunks = less frequent transcription
RECORDING_SAMPLE_RATE=44100  # Higher quality audio
```

### Disable Agents
```bash
# .env
ENABLE_JIRA=false  # Don't create Jira tickets
ENABLE_CALENDAR=true
ENABLE_SLACK=true
```

### Change Log Level
```bash
# .env
LOG_LEVEL=DEBUG  # More verbose logging
```

## Advanced Usage

### Custom Jira Issue Types
The system supports:
- Task (default)
- Bug
- Story
- Epic

Edit `src/agents/jira_agent.py` to customize.

### Multiple Slack Channels
Specify channels in `.env` or let the AI choose based on content.

### Calendar Timezone
Currently uses UTC. To customize, edit `src/agents/calendar_agent.py`.

## Security Best Practices

1. **Never commit .env file**
   - Already in `.gitignore`
   - Keep API keys secure

2. **Use read-only tokens when possible**
   - Give minimum required permissions

3. **Rotate API keys regularly**
   - Update .env when rotating keys

4. **Review actions before executing**
   - Consider adding approval workflows for production

## Getting Help

- Check `logs/` directory for detailed logs
- Run `python test_setup.py` to diagnose issues
- Review error messages in console output
- Ensure all dependencies are installed: `pip install -r requirements.txt`

## Next Steps

Once everything works:
1. Join a test meeting and try it out
2. Review the actions created
3. Adjust settings as needed
4. Consider building custom agents for your workflow

Happy meeting! 🎉

