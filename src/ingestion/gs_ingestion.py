from ingestion.sec_api import fetch_companyfacts
from ingestion.equity_statement_parser import extract_retained_earnings_from_equity_statement

GS_CIK = "0000886982"

RE_TAGS = [
    "RetainedEarnings",
    "AccumulatedDeficit",
    "RetainedEarningsAccumulatedDeficit",
]

def load_gs_companyfacts():
    return fetch_companyfacts(GS_CIK)

def extract_retained_earnings(facts: dict):
    us_gaap = facts.get("facts", {}).get("us-gaap", {})
    re_data = {}

    for tag in RE_TAGS:
        if tag in us_gaap:
            usd_series = us_gaap[tag].get("units", {}).get("USD", [])
            if usd_series:
                re_data[tag] = usd_series

    return re_data

def fallback_extract_gs_retained_earnings(facts: dict):
    """
    Pull the equity statement HTML from the filing and parse retained earnings.
    """

    # CompanyFacts includes filing accession numbers
    # We locate the most recent 10-K or 10-Q
    filings = facts.get("facts", {}).get("us-gaap", {})
    accns = set()

    for tag in filings.values():
        units = tag.get("units", {}).get("USD", [])
        for point in units:
            if "accn" in point:
                accns.add(point["accn"])

    if not accns:
        return None

    # Pick the most recent accession number
    accn = sorted(accns)[-1]

    # Fetch full submission
    url = f"https://www.sec.gov/Archives/edgar/data/886982/{accn.replace('-', '')}/full-submission.txt"
    import requests
    from config.sec_headers import SEC_HEADERS

    resp = requests.get(url, headers=SEC_HEADERS)
    if resp.status_code != 200:
        return None

    html = resp.text

    return extract_retained_earnings_from_equity_statement(html)
