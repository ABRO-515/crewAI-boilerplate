"""
Configuration module for environment variable validation and management.
"""

import os
from typing import Optional
from dotenv import load_dotenv
import structlog

logger = structlog.get_logger(__name__)

# Load environment variables
load_dotenv()


class Config:
    """
    Configuration class that validates and manages environment variables.
    """

    # Required environment variables
    REQUIRED_VARS = {
        "OPENAI_API_KEY": "OpenAI API key is required for AI model operations",
        "FIRECRAWL_API_KEY": "Firecrawl API key is required for web scraping",
    }

    # Optional environment variables with defaults
    OPTIONAL_VARS = {
        "OPENAI_MODEL_NAME": "gpt-4o",
        "LOG_LEVEL": "INFO",
    }

    @classmethod
    def validate(cls) -> None:
        """
        Validates that all required environment variables are set.
        Raises ValueError if any required variable is missing.
        """
        missing_vars = []
        for var_name, error_message in cls.REQUIRED_VARS.items():
            value = os.getenv(var_name)
            if not value or value.strip() == "":
                missing_vars.append(var_name)
                logger.error(
                    "missing_required_env_var",
                    variable=var_name,
                    message=error_message,
                )

        if missing_vars:
            error_msg = (
                f"Missing required environment variables: {', '.join(missing_vars)}. "
                f"Please set them in your .env file or environment. "
                f"See .env.example for reference."
            )
            logger.error("validation_failed", missing_variables=missing_vars)
            raise ValueError(error_msg)

        logger.info("environment_variables_validated", status="success")

    @classmethod
    def get(cls, key: str, default: Optional[str] = None) -> str:
        """
        Get an environment variable with optional default.

        Args:
            key: Environment variable name
            default: Default value if not set

        Returns:
            Environment variable value or default
        """
        value = os.getenv(key, default)
        if value is None and key in cls.REQUIRED_VARS:
            raise ValueError(
                f"Required environment variable {key} is not set. "
                f"{cls.REQUIRED_VARS[key]}"
            )
        return value or ""

    @classmethod
    def get_openai_api_key(cls) -> str:
        """Get OpenAI API key."""
        return cls.get("OPENAI_API_KEY")

    @classmethod
    def get_firecrawl_api_key(cls) -> str:
        """Get Firecrawl API key."""
        return cls.get("FIRECRAWL_API_KEY")

    @classmethod
    def get_openai_model_name(cls) -> str:
        """Get OpenAI model name with default."""
        return cls.get("OPENAI_MODEL_NAME", cls.OPTIONAL_VARS["OPENAI_MODEL_NAME"])

    @classmethod
    def get_log_level(cls) -> str:
        """Get log level with default."""
        return cls.get("LOG_LEVEL", cls.OPTIONAL_VARS["LOG_LEVEL"])


def setup_logging(log_level: Optional[str] = None) -> None:
    """
    Configure structlog for structured logging.

    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    """
    if log_level is None:
        log_level = Config.get_log_level()

    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            structlog.processors.JSONRenderer(),
        ],
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )

    # Set standard library logging level
    import logging

    logging.basicConfig(
        format="%(message)s",
        level=getattr(logging, log_level.upper(), logging.INFO),
    )

    logger.info("logging_configured", level=log_level)

