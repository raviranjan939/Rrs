"""Date parsing and handling utilities."""
from datetime import datetime, timedelta
import re
from utils.logger import logger


class DateUtils:
    """Utility functions for date operations."""

    @staticmethod
    def parse_expiry_date(date_str: str) -> datetime:
        """Parse various date formats commonly found on websites."""
        if not date_str:
            return None
        
        date_str = date_str.strip()
        
        # Common date formats
        formats = [
            "%d-%m-%Y",
            "%d/%m/%Y",
            "%d-%m-%y",
            "%d/%m/%y",
            "%Y-%m-%d",
            "%d %B %Y",
            "%d %b %Y",
            "%B %d, %Y",
            "%b %d, %Y"
        ]
        
        for fmt in formats:
            try:
                return datetime.strptime(date_str, fmt)
            except ValueError:
                continue
        
        # Try relative date parsing
        relative_date = DateUtils._parse_relative_date(date_str)
        if relative_date:
            return relative_date
        
        logger.warning(f"Could not parse date: {date_str}")
        return None

    @staticmethod
    def _parse_relative_date(date_str: str) -> datetime:
        """Parse relative dates like 'Valid for 5 days' or 'Expires in 2 hours'."""
        date_str_lower = date_str.lower()
        now = datetime.now()
        
        # Days
        days_match = re.search(r'(\d+)\s*days?', date_str_lower)
        if days_match:
            days = int(days_match.group(1))
            return now + timedelta(days=days)
        
        # Hours
        hours_match = re.search(r'(\d+)\s*hours?', date_str_lower)
        if hours_match:
            hours = int(hours_match.group(1))
            return now + timedelta(hours=hours)
        
        # Minutes
        minutes_match = re.search(r'(\d+)\s*minutes?', date_str_lower)
        if minutes_match:
            minutes = int(minutes_match.group(1))
            return now + timedelta(minutes=minutes)
        
        return None

    @staticmethod
    def is_expired(expiry_date: datetime) -> bool:
        """Check if expiry date has passed."""
        if not expiry_date:
            return False
        return datetime.now() > expiry_date

    @staticmethod
    def days_until_expiry(expiry_date: datetime) -> int:
        """Calculate days remaining until expiry."""
        if not expiry_date:
            return -1
        delta = expiry_date - datetime.now()
        return max(0, delta.days)

    @staticmethod
    def is_valid(expiry_date: datetime) -> bool:
        """Check if offer is still valid."""
        return not DateUtils.is_expired(expiry_date) if expiry_date else False


date_utils = DateUtils()
