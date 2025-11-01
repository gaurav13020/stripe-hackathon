#!/usr/bin/env python3
"""
Test complete workflow: Multiple bugs + Calendar events + Slack messages from ONE transcript
"""

import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.models import TranscriptSegment, Transcript
from src.agents import MasterAgent, JiraAgent, CalendarAgent, SlackAgent
from src.config import get_settings
from loguru import logger

# Configure logging
logger.remove()
logger.add(
    sys.stderr,
    level="INFO",
    format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <level>{message}</level>"
)

def main():
    """Test complete workflow with everything"""
    
    print("=" * 80)
    print("🎯 COMPLETE WORKFLOW TEST")
    print("Jira Tickets + Calendar Events + Slack Messages - All from ONE transcript!")
    print("=" * 80)
    print()
    
    # Realistic team meeting transcript with bugs, meetings, and updates
    sample_text = """
    Alright team, let's go through our action items from today's standup.
    
    First, we discovered three critical bugs that need immediate attention:
    
    Bug #1: The user authentication system is completely broken on Safari. Users 
    can't log in with OAuth - they're getting an 'invalid token' error. This is 
    affecting about 200 customers right now. John, you built the auth module, 
    can you jump on this? Mark it as critical priority and add labels 'security' 
    and 'urgent'.
    
    Bug #2: Payment processing is failing intermittently. Around 30% of checkout 
    transactions are failing with gateway timeout errors. This started after 
    yesterday's deployment. Sarah, you deployed those payment changes, please 
    investigate urgently. High priority, add labels 'payment' and 'production-issue'.
    
    Bug #3: Database performance has degraded significantly. The user dashboard 
    is taking 25 seconds to load and reports are timing out completely. We're 
    seeing connection pool exhaustion in the logs. Mike, you're our DB expert, 
    can you optimize the queries? Medium priority but we need it fixed this sprint. 
    Tag it with 'database' and 'performance'.
    
    Now for scheduling: We need to set up a few meetings.
    
    First, let's schedule a bug triage session for tomorrow, Wednesday, at 10 AM. 
    Invite John, Sarah, and Mike - we'll review progress on these critical bugs. 
    Should take about 1 hour. Set a 15-minute reminder before the meeting.
    
    Also, schedule our sprint retrospective for Friday at 2 PM. Invite the entire 
    engineering team. This will be a 90-minute session. Add it to everyone's calendar.
    
    And finally, can someone post an update in the #engineering Slack channel? 
    Let them know we're pushing the hotfix deployment to production tonight at 
    8 PM. Include a reminder that everyone should be on standby in case we need 
    rollback support.
    
    Also send a message to the #product channel letting them know about the 
    authentication bug affecting Safari users. Tell them we're working on it 
    with high priority and expect to have it fixed by end of day tomorrow.
    
    That's everything. Let's get to work!
    """
    
    print("📝 MEETING TRANSCRIPT:")
    print("-" * 80)
    print(sample_text.strip())
    print("-" * 80)
    print()
    
    # Create transcript
    transcript = Transcript(
        segments=[TranscriptSegment(
            text=sample_text,
            timestamp=datetime.now(),
            duration=90.0
        )],
        full_text=sample_text,
        meeting_id="complete-workflow-test",
        start_time=datetime.now()
    )
    
    # Analyze with AI
    print("🤖 AI is analyzing the transcript...")
    print("   Looking for: Jira tickets, Calendar events, Slack messages")
    print()
    
    master_agent = MasterAgent()
    analysis = master_agent.analyze_transcript(transcript)
    
    # Display results
    print("=" * 80)
    print("📊 AI ANALYSIS COMPLETE")
    print("=" * 80)
    print()
    
    print(f"📋 Summary: {analysis.summary}")
    print()
    
    # Categorize actions
    jira_tickets = [a for a in analysis.actions if a.action_type.value == "jira_ticket"]
    calendar_events = [a for a in analysis.actions if a.action_type.value == "calendar_event"]
    slack_messages = [a for a in analysis.actions if a.action_type.value == "slack_message"]
    
    print(f"🎯 FOUND {len(analysis.actions)} TOTAL ACTIONS:")
    print(f"   📋 {len(jira_tickets)} Jira Tickets")
    print(f"   📅 {len(calendar_events)} Calendar Events")
    print(f"   💬 {len(slack_messages)} Slack Messages")
    print()
    
    # Show Jira tickets
    if jira_tickets:
        print("=" * 80)
        print(f"📋 JIRA TICKETS ({len(jira_tickets)})")
        print("=" * 80)
        print()
        for i, action in enumerate(jira_tickets, 1):
            data = action.data
            print(f"Ticket #{i}: {data.get('summary')}")
            print(f"  Assignee: {data.get('assignee', 'Unassigned')}")
            print(f"  Priority: {data.get('priority', 'Medium')}")
            print(f"  Type: {data.get('issue_type', 'Task')}")
            print(f"  Labels: {', '.join(data.get('labels', []))}")
            print(f"  Description: {data.get('description', '')[:80]}...")
            print()
    
    # Show Calendar events
    if calendar_events:
        print("=" * 80)
        print(f"📅 CALENDAR EVENTS ({len(calendar_events)})")
        print("=" * 80)
        print()
        for i, action in enumerate(calendar_events, 1):
            data = action.data
            print(f"Meeting #{i}: {data.get('title')}")
            print(f"  When: {data.get('start_time')}")
            print(f"  Duration: {data.get('end_time')}")
            attendees = data.get('attendees', [])
            if attendees:
                print(f"  Attendees: {', '.join(attendees)}")
            print(f"  Description: {data.get('description', 'N/A')[:80]}...")
            print()
    
    # Show Slack messages
    if slack_messages:
        print("=" * 80)
        print(f"💬 SLACK MESSAGES ({len(slack_messages)})")
        print("=" * 80)
        print()
        for i, action in enumerate(slack_messages, 1):
            data = action.data
            print(f"Message #{i}:")
            print(f"  Channel: {data.get('channel')}")
            print(f"  Text: {data.get('text', '')[:100]}...")
            print()
    
    # Execution
    print("=" * 80)
    print("🚀 READY TO EXECUTE ALL ACTIONS")
    print("=" * 80)
    print()
    
    settings = get_settings()
    response = input(f"Execute all {len(analysis.actions)} actions? (y/N): ")
    
    if response.lower() == 'y':
        print()
        
        # Execute Jira tickets
        if jira_tickets and settings.enable_jira:
            print("📋 Creating Jira tickets...")
            jira_agent = JiraAgent()
            if jira_agent.is_enabled():
                for i, action in enumerate(jira_tickets, 1):
                    data = action.data
                    print(f"  [{i}/{len(jira_tickets)}] Creating: {data.get('summary')}...")
                    success = jira_agent.execute(data)
                    if success:
                        print(f"      ✅ Created!")
                    else:
                        print(f"      ❌ Failed")
                print()
        
        # Execute Calendar events
        if calendar_events and settings.enable_calendar:
            print("📅 Creating calendar events...")
            calendar_agent = CalendarAgent()
            if calendar_agent.is_enabled():
                for i, action in enumerate(calendar_events, 1):
                    data = action.data
                    print(f"  [{i}/{len(calendar_events)}] Creating: {data.get('title')}...")
                    success = calendar_agent.execute(data)
                    if success:
                        print(f"      ✅ Created!")
                    else:
                        print(f"      ❌ Failed")
            else:
                print("  ⚠️  Calendar agent not configured (optional)")
            print()
        
        # Execute Slack messages
        if slack_messages and settings.enable_slack:
            print("💬 Sending Slack messages...")
            slack_agent = SlackAgent()
            if slack_agent.is_enabled():
                for i, action in enumerate(slack_messages, 1):
                    data = action.data
                    print(f"  [{i}/{len(slack_messages)}] Sending to: {data.get('channel')}...")
                    success = slack_agent.execute(data)
                    if success:
                        print(f"      ✅ Sent!")
                    else:
                        print(f"      ❌ Failed")
            else:
                print("  ⚠️  Slack agent not configured (optional)")
            print()
        
        print("=" * 80)
        print("✨ EXECUTION COMPLETE!")
        print("=" * 80)
        print()
        print(f"✅ Jira Tickets: {len(jira_tickets)} created")
        print(f"✅ Calendar Events: {len(calendar_events)} scheduled")
        print(f"✅ Slack Messages: {len(slack_messages)} sent")
        print()
        print(f"Check your Jira: {settings.jira_url}")
        print(f"Check your Calendar: Google Calendar")
        print(f"Check your Slack: Workspace")
    else:
        print("Skipped execution")
    
    print()
    print("=" * 80)
    print("KEY TAKEAWAY:")
    print("=" * 80)
    print("🎉 From ONE transcript, the AI automatically decided:")
    print("   ✅ Which items need Jira tickets")
    print("   ✅ Which items need calendar events")
    print("   ✅ Which items need Slack messages")
    print("   ✅ All with proper details, assignees, and context!")
    print()


if __name__ == "__main__":
    main()

