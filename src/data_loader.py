"""Data loading and preprocessing module."""

import json
import os
from typing import Dict, List

import pandas as pd


def get_rename_mapping(properties: List[Dict]) -> Dict[str, str]:
    """
    Create a mapping dictionary for renaming criteria.

    Args:
        properties: List of property dictionaries with 'name' and optional 'display_name'

    Returns:
        Dictionary mapping original names to display names
    """
    return {
        prop["name"]: prop.get("display_name") or prop["name"] for prop in properties
    }


def load_and_rename_csv(file_path: str, rename_mapping: Dict[str, str]) -> pd.DataFrame:
    """
    Load CSV file and rename columns/index based on mapping.

    Args:
        file_path: Path to CSV file
        rename_mapping: Dictionary for renaming

    Returns:
        Loaded and renamed DataFrame
    """
    df = pd.read_csv(file_path, index_col=0)
    df.rename(index=rename_mapping, columns=rename_mapping, inplace=True)
    return df


def load_comparison_matrices(
    folder: str, rename_mapping: Dict[str, str]
) -> Dict[str, pd.DataFrame]:
    """
    Load all CSV comparison matrices from a folder.

    Args:
        folder: Path to folder containing CSV files
        rename_mapping: Dictionary for renaming criteria

    Returns:
        Dictionary mapping file paths to DataFrames
    """
    dataframes = {}

    for filename in os.listdir(folder):
        if filename.endswith(".csv"):
            file_path = os.path.join(folder, filename)
            dataframes[file_path] = load_and_rename_csv(file_path, rename_mapping)

    return dataframes


def load_skeleton(file_path: str) -> List[Dict]:
    """
    Load AHP structure from JSON file.

    Args:
        file_path: Path to skeleton JSON file

    Returns:
        List of criteria configuration dictionaries
    """
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_weights(comparisons: List, output_path: str) -> None:
    """
    Save calculated weights to JSON file.

    Args:
        comparisons: List of ahpy.Compare objects
        output_path: Path to output JSON file
    """
    results = {}

    for comparison in comparisons:
        if comparison is not None:
            report = comparison.report(complete=False)
            results[report["name"]] = report["target_weights"]

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)

    print(f"\nResults saved to {output_path}")
