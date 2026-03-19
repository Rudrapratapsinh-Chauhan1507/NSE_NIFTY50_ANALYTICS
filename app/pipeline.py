import os
import time
import pandas as pd
from tqdm import tqdm

from app.logger import setup_logger
from app.config import *
from app.api.session import warm_up_session
from app.api.downloader import download_zip
from app.processing.extractor import extract_csv
from app.processing.parser import extract_nifty_row
from app.processing.transformer import build_final_dataframe
from app.utils.dates import get_weekdays


def run_pipeline():
    log = setup_logger()

    log.info("Starting pipeline (Incremental Mode)...")

    warm_up_session(log)

    # Load existing dataset
    existing_dates = set()

    if os.path.exists(OUTPUT_FILE):
        try:
            df_old = pd.read_csv(OUTPUT_FILE)
            df_old["DATE"] = pd.to_datetime(df_old["DATE"])
            existing_dates = set(df_old["DATE"].dt.date)

            log.info(f"Loaded existing data: {len(df_old)} rows")
        except Exception as e:
            log.warning(f"Failed to read existing dataset: {e}")
            df_old = pd.DataFrame()
    else:
        df_old = pd.DataFrame()

    # Generate dates 
    all_dates = get_weekdays(START_DATE, END_DATE)

    # Skip already processed dates
    dates = [d for d in all_dates if d.date() not in existing_dates]

    log.info(f"Total dates        : {len(all_dates)}")
    log.info(f"Already processed  : {len(existing_dates)}")
    log.info(f"Remaining to fetch : {len(dates)}")

    if not dates:
        log.info("✅ No new data to process. Already up-to-date.")
        return

    # Process remaining dates
    rows = []

    for date in tqdm(dates):
        zip_bytes = download_zip(date, log)
        if not zip_bytes:
            continue

        name, raw = extract_csv(zip_bytes, date, EXTRACTED_DIR, log)
        if not raw:
            continue

        row = extract_nifty_row(raw, date)
        if row:
            rows.append(row)

        time.sleep(SLEEP_BETWEEN_REQUESTS)

    # Build new dataframe
    if not rows:
        log.warning("No new rows fetched.")
        return

    df_new = build_final_dataframe(rows)

    # Merge with old data
    if not df_old.empty:
        df_final = pd.concat([df_old, df_new], ignore_index=True)
    else:
        df_final = df_new

    # Remove duplicates (important)
    df_final.drop_duplicates(subset=["DATE"], keep="last", inplace=True)

    df_final.sort_values("DATE", inplace=True)
    df_final.reset_index(drop=True, inplace=True)

    # Save
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    df_final.to_csv(OUTPUT_FILE, index=False)

    log.info(f"✅ Saved: {OUTPUT_FILE}")
    log.info(f"Total rows: {len(df_final)} (Added: {len(df_new)})")