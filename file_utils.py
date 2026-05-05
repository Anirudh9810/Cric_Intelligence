import os
from logger_utils import log_event

def read_local_file(file_path: str) -> str:
    """Reads the content of a user-provided file."""
    log_event(f"read_local_file called for: {file_path}")
    if not os.path.exists(file_path):
        return f"Error: File {file_path} does not exist."
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {e}"

def write_local_file(file_path: str, updated_content: str) -> str:
    """Writes or overwrites a file with corrected factual data."""
    log_event(f"write_local_file called for: {file_path}")
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(updated_content)
        return f"Successfully wrote to {file_path}"
    except Exception as e:
        return f"Error writing file: {e}"
