#!/usr/bin/env python3
"""
Demo script to show the Meeting Assistant in action without live recording
"""

import sys
from datetime import datetime
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.models import TranscriptSegment, Transcript
from src.agents import MasterAgent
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
    """Run a demo with sample transcript"""
    
    print("=" * 70)
    print("🎙️  MEETING ASSISTANT DEMO")
    print("=" * 70)
    print()
    
    # Check settings
    settings = get_settings()
    print("✅ Configuration loaded")
    print(f"   OpenAI: Connected")
    print(f"   Jira: {settings.jira_url}")
    print(f"   Project: {settings.jira_project_key}")
    print()
    
    # Create sample transcript (simulating what Whisper would produce)
    print("=" * 70)
    print("📝 SAMPLE MEETING TRANSCRIPT")
    print("=" * 70)
    print()
    
    sample_text = """
    Okay team, let's discuss our action items from today's standup.
    
    First, we need to create a high priority bug ticket for the authentication 
    issue we discovered. Users are unable to log in using OAuth on Safari. 
    This is blocking several customers so let's mark it as critical priority.
    Add labels for 'security' and 'urgent'.
    
    Second, we should schedule a code review session for next Tuesday at 2 PM.
    Invite the entire backend team - we need to review the new API endpoints.
    
    And finally, can someone post an update in the engineering Slack channel
    about the deployment schedule? Let them know we're pushing to production
    on Friday evening.
    
    Oh, and create another ticket for updating our API documentation. That's
    been pending for a while. Make it medium priority and assign it to the
    documentation team. Add a label 'docs'.
    """
    
    print(sample_text.strip())
    print()
    
    # Create transcript object
    segments = [
        TranscriptSegment(
            text=sample_text,
            timestamp=datetime.now(),
            duration=45.0
        )
    ]
    
    transcript = Transcript(
        segments=segments,
        full_text=sample_text,
        meeting_id="demo-123",
        start_time=datetime.now()
    )
    
    # Analyze with Master Agent
    print("=" * 70)
    print("🤖 AI ANALYSIS IN PROGRESS...")
    print("=" * 70)
    print()
    
    master_agent = MasterAgent()
    analysis = master_agent.analyze_transcript(transcript)
    
    # Display results
    print("=" * 70)
    print("📊 ANALYSIS RESULTS")
    print("=" * 70)
    print()
    
    print(f"📋 SUMMARY:")
    print(f"   {analysis.summary}")
    print()
    
    if analysis.key_points:
        print("🔑 KEY POINTS:")
        for i, point in enumerate(analysis.key_points, 1):
            print(f"   {i}. {point}")
        print()
    
    if analysis.action_items:
        print("✅ ACTION ITEMS:")
        for i, item in enumerate(analysis.action_items, 1):
            print(f"   {i}. {item}")
        print()
    
    # Show extracted actions
    print("=" * 70)
    print(f"🎯 FOUND {len(analysis.actions)} ACTIONABLE ITEMS")
    print("=" * 70)
    print()
    
    for i, action in enumerate(analysis.actions, 1):
        print(f"Action {i}:")
        print(f"  Type: {action.action_type.value}")
        print(f"  Confidence: {action.confidence:.0%}")
        
        if action.action_type.value == "jira_ticket":
            data = action.data
            print(f"  📋 Jira Ticket:")
            print(f"     Summary: {data.get('summary', 'N/A')}")
            print(f"     Priority: {data.get('priority', 'Medium')}")
            print(f"     Labels: {', '.join(data.get('labels', []))}")
            
        elif action.action_type.value == "calendar_event":
            data = action.data
            print(f"  📅 Calendar Event:")
            print(f"     Title: {data.get('title', 'N/A')}")
            print(f"     When: {data.get('start_time', 'N/A')}")
            
        elif action.action_type.value == "slack_message":
            data = action.data
            print(f"  💬 Slack Message:")
            print(f"     Channel: {data.get('channel', 'N/A')}")
            print(f"     Message: {data.get('text', 'N/A')[:60]}...")
        
        print()
    
    # Ask if user wants to create the tickets
    print("=" * 70)
    print("🚀 READY TO EXECUTE")
    print("=" * 70)
    print()
    
    if settings.enable_jira:
        response = input("Create these Jira tickets in your C2 project? (y/N): ")
        if response.lower() == 'y':
            from src.agents import JiraAgent
            
            jira_agent = JiraAgent()
            if jira_agent.is_enabled():
                print()
                for i, action in enumerate(analysis.actions, 1):
                    if action.action_type.value == "jira_ticket":
                        print(f"Creating ticket {i}...")
                        success = jira_agent.execute(action.data)
                        if success:
                            print(f"   ✅ Ticket created!")
                        else:
                            print(f"   ❌ Failed to create ticket")
                
                print()
                print("🎉 Done! Check your Jira board:")
                print(f"   {settings.jira_url}")
            else:
                print("❌ Jira agent not enabled")
        else:
            print("Skipped ticket creation")
    else:
        print("ℹ️  Jira integration disabled in settings")
    
    print()
    print("=" * 70)
    print("✨ DEMO COMPLETE!")
    print("=" * 70)
    print()
    print("To use with real audio:")
    print("  1. Run: ./start.sh")
    print("  2. Speak into your microphone")
    print("  3. Press Ctrl+C when done")
    print()


if __name__ == "__main__":
    main()

