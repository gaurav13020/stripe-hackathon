#!/usr/bin/env python3
"""
Send a test invoice email with Stripe payment link
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.agents import StripeAgent, EmailAgent
from src.config import get_settings


def main():
    print("\n" + "=" * 60)
    print("Sending Test Invoice Email")
    print("=" * 60)
    
    # Initialize agents
    stripe_agent = StripeAgent()
    email_agent = EmailAgent()
    
    if not stripe_agent.is_enabled():
        print("❌ Stripe agent not enabled")
        return 1
    
    if not email_agent.is_enabled():
        print("❌ Email agent not enabled")
        return 1
    
    print("\n✓ Both agents initialized successfully")
    
    # Step 1: Create Stripe payment link
    print("\n" + "-" * 60)
    print("Step 1: Creating Stripe Payment Link")
    print("-" * 60)
    
    payment_data = {
        "amount": 500.00,
        "currency": "usd",
        "description": "Test Invoice - Meeting Assistant Demo",
        "recipient_name": "Gaurav Singh",
        "recipient_email": "gauravsingh13020@gmail.com",
        "metadata": {
            "test": "true",
            "demo": "stripe_hackathon"
        }
    }
    
    stripe_success = stripe_agent.execute(payment_data)
    
    if not stripe_success:
        print("❌ Failed to create Stripe payment link")
        return 1
    
    payment_link = stripe_agent.get_last_payment_link()
    print(f"\n✅ Payment link created: {payment_link}")
    
    # Step 2: Send email
    print("\n" + "-" * 60)
    print("Step 2: Sending Email to gauravsingh13020@gmail.com")
    print("-" * 60)
    
    email_data = {
        'to_email': 'gauravsingh13020@gmail.com',
        'subject': '💳 Invoice for Meeting Assistant Demo - $500.00',
        'amount': 500.00,
        'description': 'Test Invoice - Meeting Assistant Demo',
        'payment_link': payment_link
    }
    
    email_success = email_agent.execute(email_data)
    
    if email_success:
        print("\n" + "=" * 60)
        print("🎉 SUCCESS!")
        print("=" * 60)
        print("\n✅ Test invoice email sent successfully!")
        print(f"\n📧 Check your inbox: gauravsingh13020@gmail.com")
        print(f"\n💳 Payment Link: {payment_link}")
        print("\nThe email includes:")
        print("  • Professional HTML formatting")
        print("  • Amount: $500.00 USD")
        print("  • Big 'Pay Invoice Now' button")
        print("  • Stripe branding")
        print("\nClick the button in the email to see the Stripe checkout!")
        print("\n" + "=" * 60)
        return 0
    else:
        print("\n❌ Failed to send email")
        return 1


if __name__ == "__main__":
    sys.exit(main())

