#!/usr/bin/env python3
"""
Quick test script to verify Jira connection
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.agents import JiraAgent
from src.config import get_settings


def main():
    print("\n" + "=" * 60)
    print("Testing Jira Connection")
    print("=" * 60)
    
    # Load settings
    try:
        settings = get_settings()
        print(f"\n✓ Settings loaded")
        print(f"  Jira URL: {settings.jira_url}")
        print(f"  Jira Email: {settings.jira_email}")
        print(f"  Project Key: {settings.jira_project_key}")
    except Exception as e:
        print(f"\n❌ Error loading settings: {e}")
        return 1
    
    # Initialize Jira agent
    print("\n" + "-" * 60)
    print("Initializing Jira Agent...")
    print("-" * 60)
    
    jira_agent = JiraAgent()
    
    if not jira_agent.is_enabled():
        print("\n❌ Jira agent is not enabled")
        print("   Check your Jira credentials in .env")
        return 1
    
    print("\n✓ Jira agent initialized")
    
    # Test connection
    print("\n" + "-" * 60)
    print("Testing API Connection...")
    print("-" * 60)
    
    if jira_agent.test_connection():
        print("\n✅ SUCCESS! Jira is connected and working!")
        print("\n" + "=" * 60)
        print("🎉 Jira Integration Ready!")
        print("=" * 60)
        print("\nYour assistant can now:")
        print("  ✓ Create Jira tickets automatically")
        print("  ✓ Assign tickets to team members")
        print("  ✓ Set priorities and labels")
        print("\nTry saying during a meeting:")
        print('  "Create a high priority ticket for the login bug"')
        
        return 0
    else:
        print("\n❌ Connection test failed")
        print("\nTroubleshooting:")
        print("  1. Verify credentials in .env are correct")
        print("  2. Check you have access to the Jira project")
        print("  3. Ensure API token has proper permissions")
        return 1


if __name__ == "__main__":
    sys.exit(main())

