from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from loguru import logger
from typing import Dict, Any, Optional
from .base_agent import BaseAgent
from ..models import SlackMessage
from ..config import get_settings


class SlackAgent(BaseAgent):
    """Agent for sending Slack messages"""
    
    def __init__(self):
        super().__init__("SlackAgent")
        settings = get_settings()
        
        self.client: Optional[WebClient] = None
        self.default_channel = settings.slack_default_channel
        
        # Initialize Slack client if token is available
        if settings.slack_bot_token:
            try:
                self.client = WebClient(token=settings.slack_bot_token)
                logger.info("Slack client initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize Slack client: {e}")
                self.disable()
        else:
            logger.warning("Slack bot token not configured, agent disabled")
            self.disable()
    
    def execute(self, data: Dict[str, Any]) -> bool:
        """
        Send a Slack message
        
        Args:
            data: Dictionary containing message data
        
        Returns:
            True if message sent successfully, False otherwise
        """
        if not self.is_enabled() or not self.client:
            logger.warning("Slack agent is disabled or not configured")
            return False
        
        try:
            # Convert data to SlackMessage model
            message = SlackMessage(**data)
            
            # Use default channel if not specified
            channel = message.channel or self.default_channel
            
            logger.info(f"Sending Slack message to {channel}")
            
            # Prepare message parameters
            params = {
                'channel': channel,
                'text': message.text,
            }
            
            # Add thread_ts if replying to a thread
            if message.thread_ts:
                params['thread_ts'] = message.thread_ts
            
            # Add blocks if provided for rich formatting
            if message.blocks:
                params['blocks'] = message.blocks
            
            # Send the message
            response = self.client.chat_postMessage(**params)
            
            if response['ok']:
                logger.info(
                    f"Successfully sent Slack message to {channel} "
                    f"(ts: {response['ts']})"
                )
                return True
            else:
                logger.error(f"Slack API returned not ok: {response}")
                return False
            
        except SlackApiError as e:
            logger.error(f"Slack API error: {e.response['error']}")
            return False
        except Exception as e:
            logger.error(f"Error sending Slack message: {e}")
            return False
    
    def test_connection(self) -> bool:
        """Test the Slack connection"""
        if not self.client:
            return False
        
        try:
            # Test authentication
            response = self.client.auth_test()
            if response['ok']:
                logger.info(
                    f"Connected to Slack as: {response['user']} "
                    f"in team: {response['team']}"
                )
                return True
            return False
        except Exception as e:
            logger.error(f"Slack connection test failed: {e}")
            return False
    
    def list_channels(self) -> list:
        """List available channels"""
        if not self.client:
            return []
        
        try:
            response = self.client.conversations_list(
                types="public_channel,private_channel"
            )
            
            if response['ok']:
                channels = [
                    {'id': ch['id'], 'name': ch['name']}
                    for ch in response['channels']
                ]
                return channels
            return []
            
        except Exception as e:
            logger.error(f"Error listing channels: {e}")
            return []
    
    def send_formatted_message(
        self,
        channel: str,
        title: str,
        text: str,
        color: str = "good"
    ) -> bool:
        """
        Send a formatted message with attachments
        
        Args:
            channel: Channel to send to
            title: Message title
            text: Message body
            color: Color of the message sidebar (good, warning, danger)
        
        Returns:
            True if sent successfully
        """
        try:
            blocks = [
                {
                    "type": "header",
                    "text": {
                        "type": "plain_text",
                        "text": title
                    }
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": text
                    }
                }
            ]
            
            return self.execute({
                'channel': channel,
                'text': title,
                'blocks': blocks
            })
            
        except Exception as e:
            logger.error(f"Error sending formatted message: {e}")
            return False

