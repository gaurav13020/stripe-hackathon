#!/usr/bin/env python3
"""
Test script for Stripe integration
Tests the Stripe agent's ability to create payment links
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.agents import StripeAgent, SlackAgent
from src.config import get_settings
from loguru import logger


def test_stripe_connection():
    """Test Stripe API connection"""
    print("=" * 60)
    print("Testing Stripe Connection")
    print("=" * 60)
    
    agent = StripeAgent()
    
    if not agent.is_enabled():
        print("❌ Stripe agent is not enabled")
        print("Please set STRIPE_API_KEY in your .env file")
        return False
    
    success = agent.test_connection()
    if success:
        print("✅ Stripe connection successful!")
        return True
    else:
        print("❌ Stripe connection failed")
        return False


def test_payment_link_creation():
    """Test creating a payment link"""
    print("\n" + "=" * 60)
    print("Testing Payment Link Creation")
    print("=" * 60)
    
    agent = StripeAgent()
    
    if not agent.is_enabled():
        print("❌ Stripe agent is not enabled")
        return False
    
    # Test data
    payment_data = {
        "amount": 100.00,
        "currency": "usd",
        "description": "Test Payment - Meeting Assistant Demo",
        "recipient_name": "Test Customer",
        "recipient_email": "test@example.com",
        "slack_channel": "#sales",
        "metadata": {
            "source": "meeting_assistant",
            "test": "true"
        }
    }
    
    success = agent.execute(payment_data)
    
    if success:
        print("✅ Payment link created successfully!")
        link = agent.get_last_payment_link()
        print(f"\n📋 Payment Link: {link}")
        return True
    else:
        print("❌ Failed to create payment link")
        return False


def test_full_workflow():
    """Test full workflow: create payment link and share on Slack"""
    print("\n" + "=" * 60)
    print("Testing Full Workflow (Stripe + Slack)")
    print("=" * 60)
    
    stripe_agent = StripeAgent()
    slack_agent = SlackAgent()
    
    if not stripe_agent.is_enabled():
        print("❌ Stripe agent is not enabled")
        return False
    
    # Create payment link
    payment_data = {
        "amount": 2500.00,
        "currency": "usd",
        "description": "Q4 Consulting Services - 50 hours @ $50/hr",
        "recipient_name": "Acme Corporation",
        "recipient_email": "billing@acmecorp.com",
        "slack_channel": "#sales",
        "metadata": {
            "project": "Website Redesign",
            "quarter": "Q4 2025"
        }
    }
    
    stripe_success = stripe_agent.execute(payment_data)
    
    if not stripe_success:
        print("❌ Failed to create payment link")
        return False
    
    print("✅ Payment link created!")
    
    # Share on Slack if enabled
    if slack_agent.is_enabled():
        link = stripe_agent.get_last_payment_link()
        data = stripe_agent.get_last_payment_data()
        
        slack_message = {
            'channel': data.slack_channel or "#general",
            'text': f"💳 **Payment Link Generated**\n\n"
                   f"**Amount:** ${data.amount:.2f} {data.currency.upper()}\n"
                   f"**Description:** {data.description}\n"
                   f"**Recipient:** {data.recipient_name}\n\n"
                   f"**Payment Link:** {link}"
        }
        
        slack_success = slack_agent.execute(slack_message)
        
        if slack_success:
            print("✅ Payment link shared on Slack!")
        else:
            print("⚠️  Payment link created but Slack sharing failed")
    else:
        print("⚠️  Slack agent not enabled - skipping Slack notification")
    
    return True


def main():
    """Run all tests"""
    print("\n🧪 Stripe Integration Test Suite\n")
    
    # Check if .env exists
    if not Path(".env").exists():
        print("❌ Error: .env file not found!")
        print("Please create a .env file with your API keys")
        print("See README.md for setup instructions")
        sys.exit(1)
    
    settings = get_settings()
    
    if not settings.stripe_api_key:
        print("❌ Error: STRIPE_API_KEY not configured in .env")
        print("\nTo use Stripe integration:")
        print("1. Sign up at https://stripe.com")
        print("2. Get your API key from https://dashboard.stripe.com/test/apikeys")
        print("3. Add STRIPE_API_KEY=sk_test_... to your .env file")
        sys.exit(1)
    
    # Run tests
    tests_passed = 0
    tests_total = 3
    
    if test_stripe_connection():
        tests_passed += 1
    
    if test_payment_link_creation():
        tests_passed += 1
    
    if test_full_workflow():
        tests_passed += 1
    
    # Summary
    print("\n" + "=" * 60)
    print(f"Test Results: {tests_passed}/{tests_total} passed")
    print("=" * 60)
    
    if tests_passed == tests_total:
        print("🎉 All tests passed!")
        return 0
    else:
        print(f"⚠️  {tests_total - tests_passed} test(s) failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())

