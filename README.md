# REST API Caller & CSV Data Exporter

## 📖 Project Overview
A production-ready Python application designed to seamlessly interface with external RESTful APIs, extract targeted user data, and export the processed information into a structured CSV format. Built with clean architecture principles, this project demonstrates robust error handling, transient fault tolerance (retry logic), and centralized logging. It serves as a highly reliable foundation for data engineering and lightweight ETL (Extract, Transform, Load) pipelines.

## ✨ Features
* **Robust API Integration:** Utilizes the `requests` library with configured `HTTPAdapter` sessions to handle network timeouts and automatically retry failed requests (e.g., 429 Too Many Requests, 5xx Server Errors).
* **Graceful Exception Handling:** Implements comprehensive `try-except` blocks to prevent unexpected crashes, capturing DNS failures, timeouts, and bad HTTP status codes safely.
* **Structured Data Export:** Parses complex JSON payloads and safely extracts targeted data before exporting it to a UTF-8 encoded CSV file, ensuring cross-platform compatibility and preventing data corruption.
* **Production-Grade Logging:** Features a centralized logging module that writes structured, timestamped execution traces to both the terminal and a persistent `app.log` file.
* **Clean Architecture:** Strict separation of concerns across configuration (`config.py`), network logic (`api_service.py`), file I/O operations (`csv_service.py`), and main orchestration (`main.py`).

## 🛠️ Technologies Used
* **Language:** Python 3.x
* **Core Dependencies:** 
  * `requests` (HTTP communication)
  * `urllib3` (Advanced retry strategies)
  * `csv` (Standard Library, data serialization)
  * `logging` (Standard Library, system telemetry)

## 🚀 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/rest-api-caller.git
   cd rest-api-caller
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   * **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   * **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## ⚙️ How to Run

Execute the main orchestration script from your terminal:

```bash
python main.py
```

Once execution completes, check the `data/` directory for the exported CSV artifact, and the `logs/` directory for the detailed execution trace.

## 📁 Folder Structure

```text
rest-api-caller/
├── data/                  # Contains the exported CSV data artifacts
│   └── users_export.csv
├── logs/                  # Stores persistent application execution logs
│   └── app.log
├── api_service.py         # Handles HTTP requests, retries, and network errors
├── config.py              # Centralized environment configurations (URLs, timeouts)
├── csv_service.py         # Encapsulates CSV serialization and file I/O
├── logger.py              # Configuration for the global logging instance
├── main.py                # Main execution script and process orchestrator
└── requirements.txt       # Locked project dependencies for reproducibility
```

## 📊 Sample Output

### Terminal Execution:
```text
Fetching users...
Saving CSV...
Success! 10 records saved.
```

### Generated CSV File (`data/users_export.csv`):
```csv
id,name,email
1,Leanne Graham,Sincere@april.biz
2,Ervin Howell,Shanna@melissa.tv
3,Clementine Bauch,Nathan@yesenia.net
```
