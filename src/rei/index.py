import pandas as pd
from .compute import compute_retained_earnings_change
from .normalize import normalize_series, smooth_series_ema


def build_retained_earnings_index(df: pd.DataFrame) -> pd.DataFrame:
    """
    Full pipeline:
    1) compute ΔRE
    2) normalize
    3) smooth
    4) produce index level
    """
    df = compute_retained_earnings_change(df)
    df = normalize_series(df, "re_change")
    df = smooth_series_ema(df, "re_change_normalized", span=4)
    df["rei_level"] = df["re_change_normalized_ema"] * 100
    return df
