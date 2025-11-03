#!/usr/bin/env python3
"""
Meeting Assistant - Voice to Action System
Captures audio, transcribes with OpenAI Whisper, and creates actionable items
"""

import sys
import signal
import time
from pathlib import Path
from datetime import datetime
from typing import List, Optional
from loguru import logger
import uuid

from .config import get_settings
from .audio import AudioCapture, AudioProcessor
from .transcription import WhisperTranscriptionService
from .agents import MasterAgent, JiraAgent, CalendarAgent, SlackAgent, StripeAgent, EmailAgent
from .models import TranscriptSegment, Transcript, ActionType


class MeetingAssistant:
    """Main orchestrator for the meeting assistant system"""
    
    def __init__(self):
        # Load settings
        self.settings = get_settings()
        
        # Configure logging
        logger.remove()  # Remove default handler
        logger.add(
            sys.stderr,
            level=self.settings.log_level,
            format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>"
        )
        logger.add(
            "logs/meeting_assistant_{time}.log",
            rotation="100 MB",
            retention="10 days",
            level="DEBUG"
        )
        
        logger.info("=" * 60)
        logger.info("Meeting Assistant Starting")
        logger.info("=" * 60)
        
        # Initialize components
        self.transcript_segments: List[TranscriptSegment] = []
        self.meeting_id = str(uuid.uuid4())
        self.is_running = False
        
        # Initialize services
        self._initialize_services()
    
    def _initialize_services(self):
        """Initialize all services and agents"""
        logger.info("Initializing services...")
        
        # Audio capture
        self.audio_capture = AudioCapture(
            sample_rate=self.settings.recording_sample_rate,
            chunk_duration=self.settings.audio_chunk_duration,
            callback=self._on_audio_chunk
        )
        
        # Transcription service
        self.transcription_service = WhisperTranscriptionService()
        
        # Audio processor
        self.audio_processor = AudioProcessor()
        
        # Master agent
        self.master_agent = MasterAgent()
        
        # Initialize agents based on settings
        self.jira_agent = None
        if self.settings.enable_jira:
            self.jira_agent = JiraAgent()
            if self.jira_agent.is_enabled():
                logger.info("✓ Jira agent enabled")
            else:
                logger.warning("✗ Jira agent disabled (check configuration)")
        
        self.calendar_agent = None
        if self.settings.enable_calendar:
            self.calendar_agent = CalendarAgent()
            if self.calendar_agent.is_enabled():
                logger.info("✓ Calendar agent enabled")
            else:
                logger.warning("✗ Calendar agent disabled (check configuration)")
        
        self.slack_agent = None
        if self.settings.enable_slack:
            self.slack_agent = SlackAgent()
            if self.slack_agent.is_enabled():
                logger.info("✓ Slack agent enabled")
            else:
                logger.warning("✗ Slack agent disabled (check configuration)")
        
        self.stripe_agent = None
        if self.settings.enable_stripe:
            self.stripe_agent = StripeAgent()
            if self.stripe_agent.is_enabled():
                logger.info("✓ Stripe agent enabled")
            else:
                logger.warning("✗ Stripe agent disabled (check configuration)")
        
        self.email_agent = None
        if self.settings.enable_email:
            self.email_agent = EmailAgent()
            if self.email_agent.is_enabled():
                logger.info("✓ Email agent enabled")
            else:
                logger.warning("✗ Email agent disabled (check configuration)")
        
        logger.info("All services initialized")
    
    def _on_audio_chunk(self, audio_file_path: str):
        """
        Callback when a new audio chunk is captured
        
        Args:
            audio_file_path: Path to the temporary audio file
        """
        try:
            logger.info(f"Processing audio chunk: {audio_file_path}")
            
            # Validate audio file
            if not self.audio_processor.validate_audio_file(audio_file_path):
                logger.error("Invalid audio file")
                return
            
            # Transcribe the audio
            segment = self.transcription_service.transcribe_audio_file(
                audio_file_path
            )
            
            if segment:
                self.transcript_segments.append(segment)
                logger.info(f"Transcribed: {segment.text[:100]}...")
            else:
                logger.warning("No transcription returned")
            
            # Clean up audio file
            self.audio_processor.cleanup_audio_file(audio_file_path)
            
        except Exception as e:
            logger.error(f"Error processing audio chunk: {e}")
    
    def start_recording(self):
        """Start recording and transcribing"""
        if self.is_running:
            logger.warning("Already recording")
            return
        
        logger.info("Starting meeting recording...")
        logger.info(f"Meeting ID: {self.meeting_id}")
        
        self.is_running = True
        self.transcript_segments = []
        self.audio_capture.start()
        
        logger.info("Recording started. Press Ctrl+C to stop.")
    
    def stop_recording(self):
        """Stop recording and process transcript"""
        if not self.is_running:
            return
        
        logger.info("Stopping recording...")
        self.audio_capture.stop()
        self.is_running = False
        
        # Give it a moment to finish processing
        time.sleep(2)
        
        logger.info("Recording stopped")
    
    def process_transcript(self):
        """Process the complete transcript and execute actions"""
        if not self.transcript_segments:
            logger.warning("No transcript segments to process")
            return
        
        logger.info("=" * 60)
        logger.info("Processing Transcript")
        logger.info("=" * 60)
        
        # Build complete transcript
        transcript = self.transcription_service.build_transcript(
            self.transcript_segments,
            self.meeting_id
        )
        
        logger.info(f"Complete transcript ({len(transcript.full_text)} chars):")
        logger.info("-" * 60)
        logger.info(transcript.full_text)
        logger.info("-" * 60)
        
        # Analyze with master agent
        logger.info("Analyzing transcript with AI...")
        analysis = self.master_agent.analyze_transcript(transcript)
        
        # Display results
        logger.info("=" * 60)
        logger.info("Analysis Results")
        logger.info("=" * 60)
        logger.info(f"\nSummary: {analysis.summary}\n")
        
        if analysis.key_points:
            logger.info("Key Points:")
            for point in analysis.key_points:
                logger.info(f"  • {point}")
        
        if analysis.action_items:
            logger.info("\nAction Items:")
            for item in analysis.action_items:
                logger.info(f"  → {item}")
        
        logger.info(f"\nFound {len(analysis.actions)} actionable items")
        
        # Execute actions
        if analysis.actions:
            logger.info("=" * 60)
            logger.info("Executing Actions")
            logger.info("=" * 60)
            self._execute_actions(analysis.actions, analysis)
    
    def _execute_actions(self, actions, analysis=None):
        """Execute all actions identified by the master agent"""
        for i, action in enumerate(actions, 1):
            logger.info(f"\nAction {i}/{len(actions)}:")
            logger.info(f"  Type: {action.action_type.value}")
            logger.info(f"  Confidence: {action.confidence:.2f}")
            logger.info(f"  Source: {action.source_text[:80]}...")
            
            success = False
            
            try:
                if action.action_type == ActionType.JIRA_TICKET:
                    if self.jira_agent and self.jira_agent.is_enabled():
                        ticket = action.to_jira_ticket()
                        logger.info(f"  Creating Jira ticket: {ticket.summary}")
                        success = self.jira_agent.execute(action.data)
                    else:
                        logger.warning("  Jira agent not available")
                
                elif action.action_type == ActionType.CALENDAR_EVENT:
                    if self.calendar_agent and self.calendar_agent.is_enabled():
                        event = action.to_calendar_event()
                        logger.info(f"  Creating calendar event: {event.title}")
                        success = self.calendar_agent.execute(action.data)
                    else:
                        logger.warning("  Calendar agent not available")
                
                elif action.action_type == ActionType.SLACK_MESSAGE:
                    if self.slack_agent and self.slack_agent.is_enabled():
                        message = action.to_slack_message()
                        # Use default channel if not specified
                        if not message.channel or message.channel == "#general":
                            message.channel = self.settings.slack_default_channel
                            action.data['channel'] = self.settings.slack_default_channel
                        logger.info(f"  Sending Slack message to: {message.channel}")
                        success = self.slack_agent.execute(action.data)
                    else:
                        logger.warning("  Slack agent not available")
                
                elif action.action_type == ActionType.STRIPE_PAYMENT_LINK:
                    if self.stripe_agent and self.stripe_agent.is_enabled():
                        payment_link = action.to_stripe_payment_link()
                        logger.info(f"  Creating Stripe payment link: ${payment_link.amount:.2f}")
                        success = self.stripe_agent.execute(action.data)
                        
                        if success:
                            link_url = self.stripe_agent.get_last_payment_link()
                            
                            # Use default email if not provided
                            recipient_email = payment_link.recipient_email or self.settings.default_recipient_email
                            
                            # Send via email (using default if not specified)
                            if link_url and recipient_email and self.email_agent and self.email_agent.is_enabled():
                                # Create personalized meeting context from the action source
                                meeting_context = action.source_text if len(action.source_text) > 20 else None
                                
                                email_data = {
                                    'to_email': recipient_email,
                                    'subject': f'Invoice for {payment_link.description}',
                                    'amount': payment_link.amount,
                                    'description': payment_link.description,
                                    'payment_link': link_url,
                                    'meeting_context': meeting_context,
                                    'recipient_name': payment_link.recipient_name
                                }
                                logger.info(f"  📧 Sending personalized invoice to email: {recipient_email}")
                                email_success = self.email_agent.execute(email_data)
                                if email_success:
                                    logger.info(f"  ✓ Email sent successfully to {recipient_email}")
                            
                            # Use default Slack channel if not specified
                            slack_channel = payment_link.slack_channel or self.settings.slack_default_channel
                            
                            # Send to Slack with meeting minutes (using default if not specified)
                            if link_url and slack_channel and self.slack_agent and self.slack_agent.is_enabled():
                                # Build meeting minutes section
                                meeting_minutes = ""
                                if analysis:
                                    meeting_minutes = "\n\n📋 *Meeting Minutes*\n"
                                    if analysis.summary:
                                        meeting_minutes += f"_{analysis.summary}_\n"
                                    
                                    if analysis.key_points:
                                        meeting_minutes += "\n*Key Discussion Points:*\n"
                                        for point in analysis.key_points[:5]:  # Limit to 5 points
                                            meeting_minutes += f"• {point}\n"
                                    
                                    if analysis.action_items:
                                        meeting_minutes += "\n*Action Items:*\n"
                                        for item in analysis.action_items[:5]:  # Limit to 5 items
                                            meeting_minutes += f"→ {item}\n"
                                
                                slack_message = {
                                    'channel': slack_channel,
                                    'text': f"💳 *Payment Link Generated*\n\n"
                                           f"*Amount:* ${payment_link.amount:.2f} {payment_link.currency.upper()}\n"
                                           f"*Description:* {payment_link.description}\n"
                                           f"{f'*Recipient:* {payment_link.recipient_name} ({recipient_email or payment_link.recipient_email})' if payment_link.recipient_name else ''}\n"
                                           f"*Payment Link:* {link_url}"
                                           f"{meeting_minutes}"
                                }
                                logger.info(f"  Sending payment link with meeting minutes to Slack: {slack_channel}")
                                self.slack_agent.execute(slack_message)
                    else:
                        logger.warning("  Stripe agent not available")
                
                if success:
                    logger.info("  ✓ Action completed successfully")
                else:
                    logger.warning("  ✗ Action failed")
                    
            except Exception as e:
                logger.error(f"  Error executing action: {e}")
    
    def run_interactive(self):
        """Run in interactive mode"""
        # Setup signal handler for graceful shutdown
        def signal_handler(sig, frame):
            logger.info("\nReceived interrupt signal")
            self.stop_recording()
            self.process_transcript()
            logger.info("Goodbye!")
            sys.exit(0)
        
        signal.signal(signal.SIGINT, signal_handler)
        
        # Start recording
        self.start_recording()
        
        # Keep running until interrupted
        try:
            while self.is_running:
                time.sleep(1)
        except KeyboardInterrupt:
            signal_handler(None, None)


def main():
    """Main entry point"""
    try:
        # Check if .env file exists
        if not Path(".env").exists():
            logger.error(
                "No .env file found! Please create one from .env.example "
                "and add your API keys."
            )
            sys.exit(1)
        
        # Create logs directory
        Path("logs").mkdir(exist_ok=True)
        
        # Initialize and run assistant
        assistant = MeetingAssistant()
        assistant.run_interactive()
        
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

