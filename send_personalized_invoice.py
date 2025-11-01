#!/usr/bin/env python3
"""
Send a personalized test invoice with meeting context
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.agents import StripeAgent, EmailAgent


def main():
    print("\n" + "=" * 60)
    print("Sending PERSONALIZED Invoice Email with Meeting Context")
    print("=" * 60)
    
    # Initialize agents
    stripe_agent = StripeAgent()
    email_agent = EmailAgent()
    
    # Step 1: Create Stripe payment link
    print("\n✓ Creating Stripe payment link...")
    
    payment_data = {
        "amount": 7500.00,
        "currency": "usd",
        "description": "Q4 Consulting Services - Website Redesign Project",
        "recipient_name": "Gaurav Singh",
        "recipient_email": "gauravsingh13020@gmail.com",
        "metadata": {
            "project": "Website Redesign",
            "quarter": "Q4 2025"
        }
    }
    
    stripe_agent.execute(payment_data)
    payment_link = stripe_agent.get_last_payment_link()
    
    # Step 2: Send personalized email with meeting context
    print("✓ Sending personalized email with meeting context...")
    
    # Simulating what would come from a real meeting transcript
    meeting_context = """We discussed the Q4 website redesign project during our call. 
The project includes modernizing the UI, implementing the new design system, 
and optimizing for mobile responsiveness. As agreed, the total cost for 
150 hours of development work at $50/hour comes to $7,500."""
    
    email_data = {
        'to_email': 'gauravsingh13020@gmail.com',
        'subject': '💳 Invoice: Q4 Website Redesign Project - $7,500',
        'amount': 7500.00,
        'description': 'Q4 Consulting Services - Website Redesign Project (150 hours @ $50/hr)',
        'payment_link': payment_link,
        'meeting_context': meeting_context,
        'recipient_name': 'Gaurav'
    }
    
    email_agent.execute(email_data)
    
    print("\n" + "=" * 60)
    print("🎉 PERSONALIZED INVOICE SENT!")
    print("=" * 60)
    print("\n📧 Check: gauravsingh13020@gmail.com")
    print("\n✨ This email now includes:")
    print("  • Personalized greeting: 'Hello Gaurav,'")
    print("  • Meeting context box with conversation details")
    print("  • Professional invoice formatting")
    print("  • Stripe payment button")
    print("\nThe recipient will see EXACTLY what was discussed!")
    print("\n💳 Payment Link: " + payment_link)
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()

