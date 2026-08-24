# src/ingestion/equity_statement_parser.py

import re
from bs4 import BeautifulSoup

def extract_retained_earnings_from_equity_statement(html: str):
    """
    Fallback parser:
    Extracts the earliest retained earnings value from the Statement of Shareholders' Equity.
    Works for banks (GS) and industrials.
    """

    soup = BeautifulSoup(html, "html.parser")

    # Find all tables – equity statement is usually one of them
    tables = soup.find_all("table")
    if not tables:
        return None

    retained_earnings_patterns = [
        re.compile(r"retained\s+earnings", re.I),
        re.compile(r"accumulated\s+deficit", re.I),
        re.compile(r"retained\s+earnings\s*\(deficit\)", re.I),
    ]

    for table in tables:
        rows = table.find_all("tr")
        for row in rows:
            cells = row.find_all(["td", "th"])
            if not cells:
                continue

            row_text = " ".join(cell.get_text(" ", strip=True) for cell in cells)

            # Look for retained earnings row
            if any(p.search(row_text) for p in retained_earnings_patterns):

                # Extract numeric values from the row
                numeric_values = []
                for cell in cells:
                    text = cell.get_text(" ", strip=True)
                    # Match numbers like 123,456 or (123,456)
                    num_match = re.findall(r"\(?-?\$?\d[\d,]*\)?", text)
                    numeric_values.extend(num_match)

                if numeric_values:
                    # Clean first numeric value (earliest period)
                    val = numeric_values[0]
                    val = val.replace("$", "").replace(",", "")
                    if val.startswith("(") and val.endswith(")"):
                        val = "-" + val[1:-1]
                    try:
                        return float(val)
                    except ValueError:
                        continue

    return None
