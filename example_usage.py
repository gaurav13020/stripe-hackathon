#!/usr/bin/env python3
"""
Example usage of the Meeting Assistant components
Demonstrates how to use individual components programmatically
"""

from datetime import datetime, timedelta
from src.models import (
    JiraTicket, 
    CalendarEvent, 
    SlackMessage, 
    Priority,
    TranscriptSegment,
    Transcript
)


def example_jira_ticket():
    """Example of creating a Jira ticket programmatically"""
    print("\n=== Jira Ticket Example ===")
    
    ticket = JiraTicket(
        summary="Fix authentication bug in login flow",
        description="Users are unable to log in with OAuth. Error: 'Invalid token'. "
                   "Occurs on Safari and Chrome. Needs immediate attention.",
        priority=Priority.HIGH,
        labels=["bug", "authentication", "urgent"],
        issue_type="Bug"
    )
    
    print(f"Summary: {ticket.summary}")
    print(f"Priority: {ticket.priority.value}")
    print(f"Labels: {', '.join(ticket.labels)}")
    
    # To actually create it:
    # from src.agents import JiraAgent
    # agent = JiraAgent()
    # agent.execute(ticket.dict())


def example_calendar_event():
    """Example of creating a calendar event programmatically"""
    print("\n=== Calendar Event Example ===")
    
    now = datetime.now()
    event = CalendarEvent(
        title="Team Standup - Authentication Discussion",
        description="Discuss the OAuth login bug and plan fixes",
        start_time=now + timedelta(days=1, hours=9),  # Tomorrow at 9 AM
        end_time=now + timedelta(days=1, hours=9, minutes=30),  # 30 min meeting
        attendees=[
            "alice@company.com",
            "bob@company.com"
        ],
        location="Google Meet",
        reminders=[15, 5]  # 15 and 5 minutes before
    )
    
    print(f"Title: {event.title}")
    print(f"When: {event.start_time.strftime('%Y-%m-%d %H:%M')}")
    print(f"Duration: {(event.end_time - event.start_time).total_seconds() / 60} minutes")
    print(f"Attendees: {', '.join(event.attendees)}")
    
    # To actually create it:
    # from src.agents import CalendarAgent
    # agent = CalendarAgent()
    # agent.execute(event.dict())


def example_slack_message():
    """Example of sending a Slack message programmatically"""
    print("\n=== Slack Message Example ===")
    
    message = SlackMessage(
        channel="#engineering",
        text="🚨 *Critical Bug Alert*\n\n"
             "We've identified an OAuth authentication bug affecting Safari and Chrome users.\n\n"
             "*Priority:* High\n"
             "*Ticket:* PROJ-123\n"
             "*Meeting:* Tomorrow 9 AM to discuss fixes"
    )
    
    print(f"Channel: {message.channel}")
    print(f"Message:\n{message.text}")
    
    # To actually send it:
    # from src.agents import SlackAgent
    # agent = SlackAgent()
    # agent.execute(message.dict())


def example_transcript_analysis():
    """Example of analyzing a transcript programmatically"""
    print("\n=== Transcript Analysis Example ===")
    
    # Create a sample transcript
    segments = [
        TranscriptSegment(
            text="We need to create a high priority ticket for the login bug we discussed.",
            timestamp=datetime.now(),
            duration=3.5
        ),
        TranscriptSegment(
            text="Let's schedule a follow-up meeting for tomorrow at 2 PM with the engineering team.",
            timestamp=datetime.now(),
            duration=4.0
        ),
        TranscriptSegment(
            text="Can someone post an update in the engineering Slack channel about this?",
            timestamp=datetime.now(),
            duration=3.0
        )
    ]
    
    transcript = Transcript(
        segments=segments,
        full_text=" ".join(s.text for s in segments),
        meeting_id="example-123",
        start_time=datetime.now()
    )
    
    print(f"Transcript: {transcript.full_text[:100]}...")
    print(f"Segments: {len(transcript.segments)}")
    
    # To actually analyze it:
    # from src.agents import MasterAgent
    # master = MasterAgent()
    # analysis = master.analyze_transcript(transcript)
    # print(f"Found {len(analysis.actions)} actions")


def example_audio_capture():
    """Example of capturing audio programmatically"""
    print("\n=== Audio Capture Example ===")
    
    from src.audio import AudioCapture
    import time
    
    def on_audio_chunk(audio_file):
        print(f"Received audio chunk: {audio_file}")
        # Process the audio file here
    
    # Create audio capture with 10-second chunks
    capture = AudioCapture(
        sample_rate=16000,
        chunk_duration=10,
        callback=on_audio_chunk
    )
    
    print("Available audio devices:")
    AudioCapture.list_devices()
    
    # To actually capture:
    # capture.start()
    # time.sleep(30)  # Record for 30 seconds
    # capture.stop()


def example_full_workflow():
    """Example of a complete workflow"""
    print("\n=== Complete Workflow Example ===")
    print("""
    1. Start recording:
       capture = AudioCapture(callback=on_audio_chunk)
       capture.start()
    
    2. Audio chunks are transcribed automatically:
       segment = whisper.transcribe_audio_file(audio_file)
    
    3. Build complete transcript:
       transcript = whisper.build_transcript(segments, meeting_id)
    
    4. Analyze with AI:
       analysis = master_agent.analyze_transcript(transcript)
    
    5. Execute actions:
       for action in analysis.actions:
           if action.action_type == ActionType.JIRA_TICKET:
               jira_agent.execute(action.data)
           elif action.action_type == ActionType.CALENDAR_EVENT:
               calendar_agent.execute(action.data)
           elif action.action_type == ActionType.SLACK_MESSAGE:
               slack_agent.execute(action.data)
    """)


def main():
    """Run all examples"""
    print("=" * 70)
    print("Meeting Assistant - Usage Examples")
    print("=" * 70)
    
    example_jira_ticket()
    example_calendar_event()
    example_slack_message()
    example_transcript_analysis()
    example_audio_capture()
    example_full_workflow()
    
    print("\n" + "=" * 70)
    print("For actual usage, see: python -m src.main")
    print("=" * 70)


if __name__ == "__main__":
    main()

