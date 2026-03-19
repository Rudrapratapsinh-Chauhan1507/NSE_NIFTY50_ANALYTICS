import requests
import time

HEADERS = {
    "User-Agent" : "Mozilla/5.0",
    "Accept" : "*/*",
    "X-Requested-With" : "XMLHttpRequest",
    "Referer" : "https://www.nseindia.com/all-reports"
}

SESSION = requests.Session()

def warm_up_session(log):
    try:
        SESSION.get("https://www.nseindia.com", headers=HEADERS, timeout=15)
        SESSION.get("https://www.nseindia.com/all-reports", headers=HEADERS, timeout=15)
        log.info("Session warmed up")
        time.sleep(1.5)
    except Exception as e:
        log.warning(f"Warm-up failed: {e}")