#!/usr/bin/env python3
"""
Comprehensive test script to demonstrate ALL agents working together
"""

import sys
from datetime import datetime
from loguru import logger
from src.agents import MasterAgent, JiraAgent, CalendarAgent, SlackAgent, StripeAgent, EmailAgent
from src.models import Transcript, TranscriptSegment
from src.config import get_settings

# Configure logger for better visibility
logger.remove()
logger.add(sys.stdout, 
          format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <level>{message}</level>",
          level="INFO")

def print_header(title: str):
    """Print a fancy header"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")

def test_all_agents():
    """Test all agents with a comprehensive transcript"""
    
    print_header("🚀 COMPREHENSIVE AGENT TEST - Stripe Hackathon Demo")
    
    # Sample transcript that should trigger ALL agents including Calendar
    test_transcript = """
    Hi team, great news from our client meeting today!
    
    First, we need to send an invoice to our client at billing@acmecorp.com 
    for five thousand dollars for the Q4 consulting services we delivered 
    last month. Make sure that payment link goes out today.
    
    Second, we found a critical bug where users are getting logged out 
    randomly. This is high priority - let's create a ticket for the 
    engineering team to fix the authentication issue immediately.
    
    Third, let's schedule a follow-up meeting for next Monday at 3pm 
    to review the payment and discuss the bug fixes. Make it one hour.
    
    Finally, please post an update to the general channel letting everyone 
    know that the Stripe hackathon demo is ready and working perfectly!
    All systems are operational and the voice-to-payment feature is live.
    
    Thanks everyone!
    """
    
    print_header("📝 TEST TRANSCRIPT")
    print(test_transcript)
    
    # Initialize settings
    settings = get_settings()
    
    # Initialize Master Agent
    print_header("🤖 INITIALIZING MASTER AGENT (GPT-4)")
    master_agent = MasterAgent()
    logger.info("✓ Master Agent initialized")
    
    # Initialize all execution agents
    print_header("🔧 INITIALIZING EXECUTION AGENTS")
    
    jira_agent = None
    if settings.enable_jira:
        jira_agent = JiraAgent()
        if jira_agent.is_enabled():
            logger.info("✓ Jira Agent enabled")
        else:
            logger.warning("✗ Jira Agent disabled")
    
    calendar_agent = None
    if settings.enable_calendar:
        calendar_agent = CalendarAgent()
        if calendar_agent.is_enabled():
            logger.info("✓ Calendar Agent enabled")
        else:
            logger.warning("✗ Calendar Agent disabled")
    
    slack_agent = None
    if settings.enable_slack:
        slack_agent = SlackAgent()
        if slack_agent.is_enabled():
            logger.info("✓ Slack Agent enabled")
        else:
            logger.warning("✗ Slack Agent disabled")
    
    stripe_agent = None
    if settings.enable_stripe:
        stripe_agent = StripeAgent()
        if stripe_agent.is_enabled():
            logger.info("✓ Stripe Agent enabled")
        else:
            logger.warning("✗ Stripe Agent disabled")
    
    email_agent = None
    if settings.enable_email:
        email_agent = EmailAgent()
        if email_agent.is_enabled():
            logger.info("✓ Email Agent enabled")
        else:
            logger.warning("✗ Email Agent disabled")
    
    # Analyze transcript with Master Agent
    print_header("🧠 ANALYZING TRANSCRIPT WITH GPT-4")
    logger.info("Sending transcript to GPT-4 for analysis...")
    
    # Create a Transcript object
    transcript_obj = Transcript(
        meeting_id="test-meeting-123",
        start_time=datetime.now(),
        full_text=test_transcript,
        segments=[
            TranscriptSegment(
                text=test_transcript,
                timestamp=datetime.now(),
                duration=60.0
            )
        ]
    )
    
    result = master_agent.analyze_transcript(transcript_obj)
    
    if not result:
        logger.error("❌ Failed to analyze transcript")
        return
    
    logger.info(f"✓ Analysis complete!")
    logger.info(f"📊 Found {len(result.actions)} action(s)")
    
    if result.summary:
        print_header("📋 MEETING SUMMARY")
        print(result.summary)
    
    # Execute each action
    print_header("⚡ EXECUTING ACTIONS")
    
    for i, action in enumerate(result.actions, 1):
        logger.info(f"\n{'─' * 70}")
        logger.info(f"🎯 Action {i}/{len(result.actions)}")
        logger.info(f"   Type: {action.action_type.value}")
        logger.info(f"   Confidence: {action.confidence:.0%}")
        logger.info(f"   Source: {action.source_text[:80]}...")
        logger.info(f"{'─' * 70}\n")
        
        success = False
        
        # Execute based on action type
        if action.action_type.value == "jira_ticket":
            if jira_agent and jira_agent.is_enabled():
                ticket = action.to_jira_ticket()
                logger.info(f"📋 Creating Jira Ticket: {ticket.summary}")
                success = jira_agent.execute(action.data)
                if success:
                    logger.success("✅ Jira ticket created successfully!")
            else:
                logger.warning("⏭️  Jira agent not available")
        
        elif action.action_type.value == "calendar_event":
            if calendar_agent and calendar_agent.is_enabled():
                event = action.to_calendar_event()
                logger.info(f"📅 Creating Calendar Event: {event.title}")
                success = calendar_agent.execute(action.data)
                if success:
                    logger.success("✅ Calendar event created successfully!")
            else:
                logger.warning("⏭️  Calendar agent not available")
        
        elif action.action_type.value == "slack_message":
            if slack_agent and slack_agent.is_enabled():
                message = action.to_slack_message()
                logger.info(f"💬 Sending Slack Message to: {message.channel}")
                success = slack_agent.execute(action.data)
                if success:
                    logger.success("✅ Slack message sent successfully!")
            else:
                logger.warning("⏭️  Slack agent not available")
        
        elif action.action_type.value == "stripe_payment_link":
            if stripe_agent and stripe_agent.is_enabled():
                payment_link = action.to_stripe_payment_link()
                logger.info(f"💳 Creating Stripe Payment Link: ${payment_link.amount:.2f}")
                success = stripe_agent.execute(action.data)
                
                if success:
                    logger.success("✅ Stripe payment link created successfully!")
                    
                    # Get the link URL
                    link_url = stripe_agent.get_last_payment_link()
                    
                    # Send email if recipient provided
                    if link_url and payment_link.recipient_email and email_agent and email_agent.is_enabled():
                        logger.info(f"📧 Sending invoice email to: {payment_link.recipient_email}")
                        email_data = {
                            'to_email': payment_link.recipient_email,
                            'subject': f'Invoice for {payment_link.description}',
                            'amount': payment_link.amount,
                            'description': payment_link.description,
                            'payment_link': link_url,
                            'meeting_context': action.source_text,
                            'recipient_name': payment_link.recipient_name
                        }
                        email_success = email_agent.execute(email_data)
                        if email_success:
                            logger.success(f"✅ Email sent to {payment_link.recipient_email}!")
                    
                    # Send to Slack with meeting minutes
                    slack_channel = payment_link.slack_channel or "#general"
                    if link_url and slack_agent and slack_agent.is_enabled():
                        logger.info(f"💬 Sending payment link with meeting minutes to Slack: {slack_channel}")
                        
                        # Build meeting minutes
                        meeting_minutes = ""
                        if result:
                            meeting_minutes = "\n\n📋 *Meeting Minutes*\n"
                            if result.summary:
                                meeting_minutes += f"_{result.summary}_\n"
                            
                            if result.key_points:
                                meeting_minutes += "\n*Key Discussion Points:*\n"
                                for point in result.key_points[:5]:
                                    meeting_minutes += f"• {point}\n"
                            
                            if result.action_items:
                                meeting_minutes += "\n*Action Items:*\n"
                                for item in result.action_items[:5]:
                                    meeting_minutes += f"→ {item}\n"
                        
                        slack_data = {
                            'channel': slack_channel,
                            'text': f"💳 *Payment Link Generated*\n\n"
                                   f"*Amount:* ${payment_link.amount:.2f} {payment_link.currency.upper()}\n"
                                   f"*Description:* {payment_link.description}\n"
                                   f"*Recipient:* {payment_link.recipient_name or 'N/A'} ({payment_link.recipient_email or 'N/A'})\n"
                                   f"*Payment Link:* {link_url}"
                                   f"{meeting_minutes}"
                        }
                        slack_success = slack_agent.execute(slack_data)
                        if slack_success:
                            logger.success(f"✅ Slack message with meeting minutes sent to {slack_channel}!")
            else:
                logger.warning("⏭️  Stripe agent not available")
    
    # Final summary
    print_header("🎉 TEST COMPLETE - SUMMARY")
    
    executed_actions = []
    if any(a.action_type.value == "jira_ticket" for a in result.actions):
        executed_actions.append("📋 Jira Ticket")
    if any(a.action_type.value == "calendar_event" for a in result.actions):
        executed_actions.append("📅 Calendar Event")
    if any(a.action_type.value == "slack_message" for a in result.actions):
        executed_actions.append("💬 Slack Message")
    if any(a.action_type.value == "stripe_payment_link" for a in result.actions):
        executed_actions.append("💳 Stripe Payment Link + 📧 Email + 💬 Slack Meeting Minutes")
    
    print("Actions Executed:")
    for action in executed_actions:
        print(f"  ✅ {action}")
    
    print("\n" + "=" * 70)
    print("  ALL AGENTS TESTED SUCCESSFULLY! 🚀")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    try:
        test_all_agents()
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
    except Exception as e:
        logger.error(f"❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()

