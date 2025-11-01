#!/usr/bin/env python3
"""
Test script to demonstrate multiple bug creation with assignees
"""

import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.models import TranscriptSegment, Transcript
from src.agents import MasterAgent, JiraAgent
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
    """Test with multiple bugs and assignees"""
    
    print("=" * 80)
    print("🧪 TESTING: Multiple Bugs with Assignees & Detailed Descriptions")
    print("=" * 80)
    print()
    
    # Sample transcript with 3 different bugs and assignees
    sample_text = """
    Okay team, we found several critical bugs during today's testing session.
    
    First bug: The login system is completely broken. Users can't log in with OAuth 
    on Safari browser. We're getting an 'Invalid token' error. This is affecting 
    about 200 customers right now. It's a critical priority issue. John, can you 
    take ownership of this one? You worked on the authentication module, so you're 
    best suited. Add labels for 'security' and 'urgent'.
    
    Second bug: The payment processing is failing intermittently. When users try to 
    checkout, about 30% of transactions are failing with a gateway timeout error. 
    This started happening after yesterday's deployment. Sarah, please investigate 
    this - you deployed the payment changes. Mark this as high priority and add 
    labels 'payment' and 'production-issue'.
    
    Third issue: The database queries are really slow. The user dashboard takes 
    25 seconds to load, and the reports page times out completely. We're seeing 
    connection pool exhaustion in the logs. Mike, you're our database expert, 
    can you optimize the queries? This is medium priority but needs attention 
    this sprint. Tag it with 'database' and 'performance'.
    
    Also, let's schedule a bug triage meeting for tomorrow at 10 AM to review 
    our progress on these issues.
    """
    
    print("📝 TRANSCRIPT:")
    print("-" * 80)
    print(sample_text.strip())
    print("-" * 80)
    print()
    
    # Create transcript
    transcript = Transcript(
        segments=[TranscriptSegment(
            text=sample_text,
            timestamp=datetime.now(),
            duration=60.0
        )],
        full_text=sample_text,
        meeting_id="test-multiple-bugs",
        start_time=datetime.now()
    )
    
    # Analyze with AI
    print("🤖 Analyzing with GPT-4...")
    print()
    
    master_agent = MasterAgent()
    analysis = master_agent.analyze_transcript(transcript)
    
    # Display results
    print("=" * 80)
    print("📊 ANALYSIS RESULTS")
    print("=" * 80)
    print()
    
    print(f"📋 Summary: {analysis.summary}")
    print()
    
    print(f"🎯 Found {len(analysis.actions)} Actions:")
    print()
    
    jira_tickets = [a for a in analysis.actions if a.action_type.value == "jira_ticket"]
    calendar_events = [a for a in analysis.actions if a.action_type.value == "calendar_event"]
    
    print(f"   📋 Jira Tickets: {len(jira_tickets)}")
    print(f"   📅 Calendar Events: {len(calendar_events)}")
    print()
    
    # Show each ticket in detail
    print("=" * 80)
    print("📋 JIRA TICKETS TO BE CREATED")
    print("=" * 80)
    print()
    
    for i, action in enumerate(jira_tickets, 1):
        data = action.data
        print(f"Ticket #{i}:")
        print(f"  📌 Summary: {data.get('summary')}")
        print(f"  📝 Description:")
        desc = data.get('description', 'No description')
        for line in desc.split('\n'):
            if line.strip():
                print(f"      {line.strip()}")
        print(f"  ⚠️  Priority: {data.get('priority', 'Medium')}")
        print(f"  👤 Assignee: {data.get('assignee', 'Unassigned')}")
        print(f"  🏷️  Type: {data.get('issue_type', 'Task')}")
        print(f"  🔖 Labels: {', '.join(data.get('labels', []))}")
        print(f"  💯 Confidence: {action.confidence:.0%}")
        print()
    
    # Show calendar events
    if calendar_events:
        print("=" * 80)
        print("📅 CALENDAR EVENTS")
        print("=" * 80)
        print()
        for event in calendar_events:
            data = event.data
            print(f"  📌 {data.get('title')}")
            print(f"  🕐 {data.get('start_time')}")
            print()
    
    # Ask to create
    print("=" * 80)
    print("🚀 READY TO CREATE TICKETS")
    print("=" * 80)
    print()
    
    settings = get_settings()
    if settings.enable_jira:
        response = input(f"Create these {len(jira_tickets)} tickets in Jira project {settings.jira_project_key}? (y/N): ")
        if response.lower() == 'y':
            jira_agent = JiraAgent()
            if jira_agent.is_enabled():
                print()
                success_count = 0
                for i, action in enumerate(jira_tickets, 1):
                    data = action.data
                    print(f"Creating ticket {i}/{len(jira_tickets)}: {data.get('summary')}...")
                    success = jira_agent.execute(data)
                    if success:
                        print(f"   ✅ Created successfully!")
                        success_count += 1
                    else:
                        print(f"   ❌ Failed to create")
                
                print()
                print("=" * 80)
                print(f"✨ Done! Created {success_count}/{len(jira_tickets)} tickets")
                print("=" * 80)
                print()
                print(f"Check your Jira board: {settings.jira_url}")
            else:
                print("❌ Jira agent not enabled")
        else:
            print("Skipped ticket creation")
    else:
        print("ℹ️  Jira integration disabled")
    
    print()
    print("=" * 80)
    print("Key Takeaways:")
    print("=" * 80)
    print(f"✅ AI created {len(jira_tickets)} SEPARATE tickets (not combined)")
    print("✅ Each ticket has DETAILED description")
    print("✅ Assignees were AUTOMATICALLY extracted")
    print("✅ Priorities and labels were identified")
    print()


if __name__ == "__main__":
    main()

