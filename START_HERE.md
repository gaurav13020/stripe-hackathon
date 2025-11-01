# 🚀 START HERE - Quick Reference

## Run the Assistant (3 Ways)

### Option 1: Use the Startup Script (Easiest)
```bash
./start.sh
```

### Option 2: Manual Start
```bash
cd "/Users/shas232/Stripe hackathon/stripe-hackathon"
source venv/bin/activate
python -m src.main
```

### Option 3: One-liner
```bash
cd "/Users/shas232/Stripe hackathon/stripe-hackathon" && source venv/bin/activate && python -m src.main
```

---

## 📝 How It Works

1. **Start**: Run one of the commands above
2. **Speak**: Talk into your MacBook microphone
3. **Wait**: It transcribes every 30 seconds
4. **Stop**: Press `Ctrl+C` when done
5. **Watch**: It analyzes and creates Jira tickets automatically!

---

## 🎤 Example Things to Say

### Create Tickets:
```
"Create a high priority bug ticket for the login authentication issue. 
Add labels frontend and urgent."
```

```
"We need a task ticket to update the API documentation. 
Assign it to the backend team."
```

### Multiple Actions:
```
"Create a ticket for database optimization. 
Also, we need to schedule a code review meeting next week."
```

---

## ✅ Your Current Setup

- **OpenAI**: ✅ Connected (for transcription & AI)
- **Jira**: ✅ Connected
  - URL: https://sjsu-se-272.atlassian.net
  - Project: C2 (CMPE - 202)
  - Your tickets will appear here!
- **Microphone**: ✅ MacBook Air Microphone

---

## 🛠️ Useful Commands

### Check if everything is working:
```bash
source venv/bin/activate
python test_setup.py
```

### Check your Jira projects:
```bash
source venv/bin/activate
python check_jira.py
```

### View logs:
```bash
ls logs/
tail -f logs/meeting_assistant_*.log
```

---

## 💡 Tips

1. **Speak clearly** - Better audio = better transcription
2. **Be specific** - "High priority bug for login" is better than "fix the thing"
3. **Wait 30 seconds** - Let it transcribe before pressing Ctrl+C
4. **Check Jira** - Your tickets appear at https://sjsu-se-272.atlassian.net/

---

## 🆘 Troubleshooting

### "No module found" error
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### "Permission denied" on start.sh
```bash
chmod +x start.sh
```

### Jira tickets not appearing
- Check project key in `.env` (should be `C2`)
- Verify you have permission to create tickets
- Check logs in `logs/` folder

---

## 📚 Documentation

- **Full README**: `README.md`
- **Setup Guide**: `SETUP_GUIDE.md`
- **Quick Start**: `QUICKSTART.md`
- **Examples**: `example_usage.py`

---

## 🎯 Ready to Go!

Just run:
```bash
./start.sh
```

And start talking! 🎤✨

Your Jira board: https://sjsu-se-272.atlassian.net/

