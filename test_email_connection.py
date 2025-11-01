#!/usr/bin/env python3
"""
Quick test script to verify Email connection
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.agents import EmailAgent
from src.config import get_settings


def main():
    print("\n" + "=" * 60)
    print("Testing Email Connection")
    print("=" * 60)
    
    # Load settings
    try:
        settings = get_settings()
        print(f"\n✓ Settings loaded")
        print(f"  Email: {settings.email_address}")
        print(f"  SMTP Server: {settings.smtp_server}:{settings.smtp_port}")
    except Exception as e:
        print(f"\n❌ Error loading settings: {e}")
        return 1
    
    # Initialize Email agent
    print("\n" + "-" * 60)
    print("Initializing Email Agent...")
    print("-" * 60)
    
    email_agent = EmailAgent()
    
    if not email_agent.is_enabled():
        print("\n❌ Email agent is not enabled")
        print("   Check your email credentials in .env")
        return 1
    
    print("\n✓ Email agent initialized")
    
    # Test connection
    print("\n" + "-" * 60)
    print("Testing SMTP Connection...")
    print("-" * 60)
    
    if email_agent.test_connection():
        print("\n✅ SUCCESS! Email is connected and working!")
        print("\n" + "=" * 60)
        print("🎉 Email Integration Ready!")
        print("=" * 60)
        print("\nYour assistant can now:")
        print("  ✓ Email Stripe payment links to customers")
        print("  ✓ Send formatted invoices automatically")
        print("  ✓ Extract email addresses from conversations")
        print("\nTry saying during a meeting:")
        print('  "Send an invoice for $5,000 to billing@acmecorp.com"')
        
        return 0
    else:
        print("\n❌ Connection test failed")
        print("\nTroubleshooting:")
        print("  1. Verify email and app password in .env are correct")
        print("  2. Make sure 2FA is enabled on Gmail")
        print("  3. Use an App Password (not your regular password)")
        return 1


if __name__ == "__main__":
    sys.exit(main())

