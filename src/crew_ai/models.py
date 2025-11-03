"""
Model Factory Module
--------------------
Provides a centralized factory for creating LLM instances from different providers.
Supports OpenAI, Gemini, DeepSeek, and other providers through a unified interface.

This module implements the Factory pattern to abstract model provider creation,
making it easy to switch between different LLM providers with minimal code changes.
"""

from abc import ABC, abstractmethod
from typing import Any, Optional, Dict, List
from enum import Enum
import structlog

logger = structlog.get_logger(__name__)


class ModelProvider(str, Enum):
    """
    Enumeration of supported model providers.
    """
    OPENAI = "openai"
    GEMINI = "gemini"
    DEEPSEEK = "deepseek"
    ANTHROPIC = "anthropic"


class BaseModelFactory(ABC):
    """
    Abstract base class for model factory implementations.
    This follows the Factory pattern and Strategy pattern for provider abstraction.
    """
    
    @abstractmethod
    def create_llm(
        self,
        model_name: str,
        temperature: Optional[float] = None,
        **kwargs: Any
    ) -> Any:
        """
        Create an LLM instance for the specific provider.
        
        Args:
            model_name: Name of the model to use
            temperature: Temperature setting for the model
            **kwargs: Additional provider-specific parameters
            
        Returns:
            An LLM instance compatible with LangChain
        """
        pass
    
    @abstractmethod
    def get_required_env_vars(self) -> List[str]:
        """
        Get the list of required environment variables for this provider.
        
        Returns:
            List of required environment variable names
        """
        pass


class OpenAIModelFactory(BaseModelFactory):
    """
    Factory for creating OpenAI-compatible LLM instances.
    """
    
    def create_llm(
        self,
        model_name: str,
        temperature: Optional[float] = None,
        api_key: Optional[str] = None,
        **kwargs: Any
    ) -> Any:
        """
        Create an OpenAI ChatOpenAI instance.
        
        Args:
            model_name: OpenAI model name (e.g., 'gpt-4o', 'gpt-4o-mini')
            temperature: Model temperature (0.0-2.0)
            api_key: OpenAI API key (if not provided, uses environment variable)
            **kwargs: Additional OpenAI-specific parameters
            
        Returns:
            ChatOpenAI instance
        """
        from langchain_openai import ChatOpenAI
        
        llm_params: Dict[str, Any] = {
            "model": model_name,
        }
        
        if api_key:
            llm_params["openai_api_key"] = api_key
        
        if temperature is not None:
            llm_params["temperature"] = temperature
            
        # Merge any additional kwargs
        llm_params.update(kwargs)
        
        logger.info(
            "creating_openai_llm",
            model=model_name,
            temperature=temperature
        )
        
        return ChatOpenAI(**llm_params)
    
    def get_required_env_vars(self) -> List[str]:
        return ["OPENAI_API_KEY"]


class GeminiModelFactory(BaseModelFactory):
    """
    Factory for creating Google Gemini-compatible LLM instances.
    """
    
    def create_llm(
        self,
        model_name: str,
        temperature: Optional[float] = None,
        api_key: Optional[str] = None,
        **kwargs: Any
    ) -> Any:
        """
        Create a Gemini ChatGoogleGenerativeAI instance.
        
        Args:
            model_name: Gemini model name (e.g., 'gemini-pro', 'gemini-1.5-pro')
            temperature: Model temperature (0.0-2.0)
            api_key: Google API key (if not provided, uses environment variable)
            **kwargs: Additional Gemini-specific parameters
            
        Returns:
            ChatGoogleGenerativeAI instance
        """
        try:
            from langchain_google_genai import ChatGoogleGenerativeAI
        except ImportError:
            raise ImportError(
                "langchain-google-genai is required for Gemini support. "
                "Install it with: pip install langchain-google-genai"
            )
        
        llm_params: Dict[str, Any] = {
            "model": model_name,
        }
        
        if api_key:
            llm_params["google_api_key"] = api_key
        
        if temperature is not None:
            llm_params["temperature"] = temperature
            
        # Merge any additional kwargs
        llm_params.update(kwargs)
        
        logger.info(
            "creating_gemini_llm",
            model=model_name,
            temperature=temperature
        )
        
        return ChatGoogleGenerativeAI(**llm_params)
    
    def get_required_env_vars(self) -> List[str]:
        return ["GOOGLE_API_KEY"]


class DeepSeekModelFactory(BaseModelFactory):
    """
    Factory for creating DeepSeek-compatible LLM instances.
    DeepSeek uses OpenAI-compatible API, so we can leverage ChatOpenAI with custom base URL.
    """
    
    def create_llm(
        self,
        model_name: str,
        temperature: Optional[float] = None,
        api_key: Optional[str] = None,
        **kwargs: Any
    ) -> Any:
        """
        Create a DeepSeek ChatOpenAI instance with custom base URL.
        
        Args:
            model_name: DeepSeek model name (e.g., 'deepseek-chat', 'deepseek-coder')
            temperature: Model temperature (0.0-2.0)
            api_key: DeepSeek API key (if not provided, uses environment variable)
            **kwargs: Additional DeepSeek-specific parameters
            
        Returns:
            ChatOpenAI instance configured for DeepSeek
        """
        from langchain_openai import ChatOpenAI
        
        llm_params: Dict[str, Any] = {
            "model": model_name,
            "base_url": "https://api.deepseek.com",
        }
        
        if api_key:
            llm_params["openai_api_key"] = api_key
        
        if temperature is not None:
            llm_params["temperature"] = temperature
            
        # Merge any additional kwargs
        llm_params.update(kwargs)
        
        logger.info(
            "creating_deepseek_llm",
            model=model_name,
            temperature=temperature
        )
        
        return ChatOpenAI(**llm_params)
    
    def get_required_env_vars(self) -> List[str]:
        return ["DEEPSEEK_API_KEY"]


class AnthropicModelFactory(BaseModelFactory):
    """
    Factory for creating Anthropic Claude-compatible LLM instances.
    """
    
    def create_llm(
        self,
        model_name: str,
        temperature: Optional[float] = None,
        api_key: Optional[str] = None,
        **kwargs: Any
    ) -> Any:
        """
        Create an Anthropic ChatAnthropic instance.
        
        Args:
            model_name: Anthropic model name (e.g., 'claude-3-5-sonnet-20241022', 'claude-3-opus-20240229')
            temperature: Model temperature (0.0-1.0)
            api_key: Anthropic API key (if not provided, uses environment variable)
            **kwargs: Additional Anthropic-specific parameters
            
        Returns:
            ChatAnthropic instance
        """
        try:
            from langchain_anthropic import ChatAnthropic
        except ImportError:
            raise ImportError(
                "langchain-anthropic is required for Anthropic support. "
                "Install it with: pip install langchain-anthropic"
            )
        
        llm_params: Dict[str, Any] = {
            "model_name": model_name,
        }
        
        if api_key:
            llm_params["anthropic_api_key"] = api_key
        
        if temperature is not None:
            llm_params["temperature"] = temperature
            
        # Merge any additional kwargs
        llm_params.update(kwargs)
        
        logger.info(
            "creating_anthropic_llm",
            model=model_name,
            temperature=temperature
        )
        
        return ChatAnthropic(**llm_params)
    
    def get_required_env_vars(self) -> List[str]:
        return ["ANTHROPIC_API_KEY"]


class ModelFactory:
    """
    Main factory class that routes model creation requests to the appropriate provider factory.
    Implements the Factory pattern with provider abstraction.
    """
    
    _factories: Dict[ModelProvider, BaseModelFactory] = {
        ModelProvider.OPENAI: OpenAIModelFactory(),
        ModelProvider.GEMINI: GeminiModelFactory(),
        ModelProvider.DEEPSEEK: DeepSeekModelFactory(),
        ModelProvider.ANTHROPIC: AnthropicModelFactory(),
    }
    
    @classmethod
    def create_llm(
        cls,
        provider: str | ModelProvider,
        model_name: str,
        temperature: Optional[float] = None,
        api_key: Optional[str] = None,
        **kwargs: Any
    ) -> Any:
        """
        Create an LLM instance for the specified provider.
        
        Args:
            provider: Provider name (openai, gemini, deepseek, anthropic) or ModelProvider enum
            model_name: Model name for the provider
            temperature: Model temperature setting
            api_key: API key for the provider (optional, can use env vars)
            **kwargs: Provider-specific additional parameters
            
        Returns:
            LLM instance compatible with LangChain
            
        Raises:
            ValueError: If provider is not supported
            ImportError: If required provider package is not installed
        """
        # Normalize provider to ModelProvider enum
        if isinstance(provider, str):
            try:
                provider_enum = ModelProvider(provider.lower())
            except ValueError:
                supported = ", ".join([p.value for p in ModelProvider])
                raise ValueError(
                    f"Unsupported provider: {provider}. "
                    f"Supported providers: {supported}"
                )
        else:
            provider_enum = provider
        
        # Get the appropriate factory
        factory = cls._factories.get(provider_enum)
        if not factory:
            raise ValueError(f"No factory registered for provider: {provider_enum}")
        
        # Create LLM with API key
        return factory.create_llm(
            model_name=model_name,
            temperature=temperature,
            api_key=api_key,
            **kwargs
        )
    
    @classmethod
    def get_factory(cls, provider: str | ModelProvider) -> BaseModelFactory:
        """
        Get the factory instance for a specific provider.
        
        Args:
            provider: Provider name or ModelProvider enum
            
        Returns:
            BaseModelFactory instance for the provider
        """
        if isinstance(provider, str):
            provider_enum = ModelProvider(provider.lower())
        else:
            provider_enum = provider
        
        factory = cls._factories.get(provider_enum)
        if not factory:
            supported = ", ".join([p.value for p in ModelProvider])
            raise ValueError(
                f"Unsupported provider: {provider_enum}. "
                f"Supported providers: {supported}"
            )
        
        return factory
    
    @classmethod
    def register_factory(
        cls,
        provider: ModelProvider,
        factory: BaseModelFactory
    ) -> None:
        """
        Register a custom factory for a provider.
        Useful for extending the system with new providers.
        
        Args:
            provider: ModelProvider enum value
            factory: Factory instance implementing BaseModelFactory
        """
        cls._factories[provider] = factory
        logger.info("registered_custom_factory", provider=provider.value)

