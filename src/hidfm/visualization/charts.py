"""Chart creation functions using Plotly."""

from typing import Optional

import plotly.express as px
import polars as pl


def create_scatter_plot(
    df: pl.DataFrame,
    x: str,
    y: str,
    title: Optional[str] = None,
    color: Optional[str] = None,
) -> px.scatter:
    """
    Create a scatter plot using Plotly.

    Args:
        df: Input DataFrame
        x: Column for x-axis
        y: Column for y-axis
        title: Plot title
        color: Column for color coding

    Returns:
        Plotly figure object
    """
    # Convert Polars to Pandas for Plotly compatibility
    df_pandas = df.to_pandas()

    return px.scatter(
        df_pandas,
        x=x,
        y=y,
        title=title or f"{y} vs {x}",
        color=color,
        hover_data=df_pandas.columns,
    )
