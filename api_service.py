import logging
from typing import Optional, Dict, Any
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Configure a module-level logger
logger = logging.getLogger(__name__)

class APIService:
    """
    A service class for making HTTP requests to a REST API.
    It encapsulates timeout configurations, automatic retries for transient errors,
    and structured exception handling.
    """
    
    def __init__(self, base_url: str, timeout: int = 30, max_retries: int = 3) -> None:
        """
        Initializes the APIService.
        
        Args:
            base_url (str): The base URL of the API.
            timeout (int): The default timeout in seconds for API requests.
            max_retries (int): The maximum number of retry attempts for failed requests.
        """
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = self._create_session(max_retries)
        
    def _create_session(self, max_retries: int) -> requests.Session:
        """
        Creates and configures a requests Session with robust retry logic.
        
        Args:
            max_retries (int): Maximum retry attempts.
            
        Returns:
            requests.Session: A configured session object that automatically retries
                              on specific HTTP status codes.
        """
        session = requests.Session()
        
        # Configure the retry strategy
        retry_strategy = Retry(
            total=max_retries,
            backoff_factor=1,  # Wait 1s, 2s, 4s between retries
            status_forcelist=[429, 500, 502, 503, 504], # Retry on rate limits and common server errors
            allowed_methods=["HEAD", "GET", "OPTIONS"] 
        )
        
        adapter = HTTPAdapter(max_retries=retry_strategy)
        
        # Mount the adapter to handle both HTTP and HTTPS requests
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        return session
        
    def fetch_data(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Fetches data from the given API endpoint using an HTTP GET request.
        
        Args:
            endpoint (str): The API endpoint path (e.g., '/users').
            params (Optional[Dict[str, Any]]): Query parameters to include in the request.
            
        Returns:
            Dict[str, Any]: The parsed JSON response as a dictionary.
            
        Raises:
            requests.exceptions.HTTPError: If the server returns a 4xx or 5xx status code.
            requests.exceptions.ConnectionError: If a DNS or connection issue occurs.
            requests.exceptions.Timeout: If the request times out.
            requests.exceptions.RequestException: For any other unexpected request errors.
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        
        try:
            logger.info(f"Fetching data from: {url}")
            
            # Make the request. The session automatically handles retries for configured status codes.
            response = self.session.get(url, params=params, timeout=self.timeout)
            
            # Raise an HTTPError if the HTTP request returned an unsuccessful status code
            response.raise_for_status()
            
            return response.json()
            
        except requests.exceptions.HTTPError as http_err:
            logger.error(f"HTTP error occurred while fetching {url}: {http_err}")
            raise
        except requests.exceptions.ConnectionError as conn_err:
            logger.error(f"Connection error occurred while connecting to {url}: {conn_err}")
            raise
        except requests.exceptions.Timeout as timeout_err:
            logger.error(f"Timeout occurred during request to {url}: {timeout_err}")
            raise
        except requests.exceptions.RequestException as req_err:
            logger.error(f"An unexpected request error occurred for {url}: {req_err}")
            raise
