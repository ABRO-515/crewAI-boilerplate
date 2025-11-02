import requests
from crewai_tools import BaseTool
from typing import Any
import structlog

logger = structlog.get_logger(__name__)


class APIFetchTool(BaseTool):
    """
    APIFetchTool is a tool that fetches data from a specified API endpoint.
    This can be used to integrate external data sources into your agent's workflow.
    """

    name: str = "API Fetch Tool"
    description: str = (
        "Fetches data from a given API endpoint and returns the response. "
        "Useful for integrating external data sources into the agent's workflow."
    )

    def __init__(self, api_url: str, timeout: int = 30):
        """
        Initializes the API Fetch Tool with the base API URL.

        Args:
            api_url: The base URL for the API
            timeout: Request timeout in seconds (default: 30)
        """
        super().__init__()
        self.api_url = api_url
        self.timeout = timeout

    def _run(self, endpoint: str) -> Any:
        """
        Makes a GET request to the specified API endpoint and returns the response.

        Parameters:
        - endpoint: The API endpoint to fetch data from (appended to the base URL).

        Returns:
        The JSON response from the API or an error message string.
        """
        full_url = f"{self.api_url}/{endpoint}".rstrip("/")
        
        logger.info("api_request_initiated", url=full_url, endpoint=endpoint)
        
        try:
            response = requests.get(full_url, timeout=self.timeout)
            response.raise_for_status()  # Raise exception for bad status codes
            
            result = response.json()
            logger.info("api_request_successful", url=full_url, status_code=response.status_code)
            return result
            
        except requests.exceptions.Timeout:
            error_msg = f"Request to {full_url} timed out after {self.timeout} seconds"
            logger.error("api_request_timeout", url=full_url, timeout=self.timeout)
            return error_msg
            
        except requests.exceptions.RequestException as e:
            error_msg = f"Failed to fetch data from {full_url}: {str(e)}"
            logger.error("api_request_failed", url=full_url, error=str(e), exc_info=True)
            return error_msg
            
        except ValueError as e:
            error_msg = f"Invalid JSON response from {full_url}: {str(e)}"
            logger.error("api_response_parse_error", url=full_url, error=str(e))
            return error_msg
            
        except Exception as e:
            error_msg = f"Unexpected error fetching data from {full_url}: {str(e)}"
            logger.error("api_request_unexpected_error", url=full_url, error=str(e), exc_info=True)
            return error_msg
