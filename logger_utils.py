import os
from datetime import datetime

LOG_FILE = "cric_intelligence.log"

def get_log_file_path() -> str:
    """Returns the absolute path to the log file."""
    # Place log in the same directory as this file
    dir_path = os.path.dirname(os.path.realpath(__file__))
    return os.path.join(dir_path, LOG_FILE)

def log_event(message: str) -> None:
    """
    Appends a timestamped message to the cric_intelligence.log file
    and prints it to the console.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_message = f"[{timestamp}] {message}"
    
    # Print to console
    print(formatted_message)
    
    # Append to file
    log_path = get_log_file_path()
    try:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(formatted_message + "\n")
    except Exception as e:
        print(f"Failed to write to log file: {e}")
