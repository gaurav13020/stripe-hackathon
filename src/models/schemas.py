from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum


class ActionType(str, Enum):
    """Types of actions that can be extracted from transcripts"""
    JIRA_TICKET = "jira_ticket"
    CALENDAR_EVENT = "calendar_event"
    SLACK_MESSAGE = "slack_message"
    STRIPE_PAYMENT_LINK = "stripe_payment_link"


class Priority(str, Enum):
    """Priority levels"""
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class TranscriptSegment(BaseModel):
    """A segment of transcribed audio"""
    text: str
    timestamp: datetime
    duration: float = 0.0


class Transcript(BaseModel):
    """Complete meeting transcript"""
    segments: List[TranscriptSegment] = []
    full_text: str = ""
    meeting_id: str
    start_time: datetime
    end_time: Optional[datetime] = None


class JiraTicket(BaseModel):
    """Jira ticket to be created"""
    summary: str
    description: str
    priority: Priority = Priority.MEDIUM
    assignee: Optional[str] = None
    labels: List[str] = []
    issue_type: str = "Task"
    epic_link: Optional[str] = None


class CalendarEvent(BaseModel):
    """Google Calendar event to be created"""
    title: str
    description: Optional[str] = None
    start_time: datetime
    end_time: datetime
    attendees: List[str] = []
    location: Optional[str] = None
    reminders: List[int] = [10]  # minutes before


class SlackMessage(BaseModel):
    """Slack message to be sent"""
    channel: str
    text: str
    thread_ts: Optional[str] = None
    blocks: Optional[List[Dict[str, Any]]] = None


class StripePaymentLink(BaseModel):
    """Stripe payment link to be created"""
    amount: float  # Amount in dollars
    currency: str = "usd"
    description: str
    recipient_email: Optional[str] = None
    recipient_name: Optional[str] = None
    slack_channel: Optional[str] = None  # Channel to send the link to
    metadata: Dict[str, str] = {}


class Action(BaseModel):
    """An action extracted from the transcript"""
    action_type: ActionType
    data: Dict[str, Any]
    confidence: float = Field(ge=0.0, le=1.0)
    source_text: str  # The part of transcript that led to this action
    
    def to_jira_ticket(self) -> JiraTicket:
        """Convert to JiraTicket"""
        return JiraTicket(**self.data)
    
    def to_calendar_event(self) -> CalendarEvent:
        """Convert to CalendarEvent"""
        return CalendarEvent(**self.data)
    
    def to_slack_message(self) -> SlackMessage:
        """Convert to SlackMessage"""
        return SlackMessage(**self.data)
    
    def to_stripe_payment_link(self) -> 'StripePaymentLink':
        """Convert to StripePaymentLink"""
        return StripePaymentLink(**self.data)


class AnalysisResult(BaseModel):
    """Result of transcript analysis"""
    actions: List[Action]
    summary: str
    key_points: List[str] = []
    action_items: List[str] = []

