# 🤖 How the AI Decides What to Create

The AI automatically analyzes your transcript and **intelligently decides** what action to take for each item mentioned.

## 🎯 From ONE Transcript → Multiple Action Types

You can mention bugs, meetings, and messages all in the same conversation, and the AI will:
- ✅ Create **separate Jira tickets** for each bug
- ✅ Schedule **calendar events** for meetings
- ✅ Send **Slack messages** to channels
- ✅ All with proper details, assignees, and context

---

## 📋 Jira Ticket Triggers

The AI creates Jira tickets when it detects:

### Keywords:
- "bug", "issue", "problem", "error", "broken", "failing"
- "create a ticket", "add a task", "file a bug"
- "fix", "investigate", "resolve", "implement"

### Examples:
```
✅ "Bug: Login is broken" → Jira Ticket
✅ "Create a task to update docs" → Jira Ticket  
✅ "We need to fix the payment issue" → Jira Ticket
✅ "John should investigate the database problem" → Jira Ticket (assigned to John)
```

### What Gets Extracted:
- **Summary**: From your description
- **Description**: Full context from transcript
- **Priority**: Critical/High/Medium/Low
- **Assignee**: Name mentioned
- **Type**: Bug/Task/Story
- **Labels**: Tags you mention

---

## 📅 Calendar Event Triggers

The AI creates calendar events when it detects:

### Keywords:
- "schedule", "meeting", "let's meet", "set up a meeting"
- Dates: "tomorrow", "next Tuesday", "Friday"
- Times: "at 10 AM", "2 PM", "3:30"

### Examples:
```
✅ "Schedule bug triage tomorrow at 10 AM" → Calendar Event
✅ "Let's meet Friday at 2 PM" → Calendar Event
✅ "Set up sprint planning next Tuesday" → Calendar Event
✅ "Invite John, Sarah, and Mike to the meeting" → Adds attendees
```

### What Gets Extracted:
- **Title**: Meeting name
- **Date/Time**: When it should happen
- **Duration**: How long (1 hour default)
- **Attendees**: Names mentioned
- **Description**: Meeting purpose

---

## 💬 Slack Message Triggers

The AI sends Slack messages when it detects:

### Keywords:
- "post in #channel", "send to #channel"
- "let them know", "notify the team"
- "update #engineering", "tell #product"

### Examples:
```
✅ "Post in #engineering about the deployment" → Slack Message
✅ "Let #product know about the bug" → Slack Message
✅ "Send update to #general" → Slack Message
```

### What Gets Extracted:
- **Channel**: Which Slack channel (#engineering, #product, etc.)
- **Message**: What to say
- **Context**: Relevant details from transcript

---

## 🎯 Complete Example

### What You Say:
```
"Team meeting notes:

Bug 1: Authentication failing on Safari. Affecting 200 users. 
John fix this, critical priority, add labels security and urgent.

Bug 2: Payment gateway timeout. 30% failure rate. Sarah investigate, 
high priority, label it with payment.

Bug 3: Database slow, dashboard takes 25 seconds. Mike optimize queries, 
medium priority, tag with performance.

Schedule bug triage tomorrow Wednesday at 10 AM. Invite John, Sarah, Mike.
Also schedule sprint retro Friday at 2 PM with the whole engineering team.

Post in #engineering that we're deploying tonight at 8 PM.
Tell #product about the Safari authentication bug."
```

### What AI Creates:

#### 📋 Jira Tickets (3):
1. **Authentication failure** → John, Critical, labels: security, urgent
   - Full description with "200 users affected", "Safari", etc.
2. **Payment gateway timeout** → Sarah, High, labels: payment
   - Full description with "30% failure rate", etc.
3. **Database performance** → Mike, Medium, labels: performance
   - Full description with "25 seconds", "dashboard", etc.

#### 📅 Calendar Events (2):
1. **Bug Triage** → Tomorrow (Wednesday) 10 AM, 1 hour
   - Attendees: John, Sarah, Mike
2. **Sprint Retro** → Friday 2 PM, time TBD
   - Attendees: Engineering Team

#### 💬 Slack Messages (2):
1. **#engineering**: "Deploying tonight at 8 PM..."
2. **#product**: "Safari authentication bug being addressed..."

---

## 🎨 Advanced Patterns

### Multiple Bugs → Multiple Tickets
```
"Found 3 bugs: login broken, payment failing, database slow"
```
→ Creates 3 SEPARATE tickets (not 1 combined)

### Assignee Detection
```
"John should fix this"
"Assign to Sarah"
"Mike, can you handle the database?"
```
→ Automatically assigns to that person

### Priority Detection
```
"Critical bug" → Highest priority
"High priority issue" → High
"Medium priority task" → Medium
```

### Label/Tag Extraction
```
"Add labels security and urgent"
"Tag with performance"
```
→ Applies those labels to the ticket

### Meeting Attendees
```
"Invite John, Sarah, and Mike"
"With the engineering team"
```
→ Adds them as attendees

---

## ✅ Decision Matrix

| What You Say | AI Creates |
|--------------|------------|
| "Bug in login" | 📋 Jira Ticket |
| "Schedule meeting tomorrow" | 📅 Calendar Event |
| "Post in #channel" | 💬 Slack Message |
| "Bug 1... Bug 2... Bug 3..." | 📋 3 Jira Tickets |
| "Meeting Monday, another Tuesday" | 📅 2 Calendar Events |
| "Tell #eng and #product" | 💬 2 Slack Messages |
| ALL in same transcript | ✅ All action types! |

---

## 💡 Tips for Best Results

### ✅ DO:
- Mention multiple bugs separately ("Bug 1:...", "Bug 2:...")
- State dates/times clearly ("tomorrow at 10 AM")
- Name channels explicitly ("#engineering", "#product")
- Mention assignees by name ("John fix this")
- Describe issues in detail

### ❌ DON'T:
- Combine bugs into one description
- Be vague about times ("sometime next week")
- Skip channel names ("post on Slack")
- Rush through details

---

## 🎯 Ready to Use!

Just run:
```bash
./start.sh
```

Then speak naturally about:
- 🐛 Bugs you found (separate Jira tickets)
- 📅 Meetings to schedule (calendar events)
- 💬 Updates to share (Slack messages)

**The AI decides everything automatically!** 🚀

---

## 📊 Example Output

After running, you'll see:
```
Found 7 actionable items:
  📋 3 Jira Tickets
  📅 2 Calendar Events
  💬 2 Slack Messages

Creating Jira ticket: Fix authentication bug
✅ Created C2-40

Creating Jira ticket: Investigate payment failures
✅ Created C2-41

Creating Jira ticket: Optimize database queries
✅ Created C2-42

Creating calendar event: Bug Triage Session
✅ Scheduled for tomorrow 10 AM

Creating calendar event: Sprint Retrospective
✅ Scheduled for Friday 2 PM

Sending Slack message to #engineering
✅ Posted deployment notice

Sending Slack message to #product
✅ Posted bug update
```

**All from ONE transcript!** 🎉

