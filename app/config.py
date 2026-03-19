 # All constants & configs
from datetime import datetime, timedelta

OUTPUT_FILE = "data/output/nifty50_1year_dataset.csv"
EXTRACTED_DIR = "data/extracted_pd_csvs"

KEEP_EXTRACTED = True
SLEEP_BETWEEN_REQUESTS = 1.5
MAX_RETRIES = 3

END_DATE = datetime.today() - timedelta(days=1)
START_DATE = END_DATE - timedelta(days=365)

OUTPUT_COLS = [
    "DATE","MKT","SERIES","SYMBOL","SECURITY",
    "PREV_CL_PR","OPEN_PRICE","HIGH_PRICE","LOW_PRICE","CLOSE_PRICE",
    "NET_TRDVAL","NET_TRDQTY","IND_SEC","CORP_IND","TRADES",
    "HI_52_WK","LO_52_WK",
]