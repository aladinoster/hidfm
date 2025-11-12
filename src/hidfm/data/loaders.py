"""Data loaders for various formats."""

from pathlib import Path
from typing import Union

import polars as pl


def load_csv(path: Union[str, Path]) -> pl.DataFrame:
    """
    Load CSV file using Polars.

    Args:
        path: Path to CSV file

    Returns:
        Polars DataFrame
    """
    return pl.read_csv(path)


def load_parquet(path: Union[str, Path]) -> pl.DataFrame:
    """
    Load Parquet file using Polars.

    Args:
        path: Path to Parquet file

    Returns:
        Polars DataFrame
    """
    return pl.read_parquet(path)
