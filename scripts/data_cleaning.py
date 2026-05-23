import pandas as pd
import os
import logging
from datetime import datetime

# === Setup logging ===
log_file = f"../logs/data_cleaning_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ===Define paths ===
RAW_DATA_DIR = "../raw_data"
CLEANED_DATE_DIR = "../cleaned_data"

# === Step 1: Load CSV ===
def load_data(file_path):
    try:
        df = pd.read_csv(file_path, encoding='utf-8')
        logging.info("Loaded file: {file_path} with shape {df.shape}")
        return df
    except UnicodeDecodeError:
        # retry with different encoding
        df = pd.read_csv(file_path, encoding='ISO-8859-1')
        return df
    except Exception as e:
        logging.error(f"Error loading  {file_path}: {e}")
        return None
    
# === step 2: Inspect basic info ===
def inspect_data(df):
    print("\n-- DATA PREVIEW--")
    print(df.head(3))
    print("\n-- DATA INFO")
    print(df.info())
    print("\n-- MISSING VALUES--")
    print(df.isnull().sum())

# === Main Execution ===
if __name__ == "__main__":
    raw_files = [f for f in os.listdir(RAW_DATA_DIR) if f.endswith(".csv")]
    for file_name in raw_files:
        file_path = os.path.join(RAW_DATA_DIR, file_name)
        df = load_data(file_path)
        if df is not None:
            inspect_data(df)