"""
Configuration module for environment variable validation and management.
"""

import os
from typing import Optional, Dict
from dotenv import load_dotenv
import structlog

from crew_ai.models import ModelProvider

logger = structlog.get_logger(__name__)

# Load environment variables
load_dotenv()


class Config:
    """
    Configuration class that validates and manages environment variables.
    Supports multiple LLM providers through a centralized configuration system.
    """

    # Optional environment variables with defaults
    OPTIONAL_VARS = {
        "MODEL_PROVIDER": "openai",  # Provider: openai, gemini, deepseek, anthropic
        "MODEL_NAME": "gpt-4o",  # Model name for the selected provider
        "MODEL_TEMPERATURE": None,  # Model temperature (optional)
        "LOG_LEVEL": "INFO",
        # Legacy OpenAI support (for backward compatibility)
        "OPENAI_MODEL_NAME": "gpt-4o",
    }

    @classmethod
    def _get_required_vars_for_provider(cls, provider: str) -> Dict[str, str]:
        """
        Get required environment variables for a specific provider.
        
        Args:
            provider: Model provider name
            
        Returns:
            Dictionary of required environment variables and their error messages
        """
        base_vars = {
            "FIRECRAWL_API_KEY": "Firecrawl API key is required for web scraping",
        }
        
        provider_lower = provider.lower()
        
        if provider_lower == "openai":
            base_vars["OPENAI_API_KEY"] = "OpenAI API key is required for AI model operations"
        elif provider_lower == "gemini":
            base_vars["GOOGLE_API_KEY"] = "Google API key is required for Gemini model operations"
        elif provider_lower == "deepseek":
            base_vars["DEEPSEEK_API_KEY"] = "DeepSeek API key is required for DeepSeek model operations"
        elif provider_lower == "anthropic":
            base_vars["ANTHROPIC_API_KEY"] = "Anthropic API key is required for Claude model operations"
        else:
            # Default to OpenAI for unknown providers (backward compatibility)
            base_vars["OPENAI_API_KEY"] = "API key is required for AI model operations"
        
        return base_vars

    # Legacy: Keep for backward compatibility
    REQUIRED_VARS = {
        "OPENAI_API_KEY": "OpenAI API key is required for AI model operations",
        "FIRECRAWL_API_KEY": "Firecrawl API key is required for web scraping",
    }

    @classmethod
    def validate(cls) -> None:
        """
        Validates that all required environment variables are set for the configured provider.
        Raises ValueError if any required variable is missing.
        """
        provider = cls.get_model_provider()
        required_vars = cls._get_required_vars_for_provider(provider)
        
        missing_vars = []
        for var_name, error_message in required_vars.items():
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
                f"Current provider: {provider}. "
                f"See .env.example for reference."
            )
            logger.error("validation_failed", missing_variables=missing_vars, provider=provider)
            raise ValueError(error_msg)

        logger.info(
            "environment_variables_validated",
            status="success",
            provider=provider
        )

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
    def get_model_provider(cls) -> str:
        """
        Get the configured model provider.
        
        Returns:
            Provider name (openai, gemini, deepseek, anthropic)
        """
        return cls.get("MODEL_PROVIDER", cls.OPTIONAL_VARS["MODEL_PROVIDER"]).lower()

    @classmethod
    def get_model_name(cls) -> str:
        """
        Get the configured model name for the current provider.
        Falls back to legacy OPENAI_MODEL_NAME for backward compatibility.
        
        Returns:
            Model name string
        """
        # Try new unified MODEL_NAME first
        model_name = cls.get("MODEL_NAME", cls.OPTIONAL_VARS["MODEL_NAME"])
        # Fall back to legacy OPENAI_MODEL_NAME if MODEL_NAME is default
        if model_name == cls.OPTIONAL_VARS["MODEL_NAME"]:
            legacy_name = cls.get("OPENAI_MODEL_NAME", None)
            if legacy_name:
                return legacy_name
        return model_name

    @classmethod
    def get_model_temperature(cls) -> Optional[float]:
        """
        Get the configured model temperature.
        
        Returns:
            Temperature as float, or None if not set
        """
        temp_str = cls.get("MODEL_TEMPERATURE", cls.OPTIONAL_VARS["MODEL_TEMPERATURE"])
        if temp_str is None or temp_str == "":
            return None
        try:
            return float(temp_str)
        except (ValueError, TypeError):
            logger.warning("invalid_temperature_value", value=temp_str, defaulting_to=None)
            return None

    @classmethod
    def get_api_key(cls, provider: Optional[str] = None) -> str:
        """
        Get the API key for the specified provider or current configured provider.
        
        Args:
            provider: Optional provider name. If None, uses configured provider.
            
        Returns:
            API key string
        """
        if provider is None:
            provider = cls.get_model_provider()
        
        provider_lower = provider.lower()
        
        if provider_lower == "openai":
            return cls.get("OPENAI_API_KEY")
        elif provider_lower == "gemini":
            return cls.get("GOOGLE_API_KEY")
        elif provider_lower == "deepseek":
            return cls.get("DEEPSEEK_API_KEY")
        elif provider_lower == "anthropic":
            return cls.get("ANTHROPIC_API_KEY")
        else:
            # Default to OpenAI for backward compatibility
            return cls.get("OPENAI_API_KEY")

    @classmethod
    def get_firecrawl_api_key(cls) -> str:
        """Get Firecrawl API key."""
        return cls.get("FIRECRAWL_API_KEY")

    @classmethod
    def get_log_level(cls) -> str:
        """Get log level with default."""
        return cls.get("LOG_LEVEL", cls.OPTIONAL_VARS["LOG_LEVEL"])

    # Legacy methods for backward compatibility
    @classmethod
    def get_openai_api_key(cls) -> str:
        """Get OpenAI API key (legacy method)."""
        return cls.get("OPENAI_API_KEY")

    @classmethod
    def get_openai_model_name(cls) -> str:
        """Get OpenAI model name with default (legacy method)."""
        return cls.get_model_name()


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

