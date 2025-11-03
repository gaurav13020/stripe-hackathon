from openai import OpenAI
from loguru import logger
from typing import List, Optional
import json
import hashlib
from functools import lru_cache
from ..models import Transcript, AnalysisResult, Action, ActionType
from ..config import get_settings


class MasterAgent:
    """
    Master agent that analyzes transcripts and determines what actions to take
    Uses GPT-4 to intelligently extract action items from meeting transcripts
    
    Optimizations:
    - Cached OpenAI client instance
    - Response caching for similar transcripts
    - Configurable timeout and retry logic
    """
    
    _client_instance: Optional[OpenAI] = None
    _analysis_cache = {}
    _cache_max_size = 100
    
    def __init__(self):
        settings = get_settings()
        # Use cached client instance
        if MasterAgent._client_instance is None:
            MasterAgent._client_instance = OpenAI(
                api_key=settings.openai_api_key,
                timeout=settings.api_timeout,
                max_retries=settings.max_retries
            )
        self.client = MasterAgent._client_instance
        self.model = "gpt-4-turbo-preview"
        self.settings = settings
        logger.info("MasterAgent initialized with optimizations")
    
    def analyze_transcript(self, transcript: Transcript) -> AnalysisResult:
        """
        Analyze a transcript and extract actionable items
        
        Args:
            transcript: The meeting transcript to analyze
        
        Returns:
            AnalysisResult containing all extracted actions
        """
        try:
            logger.info("Analyzing transcript with MasterAgent")
            
            # Check cache first (use hash of transcript text as key)
            cache_key = self._get_cache_key(transcript.full_text)
            if cache_key in MasterAgent._analysis_cache:
                logger.info("Using cached analysis result")
                return MasterAgent._analysis_cache[cache_key]
            
            # Build the prompt for GPT-4
            prompt = self._build_analysis_prompt(transcript.full_text)
            
            # Call GPT-4 to analyze the transcript
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": self._get_system_prompt()
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            # Parse the response
            result_text = response.choices[0].message.content
            result_data = json.loads(result_text)
            
            # Convert to AnalysisResult
            analysis = self._parse_analysis_result(result_data, transcript.full_text)
            
            # Cache the result
            self._cache_analysis(cache_key, analysis)
            
            logger.info(
                f"Analysis complete: {len(analysis.actions)} actions identified"
            )
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error analyzing transcript: {e}")
            # Return empty result on error
            return AnalysisResult(
                actions=[],
                summary="Error analyzing transcript",
                key_points=[],
                action_items=[]
            )
    
    def _get_cache_key(self, text: str) -> str:
        """Generate a cache key from transcript text"""
        return hashlib.md5(text.encode()).hexdigest()
    
    def _cache_analysis(self, key: str, analysis: AnalysisResult):
        """Cache analysis result with LRU eviction"""
        if len(MasterAgent._analysis_cache) >= MasterAgent._cache_max_size:
            # Remove oldest entry (simple FIFO, not true LRU but efficient)
            oldest_key = next(iter(MasterAgent._analysis_cache))
            del MasterAgent._analysis_cache[oldest_key]
        MasterAgent._analysis_cache[key] = analysis
    
    def _get_system_prompt(self) -> str:
        """Get the system prompt for the AI"""
        return """You are an intelligent meeting assistant that analyzes meeting transcripts and extracts actionable items.

CRITICAL RULES:
1. Create SEPARATE tickets for EACH bug/task mentioned - if 3 bugs are discussed, create 3 individual tickets
2. Include DETAILED descriptions in each ticket with all context from the transcript
3. Extract and assign tickets when an assignee name is mentioned
4. Be specific - each ticket should be independently actionable

Your job is to identify:
1. Tasks/Bugs that should become Jira tickets (create one ticket per task/bug)
2. Events that should be added to Google Calendar
3. Important messages that should be shared on Slack
4. Payment requests or invoices that should generate Stripe payment links

For JIRA TICKETS, extract:
- Summary: Clear, concise title
- Description: DETAILED description with full context from transcript
- Priority: Critical/High/Medium/Low based on urgency mentioned
- Assignee: Extract name if mentioned (e.g., "assign to John", "John should handle this")
- Issue Type: Bug, Task, Story, etc.
- Labels: Extract relevant tags mentioned

For STRIPE PAYMENT LINKS, extract:
- Amount: Dollar amount for the payment/invoice
- Description: What the payment is for
- Recipient Name: Name of the person/company to be billed (if mentioned)
- Recipient Email: Email address (IMPORTANT: extract ANY email mentioned like john@example.com, billing@company.com)
- Slack Channel: Channel to send the link to (if mentioned, otherwise use default)
- Currency: Currency code (default: usd)

IMPORTANT FOR EMAILS:
- Look for any email format: name@domain.com
- Common patterns: "send to john@company.com", "email it to billing@acme.com", "invoice billing@example.com"
- If email is mentioned, ALWAYS include it in recipient_email field

For CALENDAR EVENTS, extract:
- Title: Name of the meeting/event
- Description: Purpose and agenda
- Start Time: Format as YYYY-MM-DDTHH:MM:SS in Pacific Time (PST/PDT)
  * "Monday at 2pm" → next Monday at 14:00:00
  * "Tomorrow 10am" → tomorrow at 10:00:00
  * "Next Tuesday 3pm" → next Tuesday at 15:00:00
- End Time: Usually 1 hour after start, or specified duration
- Location: Virtual/physical location if mentioned
- Attendees: Email addresses of attendees if mentioned
IMPORTANT: Current date is November 1, 2025 (Saturday). Use Pacific timezone for all times.

For each action item, extract:
- The type of action (jira_ticket, calendar_event, or slack_message)
- All relevant details (title, description, dates, attendees, etc.)
- The source text from the transcript
- A confidence score (0.0-1.0) indicating how certain you are

Also provide:
- A brief summary of the meeting
- Key discussion points
- List of action items

Return your analysis as a JSON object with this structure:
{
  "summary": "Brief meeting summary",
  "key_points": ["point 1", "point 2"],
  "action_items": ["action 1", "action 2"],
  "actions": [
    {
      "action_type": "jira_ticket",
      "confidence": 0.9,
      "source_text": "exact quote from transcript about this specific bug",
      "data": {
        "summary": "Fix login authentication bug",
        "description": "Users are unable to log in using OAuth on Safari browser. The authentication flow fails with 'Invalid token' error. This is blocking multiple customers from accessing the platform. Reported by QA team during testing.",
        "priority": "High",
        "assignee": "John",
        "issue_type": "Bug",
        "labels": ["authentication", "urgent", "safari"]
      }
    },
    {
      "action_type": "jira_ticket",
      "confidence": 0.85,
      "source_text": "exact quote from transcript about this specific bug",
      "data": {
        "summary": "Database connection timeout issue",
        "description": "Database queries are timing out after 30 seconds under load. This affects the user dashboard and reporting features. Need to optimize queries and add connection pooling.",
        "priority": "Medium",
        "assignee": "Sarah",
        "issue_type": "Bug",
        "labels": ["database", "performance"]
      }
    },
    {
      "action_type": "calendar_event",
      "confidence": 0.85,
      "source_text": "schedule a follow-up meeting for Monday at 2pm",
      "data": {
        "title": "Follow-up Meeting",
        "description": "Discussion of project status and next steps",
        "start_time": "2025-11-04T14:00:00",
        "end_time": "2025-11-04T15:00:00",
        "attendees": ["email1@example.com"],
        "location": "Conference Room A or Zoom"
      }
    },
    {
      "action_type": "slack_message",
      "confidence": 0.8,
      "source_text": "exact quote from transcript",
      "data": {
        "channel": "#engineering",
        "text": "Message to post"
      }
    },
    {
      "action_type": "stripe_payment_link",
      "confidence": 0.9,
      "source_text": "exact quote from transcript about payment/invoice",
      "data": {
        "amount": 5000.00,
        "description": "Q4 Consulting Services - 100 hours @ $50/hr",
        "recipient_name": "Acme Corp",
        "recipient_email": "billing@acmecorp.com",
        "slack_channel": "#sales",
        "currency": "usd",
        "metadata": {
          "meeting_context": "Q4 planning meeting",
          "project": "Website Redesign"
        }
      }
    }
  ]
}

IMPORTANT REMINDERS:
- If 3 bugs are mentioned, create 3 SEPARATE ticket actions (not 1 combined ticket)
- Each ticket must have a DETAILED description with context
- Extract assignee names when mentioned (look for "assign to X", "X should handle", "X will work on")
- Include all relevant details from the conversation in the description
- For payment links, look for phrases like: "send invoice", "send them a payment link", "bill them", "charge", "invoice for", "email invoice to"
- Extract payment amounts carefully (e.g., "$5000", "five thousand dollars", "50 hours at $100/hr")
- ALWAYS extract email addresses if mentioned (john@company.com, billing@example.com, etc.)
- Be conservative - only extract clear, actionable items
- When in doubt about details, don't create an action"""
    
    def _build_analysis_prompt(self, transcript_text: str) -> str:
        """Build the user prompt with the transcript"""
        return f"""Analyze this meeting transcript and extract all actionable items:

TRANSCRIPT:
{transcript_text}

Please provide your analysis in JSON format as specified."""
    
    def _parse_analysis_result(
        self,
        result_data: dict,
        transcript_text: str
    ) -> AnalysisResult:
        """Parse the JSON response into an AnalysisResult object"""
        actions = []
        
        for action_data in result_data.get("actions", []):
            try:
                action = Action(
                    action_type=ActionType(action_data["action_type"]),
                    data=action_data["data"],
                    confidence=action_data.get("confidence", 0.5),
                    source_text=action_data.get("source_text", "")
                )
                actions.append(action)
            except Exception as e:
                logger.warning(f"Error parsing action: {e}")
                continue
        
        return AnalysisResult(
            actions=actions,
            summary=result_data.get("summary", ""),
            key_points=result_data.get("key_points", []),
            action_items=result_data.get("action_items", [])
        )

