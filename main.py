import sys
from config import config
from logger import app_logger
from api_service import APIService
from csv_service import CSVExporter

def main():
    """
    The main execution orchestrator for the REST API Caller & CSV Data Exporter.
    """
    
    # 1. Initialize Services
    api_service = APIService(base_url=config.API_BASE_URL, timeout=config.API_TIMEOUT)
    csv_exporter = CSVExporter(output_dir=config.OUTPUT_DIR)
    
    # 2. Fetch Data from API
    print("Fetching users...")
    try:
        users_data = api_service.fetch_data('users')
        app_logger.info("API call successful")
    except Exception:
        print("Failed to fetch data from the API.")
        app_logger.error("Application aborted due to API failure.")
        sys.exit(1)
        
    if not users_data:
        print("No data found.")
        sys.exit(0)
        
    # 3. Export Data to CSV
    print("Saving CSV...")
    filename = "users_export.csv"
    
    success = csv_exporter.export_users(filename, users_data)
    
    # 4. Final Result Handling
    if success:
        app_logger.info(f"{len(users_data)} records exported")
        print(f"Success! {len(users_data)} records saved.")
    else:
        app_logger.error("Application encountered an issue during the CSV export phase.")
        print("Failed to save the CSV file.")
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        app_logger.critical(f"An unhandled fatal error occurred: {e}", exc_info=True)
        sys.exit(1)
