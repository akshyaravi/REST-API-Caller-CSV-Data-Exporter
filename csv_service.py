import csv
import logging
import os
from typing import List, Dict, Any

# Configure a module-level logger
logger = logging.getLogger(__name__)

class CSVExporter:
    """
    A service class responsible for exporting data to CSV format.
    Ensures correct encoding, header alignment, and safe file operations.
    """
    
    def __init__(self, output_dir: str = "data") -> None:
        """
        Initializes the CSVExporter.
        
        Args:
            output_dir (str): The directory where CSV files will be saved.
        """
        self.output_dir = output_dir
        
    def export_users(self, filename: str, users: List[Dict[str, Any]]) -> bool:
        """
        Exports a list of user dictionaries to a CSV file.
        Extracts only specific fields: 'id', 'name', and 'email'.
        
        Args:
            filename (str): The name of the output CSV file.
            users (List[Dict[str, Any]]): The raw list of user data from the API.
            
        Returns:
            bool: True if export was successful, False otherwise.
        """
        if not users:
            logger.warning("No user data provided to export.")
            return False
            
        # 1. Prepare the output path
        os.makedirs(self.output_dir, exist_ok=True)
        filepath = os.path.join(self.output_dir, filename)
        
        # Define the exact column headers we want to save
        fieldnames = ['id', 'name', 'email']
        
        try:
            logger.info(f"Starting CSV export to: {filepath}")
            
            # 2. Open file safely with UTF-8 encoding
            # newline='' is required in Windows to prevent double-spacing of rows
            with open(filepath, mode='w', encoding='utf-8', newline='') as csvfile:
                
                # 3. Initialize DictWriter
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                # 4. Write the header row
                writer.writeheader()
                
                # 5. Process and write data
                for user in users:
                    # Extract only the specified fields, providing a fallback empty string if missing
                    row = {
                        'id': user.get('id', ''),
                        'name': user.get('name', ''),
                        'email': user.get('email', '')
                    }
                    writer.writerow(row)
                    
            logger.info(f"Successfully exported {len(users)} records to {filepath}")
            return True
            
        except IOError as io_err:
            # 6. Handle specific file write exceptions (e.g., permissions, disk full)
            logger.error(f"File system error occurred while writing to {filepath}: {io_err}")
            return False
        except Exception as e:
            # Catch-all for any other unexpected issues during the parsing/writing process
            logger.error(f"An unexpected error occurred during CSV export: {e}")
            return False
