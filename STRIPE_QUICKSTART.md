# 🚀 Stripe Quick Start

Get Stripe payment link generation working in 5 minutes!

## Step 1: Install Dependencies

```bash
pip install stripe
```

Or if using requirements.txt:

```bash
pip install -r requirements.txt
```

## Step 2: Get Your Stripe API Key

1. Go to [https://dashboard.stripe.com/test/apikeys](https://dashboard.stripe.com/test/apikeys)
2. Copy your **Secret key** (starts with `sk_test_`)
3. Keep it safe - you'll need it in the next step

## Step 3: Add to .env File

Create or edit your `.env` file:

```bash
# Add these lines
STRIPE_API_KEY=sk_test_YOUR_KEY_HERE
STRIPE_DEFAULT_CURRENCY=usd
ENABLE_STRIPE=true
```

## Step 4: Test the Integration

Run the test script:

```bash
python test_stripe_integration.py
```

You should see:
```
✅ Stripe connection successful!
✅ Payment link created successfully!
```

## Step 5: Try It in a Meeting!

Start the assistant:

```bash
python -m src.main
```

Then say something like:

- "Send them an invoice for $5,000"
- "Bill Acme Corp $2,500 for the consulting work"
- "Create a payment link for $10,000 and send it to the sales channel"

## What Gets Created?

The system will:

1. ✅ Detect the payment request in your speech
2. ✅ Extract the amount and details
3. ✅ Generate a Stripe payment link
4. ✅ Log it for you to use
5. ✅ (Optional) Share it on Slack if configured

## Example Output

```
💳 STRIPE PAYMENT LINK GENERATED
Amount: $5000.00 USD
Description: Consulting services
Link: https://buy.stripe.com/test_xxxxxxxxxxxxx
```

## Need More Help?

- Full documentation: See `STRIPE_INTEGRATION.md`
- General setup: See `README.md`
- Issues? Check the troubleshooting section in `STRIPE_INTEGRATION.md`

## Common Phrases That Work

The AI understands these phrases:

- "send an invoice"
- "send them a payment link"  
- "bill them"
- "invoice for"
- "create an invoice"
- "charge"

Just speak naturally in your meetings! 🎤

## Test vs Live Mode

**For Testing (Recommended First):**
- Use keys starting with `sk_test_`
- No real charges
- Safe to experiment

**For Production:**
- Use keys starting with `sk_live_`
- Real charges will be made
- Test thoroughly first!

## That's It! 🎉

You're ready to generate payment links from your meetings!

