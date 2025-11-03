from pydantic_settings import BaseSettings
from typing import Optional
from functools import lru_cache
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # OpenAI
    openai_api_key: str
    
    # Jira
    jira_url: Optional[str] = None
    jira_email: Optional[str] = None
    jira_api_token: Optional[str] = None
    jira_project_key: Optional[str] = "PROJ"
    
    # Google Calendar
    google_calendar_credentials_file: str = "credentials.json"
    google_calendar_token_file: str = "token.json"
    google_calendar_id: str = "primary"
    
    # Slack
    slack_bot_token: Optional[str] = None
    slack_default_channel: str = "#general"
    
    # Stripe
    stripe_api_key: Optional[str] = None
    stripe_default_currency: str = "usd"
    
    # Email/SMTP
    smtp_server: str = "smtp.gmail.com"
    smtp_port: int = 587
    email_address: Optional[str] = None
    email_password: Optional[str] = None
    default_recipient_email: str = "gauravsingh13020@gmail.com"
    
    # Application
    audio_chunk_duration: int = 30  # seconds
    recording_sample_rate: int = 16000
    auto_start_on_meet: bool = False
    enable_jira: bool = True
    enable_calendar: bool = True
    enable_slack: bool = True
    enable_stripe: bool = True
    enable_email: bool = True
    log_level: str = "INFO"
    
    # Performance settings
    max_concurrent_actions: int = 5  # Maximum parallel action executions
    api_timeout: int = 30  # API timeout in seconds
    max_retries: int = 3  # Maximum API retry attempts
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Use lru_cache for efficient singleton pattern with caching
@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Get or create cached settings instance"""
    return Settings()

