# 🎙️ Meeting Assistant - Voice to Action System

An intelligent AI-powered meeting assistant that captures your microphone audio during Google Meet (or any meeting), transcribes it using OpenAI Whisper, and automatically creates actionable items like:
- 📋 **Jira tickets** for tasks and bugs
- 📅 **Google Calendar events** for meetings and deadlines  
- 💬 **Slack messages** to share updates with your team
- 💳 **Stripe payment links** for invoices and billing

## 🌟 Features

- **Real-time Audio Capture**: Records your microphone continuously during meetings
- **AI Transcription**: Uses OpenAI Whisper for accurate speech-to-text conversion
- **Intelligent Analysis**: GPT-4 powered Master Agent extracts actionable items from transcripts
- **Multi-Platform Integration**: Creates tickets, events, and messages automatically
- **Confidence Scoring**: Only acts on items it's confident about
- **Meeting Summaries**: Generates summaries with key points and action items
- **Modular Architecture**: Easy to extend with new agents and integrations

## 🏗️ Architecture

```
┌─────────────────┐
│  Microphone     │
│  Input          │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Audio Capture  │
│  Module         │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  OpenAI Whisper │
│  Transcription  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Master Agent   │
│  (GPT-4)        │
└────────┬────────┘
         │
         ├──────────────┬──────────────┬──────────────┬──────────────┐
         ▼              ▼              ▼              ▼              ▼
    ┌─────────┐   ┌──────────┐   ┌─────────┐   ┌─────────┐   ┌─────────┐
    │  Jira   │   │ Calendar │   │  Slack  │   │ Stripe  │   │ Future  │
    │  Agent  │   │  Agent   │   │  Agent  │   │  Agent  │   │ Agents  │
    └─────────┘   └──────────┘   └─────────┘   └─────────┘   └─────────┘
```

## 📋 Prerequisites

- Python 3.9 or higher
- OpenAI API key
- (Optional) Jira account and API token
- (Optional) Google Cloud project with Calendar API enabled
- (Optional) Slack workspace and bot token
- (Optional) Stripe account and API key

## 🚀 Quick Start

### 1. Clone the Repository

```bash
cd /Users/shas232/Stripe\ hackathon/stripe-hackathon
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```bash
# OpenAI API (Required)
OPENAI_API_KEY=sk-your-openai-api-key

# Jira Configuration (Optional)
JIRA_URL=https://your-domain.atlassian.net
JIRA_EMAIL=your-email@example.com
JIRA_API_TOKEN=your_jira_api_token
JIRA_PROJECT_KEY=PROJ

# Google Calendar API (Optional)
GOOGLE_CALENDAR_CREDENTIALS_FILE=credentials.json
GOOGLE_CALENDAR_TOKEN_FILE=token.json
GOOGLE_CALENDAR_ID=primary

# Slack API (Optional)
SLACK_BOT_TOKEN=xoxb-your-slack-bot-token
SLACK_DEFAULT_CHANNEL=#general

# Stripe API (Optional)
STRIPE_API_KEY=sk_test_your_stripe_api_key
STRIPE_DEFAULT_CURRENCY=usd

# Application Settings
AUDIO_CHUNK_DURATION=30
RECORDING_SAMPLE_RATE=16000
ENABLE_JIRA=true
ENABLE_CALENDAR=true
ENABLE_SLACK=true
ENABLE_STRIPE=true
LOG_LEVEL=INFO
```

### 4. Set Up Integrations

#### OpenAI (Required)
1. Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
2. Add it to `.env` as `OPENAI_API_KEY`

#### Jira (Optional)
1. Go to [Atlassian API Tokens](https://id.atlassian.com/manage-profile/security/api-tokens)
2. Create a new API token
3. Add your Jira URL, email, and token to `.env`

#### Google Calendar (Optional)
1. Create a project in [Google Cloud Console](https://console.cloud.google.com/)
2. Enable the Google Calendar API
3. Create OAuth 2.0 credentials (Desktop app)
4. Download `credentials.json` and place it in the project root
5. On first run, you'll be prompted to authorize the app

#### Slack (Optional)
1. Create a Slack app at [api.slack.com](https://api.slack.com/apps)
2. Add the `chat:write` OAuth scope
3. Install the app to your workspace
4. Copy the Bot User OAuth Token to `.env`

#### Stripe (Optional)
1. Sign up for a Stripe account at [stripe.com](https://stripe.com)
2. Get your API key from [Dashboard → Developers → API keys](https://dashboard.stripe.com/test/apikeys)
3. Use test mode keys (starts with `sk_test_`) for testing
4. Add your Stripe API key to `.env`
5. The assistant will automatically generate payment links when invoices are mentioned in meetings

### 5. Run the Assistant

```bash
python -m src.main
```

Or make it executable:

```bash
chmod +x src/main.py
./src/main.py
```

## 💡 Usage

1. **Start the Assistant**: Run the main script
2. **Start Your Meeting**: Join your Google Meet or any video call
3. **Let it Record**: The assistant captures your microphone audio in chunks
4. **Stop Recording**: Press `Ctrl+C` when the meeting ends
5. **Review Actions**: The assistant will:
   - Display the complete transcript
   - Show AI-generated summary and action items
   - Automatically create Jira tickets, calendar events, and Slack messages

## 📁 Project Structure

```
stripe-hackathon/
├── src/
│   ├── audio/
│   │   ├── capture.py           # Microphone recording
│   │   └── processor.py         # Audio processing utilities
│   ├── transcription/
│   │   └── whisper_client.py    # OpenAI Whisper integration
│   ├── agents/
│   │   ├── base_agent.py        # Base agent class
│   │   ├── master_agent.py      # AI analysis and routing
│   │   ├── jira_agent.py        # Jira ticket creation
│   │   ├── calendar_agent.py    # Google Calendar events
│   │   ├── slack_agent.py       # Slack messaging
│   │   └── stripe_agent.py      # Stripe payment links
│   ├── models/
│   │   └── schemas.py           # Data models
│   ├── config/
│   │   └── settings.py          # Configuration management
│   └── main.py                  # Main entry point
├── logs/                        # Application logs
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables (create this)
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

## 🔧 Configuration

### Audio Settings

- `AUDIO_CHUNK_DURATION`: Duration of each audio chunk in seconds (default: 30)
- `RECORDING_SAMPLE_RATE`: Sample rate in Hz (default: 16000)

### Agent Settings

- `ENABLE_JIRA`: Enable/disable Jira agent (true/false)
- `ENABLE_CALENDAR`: Enable/disable Calendar agent (true/false)
- `ENABLE_SLACK`: Enable/disable Slack agent (true/false)
- `ENABLE_STRIPE`: Enable/disable Stripe agent (true/false)

### Logging

- `LOG_LEVEL`: Logging level (DEBUG, INFO, WARNING, ERROR)
- Logs are saved to `logs/` directory

## 🎯 How It Works

1. **Audio Capture**: Continuously records microphone input in 30-second chunks
2. **Transcription**: Each chunk is sent to OpenAI Whisper for transcription
3. **Analysis**: When recording stops, GPT-4 analyzes the full transcript
4. **Action Extraction**: The Master Agent identifies:
   - Tasks that should become Jira tickets
   - Meetings/deadlines for Google Calendar
   - Important updates to share on Slack
   - Payment requests that need Stripe invoices
5. **Execution**: Each specialized agent creates the items in their respective platforms

## 🤖 Agent Details

### Master Agent (GPT-4)
- Analyzes complete transcripts
- Extracts actionable items with context
- Assigns confidence scores
- Routes to appropriate agents

### Jira Agent
- Creates tickets with proper formatting
- Sets priority, labels, and assignees
- Links to epics if specified
- Supports custom issue types

### Calendar Agent
- Creates events with attendees
- Sets reminders and locations
- Handles recurring events
- Parses natural language dates

### Slack Agent
- Posts formatted messages
- Supports rich blocks and attachments
- Can reply to threads
- Sends to specific channels

### Stripe Agent
- Generates payment links instantly
- Creates invoices with custom amounts
- Automatically shares links via Slack
- Supports multiple currencies
- Extracts payment details from conversation

## 🛠️ Development

### Adding a New Agent

1. Create a new file in `src/agents/`
2. Extend the `BaseAgent` class
3. Implement the `execute()` method
4. Add configuration in `settings.py`
5. Register in `main.py`

Example:

```python
from .base_agent import BaseAgent

class MyNewAgent(BaseAgent):
    def __init__(self):
        super().__init__("MyNewAgent")
    
    def execute(self, data: Dict[str, Any]) -> bool:
        # Your implementation here
        return True
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src
```

## 📝 Example Output

```
==========================================================
Processing Transcript
==========================================================
Complete transcript (1847 chars):
----------------------------------------------------------
Let's create a ticket for the login bug we discussed. 
Make it high priority. Also, we need to schedule a 
follow-up meeting next Tuesday at 2pm with the team...
----------------------------------------------------------

Analyzing transcript with AI...

==========================================================
Analysis Results
==========================================================

Summary: Team discussed a critical login bug and scheduled follow-up meeting

Key Points:
  • Login authentication failing for OAuth users
  • Need to refactor authentication service
  • Follow-up meeting scheduled for Tuesday

Action Items:
  → Create high priority ticket for login bug
  → Schedule team meeting for next Tuesday
  → Share update in #engineering channel

Found 3 actionable items

==========================================================
Executing Actions
==========================================================

Action 1/3:
  Type: jira_ticket
  Confidence: 0.92
  Source: Let's create a ticket for the login bug...
  Creating Jira ticket: Fix OAuth login authentication bug
  ✓ Action completed successfully

Action 2/3:
  Type: calendar_event
  Confidence: 0.88
  Source: schedule a follow-up meeting next Tuesday at 2pm...
  Creating calendar event: Team Follow-up Meeting
  ✓ Action completed successfully

Action 3/3:
  Type: slack_message
  Confidence: 0.85
  Source: we discussed the login bug that's affecting users...
  Sending Slack message to: #engineering
  ✓ Action completed successfully

Action 4/4:
  Type: stripe_payment_link
  Confidence: 0.92
  Source: send them an invoice for $5000 for the consulting work...
  Creating Stripe payment link: $5000.00
  💳 STRIPE PAYMENT LINK GENERATED
  Amount: $5000.00 USD
  Description: Consulting services for Q4 project
  Recipient: Acme Corp
  Link: https://buy.stripe.com/test_xxxxxxxxxxxxx
  Sending payment link to Slack: #sales
  ✓ Action completed successfully
```

## 🔒 Security Notes

- Never commit your `.env` file or API credentials
- Keep your API keys secure
- Use appropriate OAuth scopes (principle of least privilege)
- Review actions before executing in production environments
- Consider implementing approval workflows for critical actions

## 🐛 Troubleshooting

### Audio Not Recording
- Check microphone permissions
- Run `python -m src.audio.capture` to list available devices
- Try adjusting sample rate in settings

### Transcription Errors
- Ensure OpenAI API key is valid
- Check internet connection
- Verify audio file format (should be WAV)

### Agent Failures
- Test connection with each agent's `test_connection()` method
- Verify API credentials are correct
- Check agent-specific logs for details

## 🚧 Future Enhancements

- [ ] Real-time transcription display
- [ ] Web UI for monitoring and control
- [ ] Support for multiple speakers
- [ ] Integration with Microsoft Teams, Zoom
- [ ] Email agent for sending summaries
- [ ] Database persistence for transcripts
- [ ] Meeting analytics and insights
- [ ] Custom action triggers and rules

## 📄 License

MIT License - Feel free to use and modify!

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 💬 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing documentation
- Review logs in `logs/` directory

---

**Built with ❤️ for the Stripe Hackathon**

