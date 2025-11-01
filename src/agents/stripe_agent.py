import stripe
from loguru import logger
from typing import Dict, Any, Optional
from .base_agent import BaseAgent
from ..models import StripePaymentLink
from ..config import get_settings


class StripeAgent(BaseAgent):
    """Agent for creating Stripe payment links and invoices"""
    
    def __init__(self):
        super().__init__("StripeAgent")
        settings = get_settings()
        
        self.default_currency = settings.stripe_default_currency
        
        # Initialize Stripe if API key is available
        if settings.stripe_api_key:
            try:
                stripe.api_key = settings.stripe_api_key
                logger.info("Stripe client initialized successfully")
                # Test the connection
                if not self._test_api_key():
                    logger.error("Stripe API key is invalid")
                    self.disable()
            except Exception as e:
                logger.error(f"Failed to initialize Stripe client: {e}")
                self.disable()
        else:
            logger.warning("Stripe API key not configured, agent disabled")
            self.disable()
    
    def _test_api_key(self) -> bool:
        """Test if the Stripe API key is valid"""
        try:
            # Try to retrieve the account to validate the key
            stripe.Account.retrieve()
            return True
        except stripe.error.AuthenticationError:
            return False
        except Exception as e:
            logger.warning(f"Error testing Stripe API key: {e}")
            return False
    
    def execute(self, data: Dict[str, Any]) -> bool:
        """
        Create a Stripe payment link
        
        Args:
            data: Dictionary containing payment link data
        
        Returns:
            True if payment link created successfully, False otherwise
        """
        if not self.is_enabled():
            logger.warning("Stripe agent is disabled or not configured")
            return False
        
        try:
            # Convert data to StripePaymentLink model
            payment_link_data = StripePaymentLink(**data)
            
            logger.info(
                f"Creating Stripe payment link for ${payment_link_data.amount:.2f} "
                f"{payment_link_data.currency}"
            )
            
            # Create a product for this payment link
            product = stripe.Product.create(
                name=payment_link_data.description[:250],  # Stripe has character limits
                metadata=payment_link_data.metadata
            )
            
            # Create a price for the product
            # Stripe expects amount in cents
            amount_cents = int(payment_link_data.amount * 100)
            price = stripe.Price.create(
                product=product.id,
                unit_amount=amount_cents,
                currency=payment_link_data.currency,
            )
            
            # Create the payment link
            payment_link_params = {
                'line_items': [{'price': price.id, 'quantity': 1}],
                'metadata': payment_link_data.metadata
            }
            
            # Add customer email if provided
            if payment_link_data.recipient_email:
                payment_link_params['after_completion'] = {
                    'type': 'redirect',
                    'redirect': {
                        'url': 'https://example.com/success'  # You can customize this
                    }
                }
            
            payment_link = stripe.PaymentLink.create(**payment_link_params)
            
            logger.info(f"Successfully created payment link: {payment_link.url}")
            
            # Log the payment link for the user
            logger.info("=" * 60)
            logger.info(f"💳 STRIPE PAYMENT LINK GENERATED")
            logger.info(f"Amount: ${payment_link_data.amount:.2f} {payment_link_data.currency.upper()}")
            logger.info(f"Description: {payment_link_data.description}")
            if payment_link_data.recipient_name:
                logger.info(f"Recipient: {payment_link_data.recipient_name}")
            logger.info(f"Link: {payment_link.url}")
            logger.info("=" * 60)
            
            # Store the link for potential Slack sharing
            self.last_payment_link = payment_link.url
            self.last_payment_data = payment_link_data
            
            return True
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe API error: {e.user_message if hasattr(e, 'user_message') else str(e)}")
            return False
        except Exception as e:
            logger.error(f"Error creating Stripe payment link: {e}")
            return False
    
    def test_connection(self) -> bool:
        """Test the Stripe connection"""
        try:
            # Try to retrieve account information
            account = stripe.Account.retrieve()
            logger.info(
                f"Connected to Stripe account: {account.id} "
                f"({account.business_profile.name if account.business_profile else 'No name'})"
            )
            return True
        except Exception as e:
            logger.error(f"Stripe connection test failed: {e}")
            return False
    
    def create_invoice(
        self,
        customer_email: str,
        amount: float,
        description: str,
        currency: str = "usd"
    ) -> Optional[str]:
        """
        Create a Stripe invoice (more formal than payment link)
        
        Args:
            customer_email: Customer's email address
            amount: Amount in dollars
            description: Invoice description
            currency: Currency code (default: usd)
        
        Returns:
            Invoice URL if successful, None otherwise
        """
        if not self.is_enabled():
            return None
        
        try:
            # Create or retrieve customer
            customers = stripe.Customer.list(email=customer_email, limit=1)
            
            if customers.data:
                customer = customers.data[0]
                logger.info(f"Using existing customer: {customer.id}")
            else:
                customer = stripe.Customer.create(email=customer_email)
                logger.info(f"Created new customer: {customer.id}")
            
            # Create invoice item
            amount_cents = int(amount * 100)
            stripe.InvoiceItem.create(
                customer=customer.id,
                amount=amount_cents,
                currency=currency,
                description=description
            )
            
            # Create invoice
            invoice = stripe.Invoice.create(
                customer=customer.id,
                auto_advance=True,  # Automatically finalize
            )
            
            # Finalize the invoice
            invoice = stripe.Invoice.finalize_invoice(invoice.id)
            
            logger.info(f"Created invoice: {invoice.hosted_invoice_url}")
            
            return invoice.hosted_invoice_url
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe invoice error: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Error creating invoice: {e}")
            return None
    
    def get_last_payment_link(self) -> Optional[str]:
        """Get the last created payment link"""
        return getattr(self, 'last_payment_link', None)
    
    def get_last_payment_data(self) -> Optional[StripePaymentLink]:
        """Get the last payment link data"""
        return getattr(self, 'last_payment_data', None)

