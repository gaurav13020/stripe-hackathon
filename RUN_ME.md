# 🚀 RUN THE MEETING ASSISTANT

## Quick Start

Open your **Terminal** and run:

```bash
cd "/Users/shas232/Stripe hackathon/stripe-hackathon"
source venv/bin/activate
python -m src.main
```

Or use the shortcut:
```bash
cd "/Users/shas232/Stripe hackathon/stripe-hackathon"
./start.sh
```

---

## What Happens Next

1. **System starts** and shows:
   ```
   ========================================
   Meeting Assistant Starting
   ========================================
   Recording started. Press Ctrl+C to stop.
   ```

2. **You speak** into your MacBook microphone:
   - Talk normally
   - Mention action items
   - Discuss tasks, meetings, etc.

3. **Every 30 seconds**:
   - Audio is sent to OpenAI Whisper
   - Real-time transcription happens
   - You'll see: "Processing audio chunk..."

4. **Press Ctrl+C when done**

5. **AI analyzes everything**:
   - Complete transcript shown
   - Summary generated
   - Action items extracted
   - **Jira tickets created automatically!**

---

## Example Session

```bash
$ python -m src.main

Recording started. Press Ctrl+C to stop.

Processing audio chunk...
Transcribed: Let's create a high priority ticket...

Processing audio chunk...
Transcribed: We need to fix the authentication bug...

^C  # You press Ctrl+C

Stopping recording...

====================================
Processing Transcript
====================================

Complete transcript:
"Let's create a high priority ticket for the 
authentication bug we discussed..."

Analyzing transcript with AI...

Found 2 actionable items:
  1. [jira_ticket] Fix authentication bug
  2. [calendar_event] Schedule follow-up

Creating Jira ticket: Fix authentication bug
✓ Ticket created successfully (C2-123)

Done! Check: https://sjsu-se-272.atlassian.net/
```

---

## 🎤 What to Say

Try these examples:

### Simple Ticket:
```
"Create a task to update the documentation"
```

### Bug with Priority:
```
"We found a critical bug in the payment system. 
Create a high priority ticket with labels 'payment' and 'urgent'"
```

### Multiple Actions:
```
"Create a ticket for the API refactoring. 
Also schedule a meeting next Wednesday at 3pm to review the design. 
And post in the engineering channel that the sprint is ending Friday."
```

---

## ✅ Your Setup

- **OpenAI**: Connected ✅
- **Jira**: https://sjsu-se-272.atlassian.net (Project C2) ✅
- **Microphone**: MacBook Air Microphone ✅

Tickets will automatically appear in your Jira board!

---

## 🛑 To Stop

Press `Ctrl+C` at any time

The system will:
1. Stop recording
2. Process any remaining audio
3. Analyze the complete transcript
4. Create all tickets/events
5. Show you a summary

---

## 🆘 Troubleshooting

### "Cannot access microphone"
- Check System Preferences > Security & Privacy > Microphone
- Allow Terminal to access microphone

### "Module not found"
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Check logs
```bash
tail -f logs/meeting_assistant_*.log
```

---

## 🎯 Ready?

```bash
./start.sh
```

**Then start talking!** 🎤✨

