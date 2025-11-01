import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from loguru import logger
from typing import Dict, Any, Optional
from .base_agent import BaseAgent
from ..config import get_settings


class EmailAgent(BaseAgent):
    """Agent for sending emails with Stripe payment links"""
    
    def __init__(self):
        super().__init__("EmailAgent")
        settings = get_settings()
        
        self.smtp_server = settings.smtp_server
        self.smtp_port = settings.smtp_port
        self.email_address = settings.email_address
        self.email_password = settings.email_password
        
        # Check if email is configured
        if not all([self.smtp_server, self.email_address, self.email_password]):
            logger.warning("Email not configured, agent disabled")
            self.disable()
        else:
            logger.info("Email agent initialized successfully")
    
    def execute(self, data: Dict[str, Any]) -> bool:
        """
        Send an email
        
        Args:
            data: Dictionary containing email data
                - to_email: recipient email
                - subject: email subject
                - body: email body (can be HTML)
                - payment_link: optional payment link to include
        
        Returns:
            True if email sent successfully, False otherwise
        """
        if not self.is_enabled():
            logger.warning("Email agent is disabled or not configured")
            return False
        
        try:
            to_email = data.get('to_email')
            subject = data.get('subject', 'Payment Invoice')
            body = data.get('body', '')
            payment_link = data.get('payment_link')
            amount = data.get('amount')
            description = data.get('description', 'Services rendered')
            meeting_context = data.get('meeting_context')
            recipient_name = data.get('recipient_name')
            
            if not to_email:
                logger.error("No recipient email provided")
                return False
            
            logger.info(f"Sending email to {to_email}")
            
            # Create email
            msg = MIMEMultipart('alternative')
            msg['From'] = self.email_address
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Create HTML email body
            html_body = self._create_email_html(
                to_email=to_email,
                amount=amount,
                description=description,
                payment_link=payment_link,
                custom_body=body,
                meeting_context=meeting_context,
                recipient_name=recipient_name
            )
            
            # Attach HTML body
            html_part = MIMEText(html_body, 'html')
            msg.attach(html_part)
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email_address, self.email_password)
                server.send_message(msg)
            
            logger.info("=" * 60)
            logger.info(f"📧 EMAIL SENT SUCCESSFULLY")
            logger.info(f"To: {to_email}")
            logger.info(f"Subject: {subject}")
            if payment_link:
                logger.info(f"Payment Link: {payment_link}")
            logger.info("=" * 60)
            
            return True
            
        except Exception as e:
            logger.error(f"Error sending email: {e}")
            return False
    
    def _create_email_html(
        self,
        to_email: str,
        amount: Optional[float] = None,
        description: str = "",
        payment_link: Optional[str] = None,
        custom_body: str = "",
        meeting_context: Optional[str] = None,
        recipient_name: Optional[str] = None
    ) -> str:
        """Create formatted HTML email"""
        
        if payment_link and amount:
            # Extract recipient first name if available
            greeting = f"Hello {recipient_name}," if recipient_name else "Hello,"
            
            # Add meeting context if available
            context_section = ""
            if meeting_context:
                context_section = f"""
            <div style="background: #f0f7ff; padding: 15px; border-radius: 5px; margin: 20px 0; border-left: 4px solid #635BFF;">
                <p style="margin: 0; font-size: 14px; color: #555;">
                    <strong>📝 From our recent conversation:</strong><br>
                    {meeting_context}
                </p>
            </div>
"""
            
            # Payment invoice email with meeting context
            return f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
        .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
        .header {{ background: #635BFF; color: white; padding: 20px; text-align: center; border-radius: 5px 5px 0 0; }}
        .content {{ background: #f9f9f9; padding: 30px; border: 1px solid #ddd; }}
        .amount {{ font-size: 32px; font-weight: bold; color: #635BFF; margin: 20px 0; }}
        .button {{ display: inline-block; background: #635BFF; color: white; padding: 15px 30px; text-decoration: none; border-radius: 5px; margin: 20px 0; font-weight: bold; }}
        .footer {{ text-align: center; color: #666; font-size: 12px; margin-top: 20px; padding: 20px; }}
        .details {{ background: white; padding: 15px; border-radius: 5px; margin: 15px 0; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>💳 Payment Invoice</h1>
        </div>
        <div class="content">
            <p>{greeting}</p>
            <p>Thank you for your business! As discussed, here is your invoice:</p>
            {context_section}
            <div class="details">
                <p><strong>Invoice Details:</strong></p>
                <p style="color: #555; margin: 10px 0;">{description}</p>
                <hr style="border: none; border-top: 1px solid #ddd; margin: 15px 0;">
                <p><strong>Amount Due:</strong></p>
                <div class="amount">${amount:,.2f} USD</div>
            </div>
            
            <p>You can securely complete your payment via Stripe by clicking the button below:</p>
            
            <center>
                <a href="{payment_link}" class="button">Pay Invoice Now →</a>
            </center>
            
            <p style="margin-top: 20px; font-size: 14px; color: #666;">
                Or copy this link: <br>
                <a href="{payment_link}">{payment_link}</a>
            </p>
            
            <p style="margin-top: 30px;">
                If you have any questions about this invoice, please don't hesitate to reach out.
            </p>
            
            <p>Best regards,<br>Your Team</p>
        </div>
        <div class="footer">
            <p>This invoice was automatically generated from our meeting conversation.</p>
            <p>Powered by Stripe • Secured Payment Processing</p>
        </div>
    </div>
</body>
</html>
"""
        else:
            # Generic email
            return f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
        .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
        .content {{ background: #f9f9f9; padding: 30px; border: 1px solid #ddd; border-radius: 5px; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="content">
            {custom_body if custom_body else '<p>Your message</p>'}
        </div>
    </div>
</body>
</html>
"""
    
    def test_connection(self) -> bool:
        """Test the email connection"""
        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email_address, self.email_password)
            logger.info(f"Email connection successful: {self.email_address}")
            return True
        except Exception as e:
            logger.error(f"Email connection test failed: {e}")
            return False

