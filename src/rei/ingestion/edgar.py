import requests

HEADERS = {
    "User-Agent": "retained-earnings-index/1.0 (brian.sullivan@example.com)",
    "Accept-Encoding": "gzip, deflate",
    "Host": "data.sec.gov"
}


def lookup_cik(ticker: str) -> int:
    """
    Minimal ticker→CIK mapping.
    Expand this as needed.
    """
    mapping = {
        "AAPL": 320193,
        # Add more tickers here
    }
    return mapping[ticker]


def get_company_facts(cik: int) -> dict:
    """
    Fetch SEC CompanyFacts JSON for a given CIK.
    This contains all machine-readable financial facts.
    """
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"
    resp = requests.get(url, headers=HEADERS)
    resp.raise_for_status()
    return resp.json()
