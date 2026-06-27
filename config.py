import os
import logging
from dataclasses import dataclass, field
from typing import Dict, Any

@dataclass
class AppConfig:
    """
    Application configuration for the REST API Caller & CSV Data Exporter.
    Loads configurations from environment variables with sensible defaults.
    """
    
    # API Configuration
    API_BASE_URL: str = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")
    API_TIMEOUT: int = int(os.getenv("API_TIMEOUT", "30"))
    
    # Output Configuration
    OUTPUT_DIR: str = os.getenv("OUTPUT_DIR", "data")
    
    # Logging Configuration
    LOG_DIR: str = os.getenv("LOG_DIR", "logs")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    def setup_directories(self) -> None:
        """Ensure that necessary directories exist."""
        os.makedirs(self.OUTPUT_DIR, exist_ok=True)
        os.makedirs(self.LOG_DIR, exist_ok=True)

# Instantiate a global config object to be imported across the project
config = AppConfig()
config.setup_directories()
