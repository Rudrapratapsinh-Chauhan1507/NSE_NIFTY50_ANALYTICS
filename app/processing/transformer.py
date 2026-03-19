import pandas as pd
from app.config import OUTPUT_COLS

def build_final_dataframe(rows):
    df = pd.DataFrame(rows)

    for col in OUTPUT_COLS:
        if col not in df.columns:
            df[col] = ""

    df = df[OUTPUT_COLS]

    numeric_cols = [
        "PREV_CL_PR","OPEN_PRICE","HIGH_PRICE","LOW_PRICE",
        "CLOSE_PRICE","NET_TRDVAL","NET_TRDQTY","TRADES",
        "HI_52_WK","LO_52_WK"
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    
    df["DATE"] = pd.to_datetime(df["DATE"])
    df.sort_values("DATE", inplace=True)

    return df