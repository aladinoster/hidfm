"""Data validation utilities."""

import polars as pl


def validate_dataframe(df: pl.DataFrame) -> bool:
    """
    Perform basic validation on a DataFrame.

    Args:
        df: Polars DataFrame to validate

    Returns:
        True if valid, raises exception otherwise
    """
    if df is None or df.shape[0] == 0:
        raise ValueError("DataFrame is empty or None")
    return True
