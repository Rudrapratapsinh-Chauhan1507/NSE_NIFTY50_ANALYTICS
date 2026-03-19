import time
from app.api.session import SESSION, HEADERS
from app.config import MAX_RETRIES

def build_api_url(date):
    date_str = date.strftime("%d-%b-%y")
    return("https://www.nseindia.com/api/reports"
        "?archives=%5B%7B%22name%22%3A%22CM%20-%20Bhavcopy%20(PR.zip)%22"
        "%2C%22type%22%3A%22archives%22%2C%22category%22%3A%22capital-market%22"
        "%2C%22section%22%3A%22equities%22%7D%5D"
        f"&date={date_str}&type=equities&mode=single")

def download_zip(date, log):
    url = build_api_url(date)

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            r = SESSION.get(url, headers=HEADERS, timeout=30)
            if r.status_code == 200 and "zip" in r.headers.get("Content-Type", "").lower():
                return r.content
            return None
        except Exception as e:
            log.warning(f"Retry {attempt}: {e}")
            time.sleep(2 ** attempt)

    return None