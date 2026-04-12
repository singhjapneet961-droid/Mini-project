from pathlib import Path

# Base directory (root of project)
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directories
DATA_DIR = BASE_DIR / "data"
PROCESSED_DIR = DATA_DIR / "processed"

# Ensure processed directory exists
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# File paths
UNPROCESSED_DATA_PATH = DATA_DIR / "unprocessed_data.txt"
PROCESSED_DATA_PATH = PROCESSED_DIR / "processed.txt"
SUMMARY_DATA_PATH = PROCESSED_DIR / "summary.txt"

# Stopwords
STOPWORDS = {
    "a","an","the","is","are","was","were","to","of","and","in","on",
    "for","with","this","that","it","as","by","at","from"
}

