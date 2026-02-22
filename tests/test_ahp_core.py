"""Tests for AHP core functionality."""

import pytest
import pandas as pd

from src.ahp_core import merge_dataframes_geometric_mean


class TestGeometricMean:
    """Test cases for geometric mean calculation."""

    def test_merge_two_identical_dataframes(self):
        """Test merging two identical DataFrames returns the same values."""
        df1 = pd.DataFrame([[1, 2], [3, 4]], columns=["A", "B"], index=["X", "Y"])
        df2 = pd.DataFrame([[1, 2], [3, 4]], columns=["A", "B"], index=["X", "Y"])

        result = merge_dataframes_geometric_mean([df1, df2])

        # Geometric mean returns float64, so convert expected to float for comparison
        expected = df1.astype(float)
        pd.testing.assert_frame_equal(result, expected)

    def test_merge_empty_list_raises_error(self):
        """Test that merging an empty list raises ValueError."""
        with pytest.raises(ValueError, match="Cannot merge empty list"):
            merge_dataframes_geometric_mean([])

    def test_geometric_mean_calculation(self):
        """Test that geometric mean is calculated correctly."""
        df1 = pd.DataFrame([[1, 4], [9, 16]], columns=["A", "B"], index=["X", "Y"])
        df2 = pd.DataFrame([[1, 16], [9, 4]], columns=["A", "B"], index=["X", "Y"])

        result = merge_dataframes_geometric_mean([df1, df2])

        # Geometric mean of (1,1) = 1, (4,16) = 8, (9,9) = 9, (16,4) = 8
        expected = pd.DataFrame(
            [[1.0, 8.0], [9.0, 8.0]], columns=["A", "B"], index=["X", "Y"]
        )

        pd.testing.assert_frame_equal(result, expected)


# Add more test classes as needed:
# - TestConsistencyCheck
# - TestDataLoader
# - TestValidators
