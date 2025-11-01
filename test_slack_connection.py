#!/usr/bin/env python3
"""
Quick test script to verify Slack bot connection
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.agents import SlackAgent
from src.config import get_settings


def main():
    print("\n" + "=" * 60)
    print("Testing Slack Bot Connection")
    print("=" * 60)
    
    # Load settings
    try:
        settings = get_settings()
        print(f"\n✓ Settings loaded")
        print(f"  Bot Token: {settings.slack_bot_token[:20]}..." if settings.slack_bot_token else "  ⚠️  No token found")
        print(f"  Default Channel: {settings.slack_default_channel}")
    except Exception as e:
        print(f"\n❌ Error loading settings: {e}")
        return 1
    
    # Initialize Slack agent
    print("\n" + "-" * 60)
    print("Initializing Slack Agent...")
    print("-" * 60)
    
    slack_agent = SlackAgent()
    
    if not slack_agent.is_enabled():
        print("\n❌ Slack agent is not enabled")
        print("   Check your SLACK_BOT_TOKEN in .env")
        return 1
    
    print("\n✓ Slack agent initialized")
    
    # Test connection
    print("\n" + "-" * 60)
    print("Testing API Connection...")
    print("-" * 60)
    
    if slack_agent.test_connection():
        print("\n✅ SUCCESS! Slack bot is connected and working!")
        
        # List available channels
        print("\n" + "-" * 60)
        print("Available Channels:")
        print("-" * 60)
        
        channels = slack_agent.list_channels()
        if channels:
            for channel in channels[:10]:  # Show first 10 channels
                print(f"  • #{channel['name']} (ID: {channel['id']})")
            if len(channels) > 10:
                print(f"  ... and {len(channels) - 10} more channels")
        else:
            print("  No channels found or unable to list")
        
        print("\n" + "=" * 60)
        print("🎉 Slack Integration Ready!")
        print("=" * 60)
        print("\nYour bot can now:")
        print("  ✓ Send messages to Slack channels")
        print("  ✓ Share payment links automatically")
        print("  ✓ Post meeting summaries")
        print("\nTry running the meeting assistant:")
        print("  python -m src.main")
        
        return 0
    else:
        print("\n❌ Connection test failed")
        print("\nTroubleshooting:")
        print("  1. Verify token in .env is correct")
        print("  2. Check bot has proper permissions (chat:write)")
        print("  3. Ensure bot is installed in your workspace")
        return 1


if __name__ == "__main__":
    sys.exit(main())

