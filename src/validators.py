"""Consistency validation module for AHP comparisons."""

from typing import Dict, Optional

import ahpy
import pandas as pd

from .config import CONSISTENCY_THRESHOLD, PRECISION, RANDOM_INDEX


def consistency_check(df: pd.DataFrame, display_name: str) -> ahpy.Compare:
    """
    Perform consistency check on a comparison matrix.

    Args:
        df: DataFrame containing pairwise comparison values
        display_name: Display name for the comparison set

    Returns:
        ahpy.Compare object with calculated consistency ratio and weights
    """
    risk_comparisons = {}

    # Convert DataFrame to dictionary format for ahpy
    for i in range(1, len(df)):
        for j in range(i):
            if i != j:
                risk_comparisons[(df.index[i], df.columns[j])] = df.iloc[i, j]

    return ahpy.Compare(
        name=display_name,
        comparisons=risk_comparisons,
        precision=PRECISION,
        random_index=RANDOM_INDEX,
    )


def print_consistency_result(
    identifier: str, cr: Optional[float], passed: bool
) -> None:
    """Print formatted consistency check result."""
    status = "passed" if passed else "failed"
    threshold_symbol = ">=" if not passed else "<"
    print(
        f"{identifier} CR: {cr} ({threshold_symbol} {CONSISTENCY_THRESHOLD}) -> {status}"
    )


def validate_individual_matrices(
    dataframes: Dict[str, pd.DataFrame], display_name: str
) -> None:
    """
    Validate consistency of individual comparison matrices.

    Args:
        dataframes: Dictionary of file paths to DataFrames
        display_name: Display name for the criteria
    """
    for file_path, df in dataframes.items():
        comparison = consistency_check(df, display_name)

        if comparison.consistency_ratio is not None:
            passed = comparison.consistency_ratio < CONSISTENCY_THRESHOLD
            print_consistency_result(file_path, comparison.consistency_ratio, passed)
