#!/bin/bash

# Script to add Slack token to .env

echo ""
echo "========================================"
echo "   Add Slack Bot Token"
echo "========================================"
echo ""
echo "After installing your Slack app to the workspace,"
echo "you'll get a Bot User OAuth Token that starts with 'xoxb-'"
echo ""
echo "Paste your Slack Bot Token below:"
echo "(It will look like: xoxb-1234567890-1234567890123-abcd...)"
echo ""
read -p "Bot Token: " SLACK_TOKEN

if [[ $SLACK_TOKEN == xoxb-* ]]; then
    cd "$(dirname "$0")"
    sed -i '' "s|SLACK_BOT_TOKEN=.*|SLACK_BOT_TOKEN=$SLACK_TOKEN|" .env
    echo ""
    echo "✅ Slack token added to .env file!"
    echo ""
    echo "Test the connection:"
    echo "  source venv/bin/activate"
    echo "  python test_setup.py"
else
    echo ""
    echo "❌ Error: Token should start with 'xoxb-'"
    echo "Please get the Bot User OAuth Token from Slack"
fi

