import pandas as pd


def compute_retained_earnings_change(df: pd.DataFrame, periods: int = 1) -> pd.DataFrame:
    """
    Compute change in retained earnings over a given number of periods.
    """
    df = df.copy()
    df["re_change"] = df["retained_earnings"].diff(periods)
    return df
