"""Currency conversion and parsing utilities."""
import re
from typing import Optional, Tuple
from utils.logger import logger


class CurrencyUtils:
    """Utility functions for currency operations."""

    INR_SYMBOL = "₹"
    CURRENCIES = {
        "inr": "₹",
        "usd": "$",
        "eur": "€"
    }

    @staticmethod
    def extract_price(price_str: str) -> Optional[float]:
        """Extract numerical price from string."""
        if not price_str:
            return None
        
        # Remove currency symbols and spaces
        cleaned = price_str.replace("₹", "").replace("$", "").replace("€", "").strip()
        
        # Extract numbers and comma/decimal
        match = re.search(r'[\d,]+\.?\d*', cleaned)
        if match:
            try:
                price = float(match.group().replace(",", ""))
                return price
            except ValueError:
                return None
        
        return None

    @staticmethod
    def extract_discount_percent(discount_str: str) -> Optional[float]:
        """Extract discount percentage from string."""
        if not discount_str:
            return None
        
        # Look for percentage pattern
        match = re.search(r'(\d+(?:\.\d{1,2})?)\s*%', discount_str)
        if match:
            try:
                return float(match.group(1))
            except ValueError:
                return None
        
        return None

    @staticmethod
    def extract_discount_amount(discount_str: str) -> Optional[float]:
        """Extract fixed discount amount from string."""
        if not discount_str:
            return None
        
        # Look for currency symbol followed by number
        match = re.search(r'[₹$€]\s*([\d,]+\.?\d*)', discount_str)
        if match:
            try:
                return float(match.group(1).replace(",", ""))
            except ValueError:
                return None
        
        return None

    @staticmethod
    def inr_format(amount: float) -> str:
        """Format amount in Indian Rupees."""
        if not amount:
            return "₹0"
        return f"₹{amount:,.2f}"

    @staticmethod
    def calculate_final_price(original_price: float, discount: float, discount_type: str = "percentage") -> float:
        """Calculate final price after discount."""
        if discount_type == "percentage":
            return original_price * (1 - discount / 100)
        else:  # fixed_amount
            return max(0, original_price - discount)


currency_utils = CurrencyUtils()
