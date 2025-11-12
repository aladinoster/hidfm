"""Data transformation functions."""

import polars as pl


def pivot_data(
    df: pl.DataFrame, index: str, columns: str, values: str
) -> pl.DataFrame:
    """
    Pivot data for reshaping.

    Args:
        df: Input DataFrame
        index: Column to use as index
        columns: Column to pivot
        values: Column with values to aggregate

    Returns:
        Pivoted DataFrame
    """
    return df.pivot(index=index, columns=columns, values=values)
