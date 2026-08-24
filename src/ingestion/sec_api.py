import requests
from config.sec_headers import SEC_HEADERS

SEC_BASE = "https://data.sec.gov/api/xbrl/companyfacts"

def fetch_companyfacts(cik: str) -> dict:
    url = f"{SEC_BASE}/CIK{cik}.json"
    resp = requests.get(url, headers=SEC_HEADERS, timeout=30)
    resp.raise_for_status()
    return resp.json()
