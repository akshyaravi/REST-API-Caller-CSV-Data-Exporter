import logging
import os
from config import config

def setup_logger() -> logging.Logger:
    """
    Sets up and configures a centralized logger for the application.
    It writes structured logs with timestamps to both the console and a file.
    
    Returns:
        logging.Logger: A configured, reusable logger instance.
    """
    # 1. Initialize a named logger instance
    logger = logging.getLogger("REST_API_App")
    
    # 2. Set the global log level dynamically from config.py (defaults to INFO)
    log_level = getattr(logging, config.LOG_LEVEL.upper(), logging.INFO)
    logger.setLevel(log_level)
    
    # Prevent adding handlers multiple times if this module is imported in multiple files
    if logger.hasHandlers():
        return logger

    # 3. Define the Log Format (includes Timestamp, Level, and the Message)
    formatter = logging.Formatter(
        fmt="[%(asctime)s] - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # 4. Create and attach a File Handler (Saves logs to logs/app.log)
    log_file_path = os.path.join(config.LOG_DIR, "app.log")
    file_handler = logging.FileHandler(log_file_path, encoding='utf-8')
    file_handler.setLevel(log_level)       # Records INFO, WARNING, ERROR, CRITICAL
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # 5. Create and attach a Stream Handler (Prints logs to the terminal/console)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)    # Also prints INFO, WARNING, ERROR, CRITICAL
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    return logger

# Export a reusable singleton logger instance
app_logger = setup_logger()
