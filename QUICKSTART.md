# ⚡ Quick Start - 5 Minutes to Running

Get the Meeting Assistant up and running in 5 minutes!

## 1. Install Dependencies (1 min)

```bash
pip install -r requirements.txt
```

## 2. Create .env File (2 min)

Create a file named `.env` in the project root with your OpenAI API key:

```bash
OPENAI_API_KEY=sk-your-actual-key-here
ENABLE_JIRA=false
ENABLE_CALENDAR=false
ENABLE_SLACK=false
AUDIO_CHUNK_DURATION=30
RECORDING_SAMPLE_RATE=16000
LOG_LEVEL=INFO
```

**Get OpenAI API Key:** [platform.openai.com/api-keys](https://platform.openai.com/api-keys)

## 3. Test It (1 min)

```bash
python test_setup.py
```

Should see:
```
✅ Core functionality: READY
```

## 4. Run It! (30 sec)

```bash
python -m src.main
```

## 5. Try It

1. The assistant starts recording your microphone
2. Talk for 30+ seconds (say things like "Create a ticket for fixing the login bug, high priority")
3. Press `Ctrl+C` to stop
4. Watch the AI analyze and extract action items!

## Example Output

```
Recording started. Press Ctrl+C to stop.
...
Processing Transcript
...
Analysis Results

Summary: Discussion about login bug requiring immediate fix

Found 1 actionable items

Action 1/1:
  Type: jira_ticket
  Creating Jira ticket: Fix login bug
  ⚠ Jira agent not available (set ENABLE_JIRA=true and configure credentials)
```

## Enable Integrations

Want to actually create tickets/events/messages? See [SETUP_GUIDE.md](SETUP_GUIDE.md) for:
- Jira setup
- Google Calendar setup  
- Slack setup

## That's It!

You now have a working AI meeting assistant that transcribes your speech and identifies action items.

**Next:** Configure Jira/Calendar/Slack to automatically create tasks from your meetings!

