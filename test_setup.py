#!/usr/bin/env python3
"""
Test script to verify the setup and connections
"""

import sys
from pathlib import Path
from loguru import logger

# Configure simple logging
logger.remove()
logger.add(sys.stdout, level="INFO", format="<level>{level: <8}</level> | {message}")


def test_env_file():
    """Test if .env file exists"""
    logger.info("Checking .env file...")
    if Path(".env").exists():
        logger.info("✓ .env file found")
        return True
    else:
        logger.error("✗ .env file not found - run setup.py first")
        return False


def test_imports():
    """Test if all required packages can be imported"""
    logger.info("Testing imports...")
    
    packages = [
        'openai',
        'sounddevice',
        'numpy',
        'loguru',
        'pydantic',
        'dotenv',
    ]
    
    all_ok = True
    for package in packages:
        try:
            __import__(package)
            logger.info(f"✓ {package}")
        except ImportError as e:
            logger.error(f"✗ {package} - {e}")
            all_ok = False
    
    return all_ok


def test_audio_devices():
    """Test audio device detection"""
    logger.info("Checking audio devices...")
    try:
        import sounddevice as sd
        devices = sd.query_devices()
        
        logger.info(f"✓ Found {len(devices)} audio device(s)")
        
        # Find default input device
        default_input = sd.query_devices(kind='input')
        logger.info(f"  Default input: {default_input['name']}")
        
        return True
    except Exception as e:
        logger.error(f"✗ Error checking audio devices: {e}")
        return False


def test_openai_connection():
    """Test OpenAI API connection"""
    logger.info("Testing OpenAI connection...")
    try:
        from src.config import get_settings
        from openai import OpenAI
        
        settings = get_settings()
        
        if not settings.openai_api_key or settings.openai_api_key == "your_openai_api_key_here":
            logger.error("✗ OpenAI API key not configured in .env")
            return False
        
        client = OpenAI(api_key=settings.openai_api_key)
        
        # Try a simple API call
        models = client.models.list()
        logger.info("✓ OpenAI connection successful")
        return True
        
    except Exception as e:
        logger.error(f"✗ OpenAI connection failed: {e}")
        return False


def test_jira_connection():
    """Test Jira connection"""
    logger.info("Testing Jira connection...")
    try:
        from src.agents import JiraAgent
        
        agent = JiraAgent()
        if not agent.is_enabled():
            logger.warning("⊘ Jira agent not enabled (credentials not configured)")
            return None
        
        if agent.test_connection():
            logger.info("✓ Jira connection successful")
            projects = agent.get_projects()
            if projects:
                logger.info(f"  Found {len(projects)} project(s)")
            return True
        else:
            logger.error("✗ Jira connection failed")
            return False
            
    except Exception as e:
        logger.error(f"✗ Jira test error: {e}")
        return False


def test_calendar_connection():
    """Test Google Calendar connection"""
    logger.info("Testing Google Calendar connection...")
    try:
        from src.agents import CalendarAgent
        
        agent = CalendarAgent()
        if not agent.is_enabled():
            logger.warning("⊘ Calendar agent not enabled (credentials not configured)")
            return None
        
        if agent.test_connection():
            logger.info("✓ Google Calendar connection successful")
            return True
        else:
            logger.error("✗ Google Calendar connection failed")
            return False
            
    except Exception as e:
        logger.error(f"✗ Calendar test error: {e}")
        return False


def test_slack_connection():
    """Test Slack connection"""
    logger.info("Testing Slack connection...")
    try:
        from src.agents import SlackAgent
        
        agent = SlackAgent()
        if not agent.is_enabled():
            logger.warning("⊘ Slack agent not enabled (token not configured)")
            return None
        
        if agent.test_connection():
            logger.info("✓ Slack connection successful")
            channels = agent.list_channels()
            if channels:
                logger.info(f"  Found {len(channels)} channel(s)")
            return True
        else:
            logger.error("✗ Slack connection failed")
            return False
            
    except Exception as e:
        logger.error(f"✗ Slack test error: {e}")
        return False


def main():
    """Run all tests"""
    logger.info("=" * 60)
    logger.info("Meeting Assistant - Connection Tests")
    logger.info("=" * 60)
    logger.info("")
    
    results = {}
    
    # Core tests
    results['env'] = test_env_file()
    logger.info("")
    
    if not results['env']:
        logger.error("Cannot continue without .env file")
        sys.exit(1)
    
    results['imports'] = test_imports()
    logger.info("")
    
    if not results['imports']:
        logger.error("Cannot continue with missing packages")
        sys.exit(1)
    
    results['audio'] = test_audio_devices()
    logger.info("")
    
    results['openai'] = test_openai_connection()
    logger.info("")
    
    # Optional integration tests
    results['jira'] = test_jira_connection()
    logger.info("")
    
    results['calendar'] = test_calendar_connection()
    logger.info("")
    
    results['slack'] = test_slack_connection()
    logger.info("")
    
    # Summary
    logger.info("=" * 60)
    logger.info("Test Summary")
    logger.info("=" * 60)
    
    core_tests = ['env', 'imports', 'audio', 'openai']
    optional_tests = ['jira', 'calendar', 'slack']
    
    core_passed = all(results.get(t) for t in core_tests)
    optional_passed = sum(1 for t in optional_tests if results.get(t) is True)
    optional_total = len(optional_tests)
    
    if core_passed:
        logger.info("✅ Core functionality: READY")
    else:
        logger.error("❌ Core functionality: NOT READY")
    
    logger.info(f"📊 Optional integrations: {optional_passed}/{optional_total} configured")
    
    logger.info("")
    if core_passed:
        logger.info("🚀 You can now run: python -m src.main")
    else:
        logger.error("⚠️  Please fix the issues above before running")
        sys.exit(1)


if __name__ == "__main__":
    main()

