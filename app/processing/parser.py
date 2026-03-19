import pandas as pd
import io

def extract_nifty_row(raw_csv, date):
    df = pd.read_csv(io.BytesIO(raw_csv), dtype=str)

    df.columns = [c.strip().upper() for c in df.columns]

    df = df.map(lambda x: x.strip() if isinstance(x, str) else x)

    if "SECURITY" in df.columns:
        row = df[df["SECURITY"].str.upper() == "NIFTY 50"]
        if not row.empty:
            data = row.iloc[0].to_dict()
            data["DATE"] = date.strftime("%Y-%m-%d") #2026-03-18
            return data
    return None