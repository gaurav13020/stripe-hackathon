from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from loguru import logger
from typing import Dict, Any, Optional
from pathlib import Path
from datetime import datetime
from .base_agent import BaseAgent
from ..models import CalendarEvent
from ..config import get_settings

# Scopes required for Google Calendar API
SCOPES = ['https://www.googleapis.com/auth/calendar']


class CalendarAgent(BaseAgent):
    """Agent for creating Google Calendar events"""
    
    def __init__(self):
        super().__init__("CalendarAgent")
        settings = get_settings()
        
        self.calendar_id = settings.google_calendar_id
        self.credentials_file = settings.google_calendar_credentials_file
        self.token_file = settings.google_calendar_token_file
        self.service = None
        
        # Initialize Google Calendar service
        self._initialize_service()
    
    def _initialize_service(self):
        """Initialize the Google Calendar API service"""
        try:
            creds = None
            
            # Check if token file exists
            if Path(self.token_file).exists():
                creds = Credentials.from_authorized_user_file(
                    self.token_file,
                    SCOPES
                )
            
            # If credentials are invalid or don't exist, authenticate
            if not creds or not creds.valid:
                if creds and creds.expired and creds.refresh_token:
                    creds.refresh(Request())
                elif Path(self.credentials_file).exists():
                    flow = InstalledAppFlow.from_client_secrets_file(
                        self.credentials_file,
                        SCOPES
                    )
                    creds = flow.run_local_server(port=0)
                else:
                    logger.warning(
                        f"Google Calendar credentials file not found: "
                        f"{self.credentials_file}"
                    )
                    self.disable()
                    return
                
                # Save credentials for next run
                with open(self.token_file, 'w') as token:
                    token.write(creds.to_json())
            
            # Build the service
            self.service = build('calendar', 'v3', credentials=creds)
            logger.info("Google Calendar service initialized successfully")
            
        except Exception as e:
            logger.error(f"Failed to initialize Google Calendar service: {e}")
            self.disable()
    
    def execute(self, data: Dict[str, Any]) -> bool:
        """
        Create a Google Calendar event
        
        Args:
            data: Dictionary containing event data
        
        Returns:
            True if event created successfully, False otherwise
        """
        if not self.is_enabled() or not self.service:
            logger.warning("Calendar agent is disabled or not configured")
            return False
        
        try:
            # Convert data to CalendarEvent model
            event = CalendarEvent(**data)
            
            logger.info(f"Creating calendar event: {event.title}")
            
            # Prepare event body
            event_body = {
                'summary': event.title,
                'start': {
                    'dateTime': event.start_time.isoformat(),
                    'timeZone': 'America/Los_Angeles',
                },
                'end': {
                    'dateTime': event.end_time.isoformat(),
                    'timeZone': 'America/Los_Angeles',
                },
            }
            
            # Add description if provided
            if event.description:
                event_body['description'] = event.description
            
            # Add location if provided
            if event.location:
                event_body['location'] = event.location
            
            # Add attendees if provided
            if event.attendees:
                event_body['attendees'] = [
                    {'email': email} for email in event.attendees
                ]
            
            # Add reminders
            if event.reminders:
                event_body['reminders'] = {
                    'useDefault': False,
                    'overrides': [
                        {'method': 'popup', 'minutes': minutes}
                        for minutes in event.reminders
                    ],
                }
            
            # Create the event
            created_event = self.service.events().insert(
                calendarId=self.calendar_id,
                body=event_body
            ).execute()
            
            logger.info(
                f"Successfully created calendar event: {event.title} "
                f"(ID: {created_event.get('id')})"
            )
            
            return True
            
        except HttpError as e:
            logger.error(f"Google Calendar API error: {e}")
            return False
        except Exception as e:
            logger.error(f"Error creating calendar event: {e}")
            return False
    
    def test_connection(self) -> bool:
        """Test the Google Calendar connection"""
        if not self.service:
            return False
        
        try:
            # Try to get calendar info
            calendar = self.service.calendars().get(
                calendarId=self.calendar_id
            ).execute()
            logger.info(f"Connected to calendar: {calendar.get('summary')}")
            return True
        except Exception as e:
            logger.error(f"Calendar connection test failed: {e}")
            return False
    
    def list_upcoming_events(self, max_results: int = 10) -> list:
        """List upcoming events from the calendar"""
        if not self.service:
            return []
        
        try:
            now = datetime.utcnow().isoformat() + 'Z'
            events_result = self.service.events().list(
                calendarId=self.calendar_id,
                timeMin=now,
                maxResults=max_results,
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            return events
            
        except Exception as e:
            logger.error(f"Error listing events: {e}")
            return []

