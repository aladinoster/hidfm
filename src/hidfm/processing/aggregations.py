"""Data aggregation functions."""

import polars as pl


def aggregate_data(
    df: pl.DataFrame, group_by: list[str], agg_expr: dict[str, str]
) -> pl.DataFrame:
    """
    Aggregate data by grouping columns.

    Args:
        df: Input DataFrame
        group_by: List of columns to group by
        agg_expr: Dictionary of aggregation expressions

    Returns:
        Aggregated DataFrame
    """
    return df.group_by(group_by).agg(
        [pl.col(col).alias(alias) for col, alias in agg_expr.items()]
    )
