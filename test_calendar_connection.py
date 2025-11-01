#!/usr/bin/env python3
"""
Quick test script to verify Google Calendar connection
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.agents import CalendarAgent
from src.config import get_settings


def main():
    print("\n" + "=" * 60)
    print("Testing Google Calendar Connection")
    print("=" * 60)
    
    # Load settings
    try:
        settings = get_settings()
        print(f"\n✓ Settings loaded")
        print(f"  Credentials file: {settings.google_calendar_credentials_file}")
        print(f"  Token file: {settings.google_calendar_token_file}")
    except Exception as e:
        print(f"\n❌ Error loading settings: {e}")
        return 1
    
    # Initialize Calendar agent
    print("\n" + "-" * 60)
    print("Initializing Google Calendar Agent...")
    print("-" * 60)
    
    calendar_agent = CalendarAgent()
    
    if not calendar_agent.is_enabled():
        print("\n❌ Calendar agent is not enabled")
        print("   Check your Google Calendar credentials in .env")
        return 1
    
    print("\n✓ Calendar agent initialized")
    
    # Test connection
    print("\n" + "-" * 60)
    print("Testing API Connection...")
    print("-" * 60)
    print("\n⚠️  First time setup: A browser will open to authorize access.")
    print("   Please authorize the app in your browser.")
    
    if calendar_agent.test_connection():
        print("\n✅ SUCCESS! Google Calendar is connected and working!")
        print("\n" + "=" * 60)
        print("🎉 Google Calendar Integration Ready!")
        print("=" * 60)
        print("\nYour assistant can now:")
        print("  ✓ Create calendar events automatically")
        print("  ✓ Schedule meetings with attendees")
        print("  ✓ Set reminders and locations")
        print("\nTry saying during a meeting:")
        print('  "Schedule a follow-up meeting next Tuesday at 2pm"')
        
        return 0
    else:
        print("\n❌ Connection test failed")
        print("\nTroubleshooting:")
        print("  1. Make sure you authorized the app in your browser")
        print("  2. Check credentials file exists and is valid")
        print("  3. Ensure Google Calendar API is enabled in your project")
        return 1


if __name__ == "__main__":
    sys.exit(main())

