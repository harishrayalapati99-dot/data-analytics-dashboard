import pandas as pd
from config import DATA_PATH
from logger import get_logger

logger = get_logger()

def load_data():
    logger.info("Loading data")
    df = pd.read_csv(DATA_PATH, parse_dates=["date"])
    logger.info(f"Loaded data shape: {df.shape}")
    return df
