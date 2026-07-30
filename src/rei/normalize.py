import pandas as pd


def normalize_series(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """
    Min-max normalize a column to [0, 1].
    """
    df = df.copy()
    min_val = df[column].min()
    max_val = df[column].max()
    df[f"{column}_normalized"] = (
        (df[column] - min_val) / (max_val - min_val)
        if max_val != min_val else 0.0
    )
    return df


def smooth_series_ema(df: pd.DataFrame, column: str, span: int = 4) -> pd.DataFrame:
    """
    Apply EMA smoothing to a column.
    """
    df = df.copy()
    df[f"{column}_ema"] = df[column].ewm(span=span, adjust=False).mean()
    return df
