# 🎤 Usage Examples - How to Talk to the Assistant

## Multiple Bugs Example

### What You Say:
```
"We found three bugs during testing today.

First bug: The login page is broken on Safari. Users get an 'invalid token' 
error. This is critical priority. John, can you fix this? Add labels 
'security' and 'urgent'.

Second bug: The payment gateway times out on large transactions. About 30% 
of checkouts are failing. This is high priority. Assign it to Sarah.
Add label 'payment'.

Third bug: The dashboard loads slowly - takes 25 seconds. Medium priority.
Mike should optimize the database queries. Tag it with 'performance'."
```

### What Gets Created:
- ✅ **3 separate Jira tickets** (not 1 combined)
- ✅ Ticket 1: Assigned to **John**, Critical, labels: security, urgent
- ✅ Ticket 2: Assigned to **Sarah**, High, label: payment  
- ✅ Ticket 3: Assigned to **Mike**, Medium, label: performance
- ✅ Each with **detailed description** from your words

---

## Assignee Patterns

The AI recognizes these patterns:

### Direct Assignment:
```
"Assign this to John"
"John should handle this"
"John, can you take this?"
"Give this to Sarah"
```

### Ownership Language:
```
"Mike will work on the database issue"
"Sarah is responsible for payment bugs"
"Let John fix the authentication"
```

### Question Form:
```
"Can John look into this?"
"Should Mike optimize the queries?"
```

---

## Priority Examples

### Critical/Highest:
```
"This is critical priority"
"Urgent bug - customers are blocked"
"Critical issue affecting production"
```

### High:
```
"High priority bug"
"This needs immediate attention"
"Mark this as high priority"
```

### Medium:
```
"Medium priority task"
"This can wait till next sprint"
```

### Low:
```
"Low priority"
"Nice to have feature"
```

---

## Label/Tag Examples

```
"Add labels 'frontend' and 'urgent'"
"Tag it with 'security'"
"Label this as 'performance' and 'database'"
```

---

## Complete Example Session

### Start Recording:
```bash
./start.sh
```

### Say This:
```
"Team standup notes from today:

Bug 1: OAuth login failing on Safari browser. Users seeing 'invalid credential' 
error. Affects 200+ customers. Critical priority. John, you worked on auth module, 
can you fix this? Add labels security, urgent, and safari.

Bug 2: Payment processing gateway timeout. 30% of transactions failing since 
yesterday's deploy. High priority - revenue impact. Sarah deployed the payment 
changes, please investigate. Tag with payment and production-issue.

Bug 3: Database performance degraded. User dashboard takes 25 seconds to load, 
reports timing out. Connection pool exhaustion in logs. Medium priority but 
needs fixing this sprint. Mike, optimize the queries. Add labels database 
and performance.

Also schedule a bug triage meeting tomorrow at 10 AM with the whole team."
```

### Press Ctrl+C

### Result:
```
✅ Created C2-40: OAuth login bug (John, Critical, 3 labels)
✅ Created C2-41: Payment timeout (Sarah, High, 2 labels)
✅ Created C2-42: Database performance (Mike, Medium, 2 labels)
✅ Created calendar event: Bug triage meeting
```

---

## Tips for Best Results

### ✅ **DO:**
- Speak clearly and naturally
- Mention assignee names when known
- State priority level explicitly
- Describe the problem in detail
- Mention labels/tags you want
- Wait 30+ seconds before pressing Ctrl+C

### ❌ **DON'T:**
- Rush through descriptions
- Combine multiple bugs into one sentence
- Forget to mention who should work on it
- Skip context/details

---

## Issue Types

The AI automatically detects:

- **Bug**: "bug", "error", "broken", "failing"
- **Task**: "task", "update", "change", "implement"
- **Story**: "story", "feature", "add functionality"

Example:
```
"Create a bug ticket for the login issue"  → Bug
"Add a task to update documentation"       → Task  
"Story for new dashboard feature"          → Story
```

---

## Advanced Examples

### With Epic:
```
"Create a bug for API timeout. Link it to epic CMPE-100."
```

### With Time Estimate:
```
"High priority bug - login broken. This will take about 8 hours to fix.
John should work on it."
```

### With Multiple Assignees (creates separate tickets):
```
"We need tickets for API refactoring. John will handle the backend part,
and Sarah will do the frontend integration."
```
→ Creates 2 tickets, one for John, one for Sarah

---

## Check Your Results

After each session, check your Jira board:
**https://sjsu-se-272.atlassian.net/**

You'll see all tickets with:
- ✅ Detailed descriptions
- ✅ Correct priorities
- ✅ Assigned to right people
- ✅ All labels applied

---

## Common Patterns

### Daily Standup:
```
"Standup notes: Found three bugs yesterday.
Bug 1: ... [describe, assign, prioritize]
Bug 2: ... [describe, assign, prioritize]
Bug 3: ... [describe, assign, prioritize]"
```

### Bug Triage:
```
"Bug triage meeting notes:
Critical bug: ... assign to John
High priority: ... Sarah will handle
Medium: ... Mike should fix"
```

### Planning Session:
```
"Sprint planning action items:
Task 1: Update API docs - John
Task 2: Refactor auth - Sarah  
Task 3: Optimize DB - Mike"
```

---

## 🚀 Ready to Use!

Just run:
```bash
./start.sh
```

And start describing your bugs naturally! The AI will:
1. ✅ Create separate tickets for each bug
2. ✅ Add detailed descriptions
3. ✅ Assign to the right people
4. ✅ Set correct priorities
5. ✅ Apply all labels

**Happy bug tracking!** 🎉

