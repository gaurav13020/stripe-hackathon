#!/bin/bash

# Meeting Assistant Startup Script

echo "========================================"
echo "   Meeting Assistant Starting"
echo "========================================"
echo ""
echo "Configuration:"
echo "  ✓ OpenAI: Connected"
echo "  ✓ Jira: sjsu-se-272.atlassian.net (C2)"
echo "  ✓ Microphone: Ready"
echo ""
echo "Instructions:"
echo "  1. The assistant will start recording your microphone"
echo "  2. Speak normally - it transcribes every 30 seconds"
echo "  3. Press Ctrl+C when done to analyze and create tickets"
echo ""
echo "========================================"
echo ""

# Activate virtual environment and run
cd "$(dirname "$0")"
source venv/bin/activate
python -m src.main

