#!/usr/bin/env python3
"""
Setup script to help configure the Meeting Assistant
"""

from pathlib import Path
import sys


def create_env_file():
    """Create a .env file from template"""
    env_content = """# OpenAI API (Required)
OPENAI_API_KEY=your_openai_api_key_here

# Jira Configuration (Optional)
JIRA_URL=https://your-domain.atlassian.net
JIRA_EMAIL=your-email@example.com
JIRA_API_TOKEN=your_jira_api_token
JIRA_PROJECT_KEY=PROJ

# Google Calendar API (Optional)
GOOGLE_CALENDAR_CREDENTIALS_FILE=credentials.json
GOOGLE_CALENDAR_TOKEN_FILE=token.json
GOOGLE_CALENDAR_ID=primary

# Slack API (Optional)
SLACK_BOT_TOKEN=xoxb-your-slack-bot-token
SLACK_DEFAULT_CHANNEL=#general

# Application Settings
AUDIO_CHUNK_DURATION=30
RECORDING_SAMPLE_RATE=16000
AUTO_START_ON_MEET=false
ENABLE_JIRA=true
ENABLE_CALENDAR=true
ENABLE_SLACK=true
LOG_LEVEL=INFO
"""
    
    env_path = Path(".env")
    
    if env_path.exists():
        response = input(".env file already exists. Overwrite? (y/N): ")
        if response.lower() != 'y':
            print("Skipping .env creation")
            return
    
    with open(env_path, 'w') as f:
        f.write(env_content)
    
    print("✓ Created .env file")
    print("  Please edit it with your API keys!")


def create_directories():
    """Create necessary directories"""
    directories = ['logs']
    
    for directory in directories:
        path = Path(directory)
        path.mkdir(exist_ok=True)
        print(f"✓ Created directory: {directory}/")


def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'openai',
        'sounddevice',
        'numpy',
        'loguru',
        'pydantic',
        'python-dotenv',
    ]
    
    optional_packages = [
        ('jira', 'Jira integration'),
        ('google.auth', 'Google Calendar integration'),
        ('slack_sdk', 'Slack integration'),
    ]
    
    print("\nChecking dependencies...")
    
    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} (REQUIRED)")
            missing.append(package)
    
    print("\nOptional dependencies:")
    for package, description in optional_packages:
        try:
            __import__(package)
            print(f"✓ {package} - {description}")
        except ImportError:
            print(f"✗ {package} - {description}")
    
    if missing:
        print("\n❌ Missing required packages. Please run:")
        print("   pip install -r requirements.txt")
        return False
    
    print("\n✅ All required packages installed!")
    return True


def main():
    """Run setup"""
    print("=" * 60)
    print("Meeting Assistant - Setup")
    print("=" * 60)
    print()
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    print()
    
    # Create directories
    create_directories()
    
    print()
    
    # Create .env file
    response = input("\nCreate .env configuration file? (Y/n): ")
    if response.lower() != 'n':
        create_env_file()
    
    print()
    print("=" * 60)
    print("Setup Complete!")
    print("=" * 60)
    print()
    print("Next steps:")
    print("1. Edit .env with your API keys")
    print("2. (Optional) Set up Google Calendar credentials")
    print("3. Run: python -m src.main")
    print()


if __name__ == "__main__":
    main()

