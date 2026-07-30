import sqlite3
from typing import Optional

from .edgar import lookup_cik, get_company_facts
from .xbrl import extract_retained_earnings_from_facts, pick_latest_retained_earnings


DB_PATH_DEFAULT = "rei.db"


def write_record(
    db_path: str,
    ticker: str,
    filing_date: str,
    period_end: str,
    retained_earnings: float,
    source: str,
    access_path: str,
):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO retained_earnings (
            ticker,
            filing_date,
            period_end,
            retained_earnings,
            source,
            access_path
        ) VALUES (?, ?, ?, ?, ?, ?)
        """,
        (ticker, filing_date, period_end, retained_earnings, source, access_path),
    )
    conn.commit()
    conn.close()


def ingest_ticker(ticker: str, db_path: str = DB_PATH_DEFAULT, limit: Optional[int] = None):
    cik = lookup_cik(ticker)
    facts = get_company_facts(cik)

    points = extract_retained_earnings_from_facts(facts)

    if not points:
        print(f"No retained earnings facts found for {ticker}")
        return

    # If limit is set, keep only the most recent N points
    if limit is not None:
        points = points[-limit:]

    for filed, end, value, source_tag in points:
        print(f"\nRetained earnings fact: filed={filed}, end={end}, value={value}, tag={source_tag}")
        write_record(
            db_path=db_path,
            ticker=ticker,
            filing_date=filed,
            period_end=end,
            retained_earnings=value,
            source=source_tag,
            access_path=str(cik),
        )


if __name__ == "__main__":
    print("Ingesting AAPL facts (JSON-based)...")
    ingest_ticker("AAPL", limit=10)
    print("Done.")
