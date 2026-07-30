from dataclasses import dataclass
from typing import Optional
import pandas as pd


@dataclass
class RetainedEarningsRecord:
    period: pd.Timestamp
    retained_earnings: float
    symbol: Optional[str] = None


def load_retained_earnings_csv(path: str) -> pd.DataFrame:
    """
    Load retained earnings data from a CSV.

    Expected columns:
    - date
    - retained_earnings
    - symbol (optional)
    """
    df = pd.read_csv(path, parse_dates=["date"])
    df = df.rename(columns={"date": "period"})
    df = df.sort_values("period")
    return df
