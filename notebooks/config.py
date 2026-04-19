import os

DATA_ROOT_DIR = "../data"

# data/raw directory
RAW_ROOT_DIR = os.path.join(DATA_ROOT_DIR, "raw")
RAW_FILENAME = 'input.csv'
RAW_FILE_PATH = os.path.join(RAW_ROOT_DIR, RAW_FILENAME)

# download dataset
DOWNLOAD_OUTPUT_DIR = RAW_ROOT_DIR
DOWNLOAD_OUTPUT_PATH = RAW_FILE_PATH
