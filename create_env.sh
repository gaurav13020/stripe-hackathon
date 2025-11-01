#!/bin/bash
cat > .env << 'ENVFILE'
# ============================================
# REQUIRED - The system won't work without this
# ============================================

# OpenAI API Key - Get from: https://platform.openai.com/api-keys
OPENAI_API_KEY=your_openai_api_key_here


# ============================================
# OPTIONAL - Jira Integration
# ============================================

# Your Atlassian Jira URL (e.g., https://yourcompany.atlassian.net)
JIRA_URL=https://your-domain.atlassian.net

# Your email associated with Jira account
JIRA_EMAIL=your-email@example.com

# Jira API Token - Get from: https://id.atlassian.com/manage-profile/security/api-tokens
JIRA_API_TOKEN=your_jira_api_token

# Your Jira Project Key (e.g., if tickets are PROJ-123, use PROJ)
JIRA_PROJECT_KEY=PROJ


# ============================================
# OPTIONAL - Google Calendar Integration
# ============================================

# Path to Google Calendar credentials JSON file
GOOGLE_CALENDAR_CREDENTIALS_FILE=credentials.json

# Path where token will be saved (auto-generated on first run)
GOOGLE_CALENDAR_TOKEN_FILE=token.json

# Calendar ID (use 'primary' for your main calendar)
GOOGLE_CALENDAR_ID=primary


# ============================================
# OPTIONAL - Slack Integration
# ============================================

# Slack Bot Token - Get from: https://api.slack.com/apps
SLACK_BOT_TOKEN=xoxb-your-slack-bot-token

# Default channel to post messages (e.g., #general)
SLACK_DEFAULT_CHANNEL=#general


# ============================================
# Application Settings - You can leave these as-is
# ============================================

# How long to record before transcribing (in seconds)
AUDIO_CHUNK_DURATION=30

# Audio recording quality (16000 is good for speech)
RECORDING_SAMPLE_RATE=16000

# Auto-start when Google Meet is detected (not yet implemented)
AUTO_START_ON_MEET=false

# Enable/disable each agent
ENABLE_JIRA=true
ENABLE_CALENDAR=true
ENABLE_SLACK=true

# Logging level (DEBUG, INFO, WARNING, ERROR)
LOG_LEVEL=INFO
ENVFILE

echo "✓ .env file created!"
echo ""
echo "Now edit the .env file with your API keys:"
echo "  - REQUIRED: Add your OpenAI API key"
echo "  - OPTIONAL: Add Jira/Calendar/Slack credentials"
