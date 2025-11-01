#!/usr/bin/env python3
"""
Quick script to check Jira projects and test ticket creation
"""

from src.agents import JiraAgent
from src.models import JiraTicket, Priority

def main():
    print("=" * 60)
    print("Jira Connection Check")
    print("=" * 60)
    print()
    
    # Initialize Jira agent
    agent = JiraAgent()
    
    if not agent.is_enabled():
        print("❌ Jira agent not enabled. Check your .env configuration.")
        return
    
    # Test connection
    if agent.test_connection():
        print("✅ Connected to Jira!")
        print()
        
        # List projects
        projects = agent.get_projects()
        print(f"📋 Available Projects ({len(projects)}):")
        for project in projects:
            print(f"   • {project['key']}: {project['name']}")
        
        print()
        print("=" * 60)
        print("Test Ticket Creation")
        print("=" * 60)
        print()
        
        response = input("Create a test ticket? (y/N): ")
        if response.lower() == 'y':
            # Create test ticket
            test_ticket = JiraTicket(
                summary="[TEST] Meeting Assistant Test Ticket",
                description="This is a test ticket created by the Meeting Assistant to verify Jira integration is working correctly.\n\nYou can safely delete this ticket.",
                priority=Priority.LOW,
                labels=["test", "meeting-assistant"],
                issue_type="Task"
            )
            
            print(f"\nCreating ticket in project: {agent.project_key}")
            success = agent.execute(test_ticket.dict())
            
            if success:
                print("✅ Test ticket created successfully!")
                print(f"   Check your board at: https://sjsu-se-272.atlassian.net/")
            else:
                print("❌ Failed to create test ticket")
        else:
            print("Skipped test ticket creation")
    else:
        print("❌ Failed to connect to Jira")
    
    print()


if __name__ == "__main__":
    main()

