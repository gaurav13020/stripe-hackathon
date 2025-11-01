# 💳 Stripe Integration Guide

This guide covers how to use the Stripe payment link integration in the Meeting Assistant.

## Overview

The Stripe integration automatically detects when payment requests or invoices are mentioned during meetings and generates Stripe payment links. These links can be automatically shared via Slack or used directly.

## Setup

### 1. Get Your Stripe API Key

1. Sign up for a Stripe account at [stripe.com](https://stripe.com)
2. Go to your [Dashboard → Developers → API keys](https://dashboard.stripe.com/test/apikeys)
3. Copy your **Secret key** (starts with `sk_test_` for test mode or `sk_live_` for live mode)
4. For development, use **test mode** keys

### 2. Configure Environment Variables

Add to your `.env` file:

```bash
# Stripe Configuration
STRIPE_API_KEY=sk_test_51xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
STRIPE_DEFAULT_CURRENCY=usd
ENABLE_STRIPE=true
```

### 3. Test Your Connection

Run the test script:

```bash
python test_stripe_integration.py
```

## Usage Examples

### Example 1: Simple Invoice Request

**During a meeting, you say:**

> "We need to send them an invoice for $5,000 for the consulting work."

**What happens:**
- Master Agent detects the payment request
- Extracts amount: $5,000.00
- Creates a Stripe payment link
- Logs the link for you to share

**Output:**
```
💳 STRIPE PAYMENT LINK GENERATED
Amount: $5000.00 USD
Description: Consulting work
Link: https://buy.stripe.com/test_xxxxxxxxxxxxx
```

### Example 2: Detailed Invoice with Recipient

**During a meeting, you say:**

> "Let's bill Acme Corp $2,500 for the 50 hours of development work at $50 per hour. Send the invoice to their billing team."

**What happens:**
- Amount: $2,500.00
- Description: "50 hours of development work at $50 per hour"
- Recipient: "Acme Corp"
- Payment link generated and can be sent

### Example 3: Invoice with Slack Integration

**During a meeting, you say:**

> "Create an invoice for $10,000 for the Q4 website redesign project and send it to the #sales channel."

**What happens:**
- Payment link generated for $10,000
- Automatically posted to #sales Slack channel with formatted message
- Team gets immediate notification

**Slack Message:**
```
💳 Payment Link Generated

Amount: $10,000.00 USD
Description: Q4 website redesign project
Payment Link: https://buy.stripe.com/test_xxxxxxxxxxxxx
```

### Example 4: Multiple Invoices

**During a meeting, you say:**

> "We need to invoice Client A for $3,000 and Client B for $5,000. Both for consulting services."

**What happens:**
- Creates TWO separate payment links
- One for Client A: $3,000
- One for Client B: $5,000
- Each with appropriate descriptions

## Trigger Phrases

The AI recognizes various ways of requesting invoices:

- "send an invoice"
- "send them a payment link"
- "bill them"
- "invoice for"
- "charge"
- "create an invoice"
- "generate a payment link"
- "we need to bill"

## Amount Detection

The AI understands amounts in multiple formats:

- "$5,000" or "$5000"
- "five thousand dollars"
- "50 hours at $100 per hour"
- "2500.50 USD"

## Data Extracted

From meeting conversations, the system extracts:

| Field | Description | Required |
|-------|-------------|----------|
| Amount | Dollar amount | Yes |
| Description | What the payment is for | Yes |
| Recipient Name | Person/company name | Optional |
| Recipient Email | Email address | Optional |
| Currency | Currency code (default: USD) | Optional |
| Slack Channel | Where to share the link | Optional |

## Integration with Other Agents

### With Slack Agent

When both Stripe and Slack agents are enabled:

1. Payment link is generated
2. Formatted message is automatically posted to Slack
3. Team members get instant notification
4. Link is ready to share with clients

### With Jira Agent

Example workflow:

> "Create a ticket to follow up on the $5,000 invoice we're sending to Acme Corp."

Creates:
- Jira ticket: "Follow up on Acme Corp invoice"
- Stripe payment link: $5,000
- Both linked by meeting context

## API Reference

### Creating Payment Links Programmatically

```python
from src.agents import StripeAgent

# Initialize agent
stripe_agent = StripeAgent()

# Create payment link
payment_data = {
    "amount": 5000.00,
    "currency": "usd",
    "description": "Q4 Consulting Services",
    "recipient_name": "Acme Corp",
    "recipient_email": "billing@acmecorp.com",
    "slack_channel": "#sales",
    "metadata": {
        "project": "Website Redesign",
        "quarter": "Q4 2025"
    }
}

success = stripe_agent.execute(payment_data)

if success:
    link = stripe_agent.get_last_payment_link()
    print(f"Payment link: {link}")
```

## Security Best Practices

1. **Use Test Mode for Development**
   - Test keys start with `sk_test_`
   - No real charges are made
   - Safe for experimentation

2. **Keep API Keys Secret**
   - Never commit `.env` to version control
   - `.gitignore` includes `.env` by default
   - Rotate keys if exposed

3. **Use Live Mode Carefully**
   - Only use live keys (`sk_live_`) in production
   - Test thoroughly with test keys first
   - Monitor Stripe dashboard for activity

4. **Validate Amounts**
   - Always review generated payment links
   - AI extracts amounts but human review recommended
   - Set up Stripe alerts for large transactions

## Troubleshooting

### "Stripe agent is disabled"

**Cause:** API key not configured or invalid

**Solution:**
1. Check `.env` has `STRIPE_API_KEY`
2. Verify key is correct (copy-paste from Stripe Dashboard)
3. Ensure `ENABLE_STRIPE=true`

### "Stripe API error: Invalid API key"

**Cause:** Wrong or expired API key

**Solution:**
1. Get a new key from [Stripe Dashboard](https://dashboard.stripe.com/test/apikeys)
2. Update `.env` with new key
3. Restart the application

### Payment link not shared on Slack

**Cause:** Slack agent not enabled or channel doesn't exist

**Solution:**
1. Verify `SLACK_BOT_TOKEN` is set
2. Ensure channel exists and bot has access
3. Check Slack app has `chat:write` permission

### AI not detecting invoice requests

**Cause:** Ambiguous or unclear phrasing

**Solution:**
- Use clear phrases like "send invoice for $X"
- Include amount explicitly
- Mention recipient when possible
- Be specific about what the payment is for

## Examples in Context

### Sales Call Example

**Meeting Transcript:**
```
Sales Rep: "So for the enterprise package, it's $15,000 per year."
Client: "That sounds good."
Sales Rep: "Great! Let me send you an invoice for that. We'll bill Acme Corporation. 
           I'll send it to the #sales channel for the team."
```

**Actions Created:**
1. **Stripe Payment Link**
   - Amount: $15,000.00
   - Description: Enterprise package - annual subscription
   - Recipient: Acme Corporation
   - Shared to: #sales

### Consulting Meeting Example

**Meeting Transcript:**
```
Consultant: "We completed 120 hours this month at our agreed rate of $150 per hour."
Client: "Perfect, send me the invoice."
Consultant: "Will do. That's $18,000 total."
```

**Actions Created:**
1. **Stripe Payment Link**
   - Amount: $18,000.00
   - Description: Consulting services - 120 hours @ $150/hr
   - Ready to share with client

## Advanced Features

### Custom Metadata

Add context to payment links:

```python
payment_data = {
    "amount": 5000.00,
    "description": "Consulting Services",
    "metadata": {
        "meeting_id": meeting_id,
        "project": "Website Redesign",
        "quarter": "Q4 2025",
        "contact": "John Doe"
    }
}
```

This metadata appears in your Stripe dashboard for tracking.

### Multiple Currencies

Support international clients:

```python
# EUR invoice
payment_data = {
    "amount": 5000.00,
    "currency": "eur",
    "description": "European client services"
}

# GBP invoice
payment_data = {
    "amount": 5000.00,
    "currency": "gbp",
    "description": "UK client services"
}
```

## FAQ

**Q: Can I customize the payment link URL?**
A: Payment link URLs are generated by Stripe and cannot be customized. However, you can set descriptions and metadata.

**Q: How long are payment links valid?**
A: By default, Stripe payment links don't expire. You can manage them in your Stripe dashboard.

**Q: Can I send the link via email instead of Slack?**
A: Currently, the link is logged and can be shared via Slack. You can copy the link from logs and email it manually, or extend the system with an email agent.

**Q: What happens if the AI extracts the wrong amount?**
A: Always review generated links before sharing. The link is logged with full details. You can create a new correct link manually if needed.

**Q: Can I use this in production?**
A: Yes! Replace test API keys with live keys and test thoroughly. Consider adding approval workflows for large amounts.

## Next Steps

- Try the test script: `python test_stripe_integration.py`
- Run a test meeting with invoice mentions
- Check your Stripe Dashboard to see created payment links
- Customize the integration for your workflow

## Support

For Stripe-specific questions:
- [Stripe Documentation](https://stripe.com/docs)
- [Stripe Support](https://support.stripe.com/)

For Meeting Assistant questions:
- Check `README.md`
- Review `USAGE_EXAMPLES.md`
- Open an issue on GitHub

