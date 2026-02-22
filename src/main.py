"""Main entry point for AHP Risk Analysis Tool."""

from .ahp_core import create_criteria
from .config import AHP_WEIGHTS_RESULT_PATH, SKELETON_PATH
from .data_loader import load_skeleton, save_weights


def main() -> None:
    """Main execution function."""
    print("=" * 50)
    print("AHP Risk Analysis Tool")
    print("=" * 50)

    print("\nLoading AHP structure...")
    skeleton = load_skeleton(SKELETON_PATH)

    print("\nProcessing criteria...")
    comparisons = []

    for criteria_config in skeleton:
        comparison = create_criteria(criteria_config)
        if comparison is not None:
            comparisons.append(comparison)

    print("\nSaving results...")
    save_weights(comparisons, AHP_WEIGHTS_RESULT_PATH)

    print("=" * 50)
    print("Analysis completed successfully!")
    print("=" * 50)


if __name__ == "__main__":
    main()
