"""Core AHP calculation logic."""

import os
from typing import Dict, List, Optional

import ahpy
import numpy as np
import pandas as pd

from .config import CONSISTENCY_THRESHOLD, DEFAULT_DISPLAY_NAME
from .data_loader import get_rename_mapping, load_comparison_matrices
from .validators import (
    consistency_check,
    print_consistency_result,
    validate_individual_matrices,
)


def merge_dataframes_geometric_mean(dataframes: List[pd.DataFrame]) -> pd.DataFrame:
    """
    Merge multiple DataFrames using geometric mean.

    Args:
        dataframes: List of DataFrames with identical structure

    Returns:
        Merged DataFrame with geometric mean values
    """
    if not dataframes:
        raise ValueError("Cannot merge empty list of DataFrames")

    # Stack all DataFrames
    stacked = np.stack([df.values for df in dataframes])

    # Calculate geometric mean: exp(mean(log(x)))
    geometric_mean = np.exp(np.mean(np.log(stacked), axis=0))

    # Convert back to DataFrame
    return pd.DataFrame(
        geometric_mean, columns=dataframes[0].columns, index=dataframes[0].index
    )


def create_criteria(data: Dict) -> Optional[ahpy.Compare]:
    """
    Recursively create AHP criteria hierarchy from configuration data.

    Args:
        data: Dictionary containing criteria configuration with keys:
              - name: Criteria name
              - display_name: Display name (optional)
              - folder: Path to comparison data
              - property: List of sub-criteria (optional)

    Returns:
        ahpy.Compare object representing the criteria, or None if invalid
    """
    # Extract configuration
    name = data.get("name") or DEFAULT_DISPLAY_NAME
    display_name = data.get("display_name") or name
    folder = data.get("folder")
    properties = data.get("property")

    # Validate folder
    if folder is None or not os.path.exists(folder):
        print(f"Folder not found: {folder}")
        return None

    # Validate properties
    if properties is None:
        return None

    # Create rename mapping
    rename_mapping = get_rename_mapping(properties)

    # Load all comparison matrices
    dataframes = load_comparison_matrices(folder, rename_mapping)

    if not dataframes:
        print(f"No CSV files found in {folder}")
        return None

    # Validate individual matrices
    validate_individual_matrices(dataframes, display_name)

    # Merge matrices using geometric mean
    merged_df = merge_dataframes_geometric_mean(list(dataframes.values()))

    # Check consistency of merged matrix
    comparison = consistency_check(merged_df, display_name)

    if comparison.consistency_ratio is not None:
        passed = comparison.consistency_ratio < CONSISTENCY_THRESHOLD
        print_consistency_result(name, comparison.consistency_ratio, passed)

    # Process sub-criteria recursively
    subcriteria = []

    for prop in properties:
        if prop.get("property") is not None:
            sub_comparison = create_criteria(prop)
            if sub_comparison is not None:
                subcriteria.append(sub_comparison)

    # Add children to hierarchy
    if subcriteria:
        comparison.add_children(subcriteria)

    return comparison
