#!/usr/bin/env python3
"""
Demo script showing Stripe integration without running full meeting assistant
Simulates what happens when payment requests are detected in meetings
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.agents import MasterAgent, StripeAgent, SlackAgent
from src.models import Transcript
from datetime import datetime
import uuid


def demo_simple_invoice():
    """Demo: Simple invoice request"""
    print("\n" + "=" * 70)
    print("DEMO 1: Simple Invoice Request")
    print("=" * 70)
    
    transcript_text = """
    Sales Rep: Great! So we've agreed on the enterprise package.
    Client: Yes, that sounds perfect for our needs.
    Sales Rep: Excellent. Let me send you an invoice for $5,000 for the annual subscription.
    Client: That works. Send it over.
    """
    
    print("\n📝 Simulated Meeting Transcript:")
    print(transcript_text)
    
    transcript = Transcript(
        meeting_id=str(uuid.uuid4()),
        full_text=transcript_text,
        start_time=datetime.now()
    )
    
    print("\n🤖 Master Agent analyzing transcript...")
    master = MasterAgent()
    analysis = master.analyze_transcript(transcript)
    
    print(f"\n✅ Found {len(analysis.actions)} action(s)")
    
    for i, action in enumerate(analysis.actions, 1):
        print(f"\n📋 Action {i}:")
        print(f"   Type: {action.action_type.value}")
        print(f"   Confidence: {action.confidence:.2f}")
        
        if action.action_type.value == "stripe_payment_link":
            print(f"   Amount: ${action.data.get('amount', 0):.2f}")
            print(f"   Description: {action.data.get('description', 'N/A')}")
            
            stripe_agent = StripeAgent()
            if stripe_agent.is_enabled():
                print("\n   💳 Creating Stripe payment link...")
                success = stripe_agent.execute(action.data)
                if success:
                    link = stripe_agent.get_last_payment_link()
                    print(f"   ✅ Success! Link: {link}")
                else:
                    print("   ❌ Failed to create payment link")
            else:
                print("   ⚠️  Stripe not configured (set STRIPE_API_KEY in .env)")


def demo_detailed_invoice():
    """Demo: Detailed invoice with recipient"""
    print("\n" + "=" * 70)
    print("DEMO 2: Detailed Invoice with Recipient")
    print("=" * 70)
    
    transcript_text = """
    Consultant: We completed 50 hours of development work this month at $100 per hour.
    Client Manager: Perfect. That's what we expected.
    Consultant: Great. I'll send Acme Corporation an invoice for $5,000 for the development services.
    Client Manager: Please send it to billing@acmecorp.com
    """
    
    print("\n📝 Simulated Meeting Transcript:")
    print(transcript_text)
    
    transcript = Transcript(
        meeting_id=str(uuid.uuid4()),
        full_text=transcript_text,
        start_time=datetime.now()
    )
    
    print("\n🤖 Master Agent analyzing transcript...")
    master = MasterAgent()
    analysis = master.analyze_transcript(transcript)
    
    print(f"\n✅ Found {len(analysis.actions)} action(s)")
    
    for i, action in enumerate(analysis.actions, 1):
        print(f"\n📋 Action {i}:")
        print(f"   Type: {action.action_type.value}")
        print(f"   Confidence: {action.confidence:.2f}")
        
        if action.action_type.value == "stripe_payment_link":
            print(f"   Amount: ${action.data.get('amount', 0):.2f}")
            print(f"   Description: {action.data.get('description', 'N/A')}")
            print(f"   Recipient: {action.data.get('recipient_name', 'N/A')}")
            print(f"   Email: {action.data.get('recipient_email', 'N/A')}")
            
            stripe_agent = StripeAgent()
            if stripe_agent.is_enabled():
                print("\n   💳 Creating Stripe payment link...")
                success = stripe_agent.execute(action.data)
                if success:
                    link = stripe_agent.get_last_payment_link()
                    print(f"   ✅ Success! Link: {link}")
                else:
                    print("   ❌ Failed to create payment link")
            else:
                print("   ⚠️  Stripe not configured (set STRIPE_API_KEY in .env)")


def demo_invoice_with_slack():
    """Demo: Invoice with Slack integration"""
    print("\n" + "=" * 70)
    print("DEMO 3: Invoice with Slack Integration")
    print("=" * 70)
    
    transcript_text = """
    Manager: We need to bill the client $10,000 for the Q4 website redesign project.
    Sales: Got it. I'll handle that.
    Manager: Send the invoice details to the sales channel so everyone knows.
    Sales: Will do. Sending invoice for $10,000 and posting to the sales channel.
    """
    
    print("\n📝 Simulated Meeting Transcript:")
    print(transcript_text)
    
    transcript = Transcript(
        meeting_id=str(uuid.uuid4()),
        full_text=transcript_text,
        start_time=datetime.now()
    )
    
    print("\n🤖 Master Agent analyzing transcript...")
    master = MasterAgent()
    analysis = master.analyze_transcript(transcript)
    
    print(f"\n✅ Found {len(analysis.actions)} action(s)")
    
    for i, action in enumerate(analysis.actions, 1):
        print(f"\n📋 Action {i}:")
        print(f"   Type: {action.action_type.value}")
        print(f"   Confidence: {action.confidence:.2f}")
        
        if action.action_type.value == "stripe_payment_link":
            print(f"   Amount: ${action.data.get('amount', 0):.2f}")
            print(f"   Description: {action.data.get('description', 'N/A')}")
            slack_channel = action.data.get('slack_channel', 'N/A')
            print(f"   Slack Channel: {slack_channel}")
            
            stripe_agent = StripeAgent()
            if stripe_agent.is_enabled():
                print("\n   💳 Creating Stripe payment link...")
                success = stripe_agent.execute(action.data)
                if success:
                    link = stripe_agent.get_last_payment_link()
                    print(f"   ✅ Payment link created: {link}")
                    
                    # Try to send to Slack
                    slack_agent = SlackAgent()
                    if slack_agent.is_enabled() and slack_channel != 'N/A':
                        print(f"\n   💬 Sharing to Slack channel: {slack_channel}")
                        slack_message = {
                            'channel': slack_channel,
                            'text': f"💳 Payment Link Generated\n\n"
                                   f"Amount: ${action.data.get('amount', 0):.2f}\n"
                                   f"Description: {action.data.get('description', 'N/A')}\n\n"
                                   f"Link: {link}"
                        }
                        slack_success = slack_agent.execute(slack_message)
                        if slack_success:
                            print("   ✅ Shared to Slack!")
                        else:
                            print("   ❌ Failed to share to Slack")
                    else:
                        print("   ⚠️  Slack not configured")
                else:
                    print("   ❌ Failed to create payment link")
            else:
                print("   ⚠️  Stripe not configured (set STRIPE_API_KEY in .env)")


def main():
    """Run all demos"""
    print("\n" + "=" * 70)
    print("🎬 STRIPE INTEGRATION DEMO")
    print("=" * 70)
    print("\nThis demo shows how the meeting assistant detects payment requests")
    print("and automatically generates Stripe payment links.")
    print("\nNote: You need STRIPE_API_KEY in your .env file for actual link creation.")
    
    # Check configuration
    try:
        from src.config import get_settings
        settings = get_settings()
        
        if not settings.stripe_api_key:
            print("\n⚠️  WARNING: STRIPE_API_KEY not configured")
            print("   The demo will run but won't create actual payment links.")
            print("   Add STRIPE_API_KEY to your .env file to enable link creation.")
            input("\n   Press Enter to continue anyway...")
    except Exception as e:
        print(f"\n⚠️  Configuration error: {e}")
        input("\n   Press Enter to continue...")
    
    # Run demos
    try:
        demo_simple_invoice()
        input("\n\nPress Enter to continue to next demo...")
        
        demo_detailed_invoice()
        input("\n\nPress Enter to continue to next demo...")
        
        demo_invoice_with_slack()
        
        print("\n" + "=" * 70)
        print("✅ Demo Complete!")
        print("=" * 70)
        print("\nTo use this in real meetings:")
        print("1. Ensure STRIPE_API_KEY is set in .env")
        print("2. Run: python -m src.main")
        print("3. Start talking and mention invoices naturally")
        print("4. Payment links will be generated automatically!")
        print("\nSee STRIPE_QUICKSTART.md for setup instructions.")
        
    except KeyboardInterrupt:
        print("\n\n👋 Demo interrupted. Goodbye!")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        print("\nMake sure you have:")
        print("1. OPENAI_API_KEY in .env (required for AI analysis)")
        print("2. STRIPE_API_KEY in .env (for payment link creation)")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())

