"""Custom logger configuration."""
import logging
import os
from logging.handlers import RotatingFileHandler
from datetime import datetime


class LoggerConfig:
    """Configure logging for the application."""

    def __init__(self):
        self.log_dir = "logs"
        self.log_file = os.path.join(self.log_dir, "coupon_bot.log")
        self.max_bytes = int(os.getenv("LOG_MAX_SIZE_MB", 10)) * 1024 * 1024
        self.backup_count = int(os.getenv("LOG_BACKUP_COUNT", 5))
        self.log_level = os.getenv("LOG_LEVEL", "INFO")

    def setup(self):
        """Setup logging configuration."""
        # Create logs directory if not exists
        os.makedirs(self.log_dir, exist_ok=True)

        # Create logger
        logger = logging.getLogger("coupon_bot")
        logger.setLevel(getattr(logging, self.log_level))

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(getattr(logging, self.log_level))

        # File handler with rotation
        file_handler = RotatingFileHandler(
            self.log_file,
            maxBytes=self.max_bytes,
            backupCount=self.backup_count
        )
        file_handler.setLevel(getattr(logging, self.log_level))

        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        # Add handlers
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

        return logger


# Initialize logger
logger_config = LoggerConfig()
logger = logger_config.setup()
