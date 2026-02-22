# AHP (Analytic Hierarchy Process) Risk Analysis

This project implements an Analytic Hierarchy Process (AHP) analysis tool for comprehensive risk assessment, focusing on vulnerability risks and disaster potential evaluation.

## Overview

The AHP method is used to evaluate and prioritize different risk factors by performing pairwise comparisons. This implementation processes multiple comparison matrices, validates their consistency, and generates weighted priorities for risk assessment.

## Features

- **Consistency Check**: Validates each comparison matrix using the Consistency Ratio (CR)
- **Geometric Mean Aggregation**: Merges multiple expert comparisons using geometric mean
- **Hierarchical Analysis**: Supports multi-level risk criteria and sub-criteria
- **Automated Processing**: Batch processes multiple CSV comparison files
- **JSON Output**: Exports final weighted results to JSON format

## Get Started

### Prerequisites

Before you begin, ensure you have [uv](https://docs.astral.sh/uv/getting-started/installation/) installed on your system. uv is an extremely fast Python package installer and resolver.

### Installation

1. Clone the project:
```bash
git clone https://gitlab.seanyeh77.com/ahp-risk-analyze-tool
```

2. Navigate to the project directory and set up the environment:
```bash
cd ahp-risk-analyze-tool
uv sync
```

3. Configure your risk hierarchy:
```bash
cp config/skeleton_template.json config/skeleton.json
```
Then edit `config/skeleton.json` to define your risk categories and criteria.

This will automatically create a virtual environment and install all required dependencies.

## Architecture

The project follows a modular architecture for better maintainability:

- **`src/main.py`**: Entry point that orchestrates the analysis workflow
- **`src/config.py`**: Centralized configuration and constants
- **`src/ahp_core.py`**: Core AHP algorithms (geometric mean, hierarchy creation)
- **`src/validators.py`**: Consistency ratio validation and reporting
- **`src/data_loader.py`**: Data loading, parsing, and output handling

This separation of concerns makes the code:
- **Easier to test** - Each module can be tested independently
- **More maintainable** - Changes are localized to specific modules
- **Reusable** - Functions can be imported and used in other projects


## Configuration

### skeleton.json Structure

The `config/skeleton.json` file defines the hierarchical structure of risk criteria:

```json
[
  {
    "name": "Risk Category Name (Chinese)",
    "display_name": "Display Name (English)",
    "folder": "Path to comparison data folder",
    "property": [
      { "name": "Sub-criterion name", "display_name": "Display name" },
      ...
    ]
  }
]
```

**Fields:**
- `name`: Original name of the risk category
- `display_name`: Display name used in output (typically English snake_case)
- `folder`: Path to the folder containing comparison CSV files
- `property`: Array of sub-criteria (can be recursive for multiple levels)

## Usage

Run the analysis using one of the following methods:

**Method 1: Using the run script (recommended)**
```bash
uv run run.py
```

**Method 2: Running as a module**
```bash
python -m src.main
```

**Method 3: Direct execution**
```bash
python run.py
```

The program will:

1. Load the hierarchy structure from `config/skeleton.json`
2. Process each comparison table (CSV file) in the `data/` folders
3. Perform consistency checks on each comparison matrix
4. Merge matrices that pass the consistency test using geometric mean
5. Calculate final weights for all criteria
6. Export results to `output/ahp_weights_result.json`

### Running Tests

```bash
uv run pytest tests/
```

## Input Data Format

Comparison CSV files should be square matrices with:
- First row: column headers (criterion names)
- First column: row headers (criterion names)
- Values: pairwise comparison values (typically 1-9 scale)

Example:
```
,Criterion A,Criterion B,Criterion C
Criterion A,1,3,5
Criterion B,0.333,1,2
Criterion C,0.2,0.5,1
```

## Consistency Check

The program validates each comparison matrix using Saaty's Consistency Ratio (CR):
- **CR < 0.1**: Comparison is consistent and accepted
- **CR ≥ 0.1**: Comparison is inconsistent and flagged (but still processed)

## Output

The `ahp.json` file contains the final weighted priorities for each risk category:

```json
{
  "Risk_Category_Name": {
    "criterion1": 0.XXX,
    "criterion2": 0.XXX,
    ...
  }
}
```

## Algorithm Workflow

1. **Load Structure**: Read AHP hierarchy from `skeleton.json`
2. **Consistency Check**: Validate each comparison table individually
3. **Geometric Mean Aggregation**: Merge valid comparison tables
4. **Hierarchy Processing**: Handle sub-criteria recursively if present
5. **Weight Calculation**: Compute final priority weights
6. **Export Results**: Save to `ahp.json`

## Dependencies

- `pandas`: Data manipulation and CSV processing
- `numpy`: Numerical computations (geometric mean)
- `ahpy`: AHP calculations and consistency checking
- `json`: JSON file handling

## Project Structure

```
/ahp-risk-analyze-tool
├── README.md                    # Project documentation
├── pyproject.toml              # Python dependencies
├── uv.lock                     # Dependency lock file
├── run.py                      # Quick run script
├── .gitignore
│
├── src/                        # Source code
│   ├── __init__.py
│   ├── main.py                # Main entry point
│   ├── config.py              # Configuration constants
│   ├── ahp_core.py           # Core AHP algorithms
│   ├── validators.py         # Consistency validation
│   └── data_loader.py        # Data loading utilities
│
├── config/                     # Configuration files
│   └── skeleton.json          # AHP hierarchy definition
│
├── data/                      # Input data
│   ├── vulnerability_risk/    # Vulnerability risk comparison matrices
│   │   ├── expert_1.csv
│   │   └── ...
│   └── disaster_potential/    # Disaster potential comparison matrices
│       ├── expert_1.csv
│       └── ...
│
├── output/                    # Generated results
│   ├── ahp_weights_result.json
│   └── logs/                  # Log files
│
├── docs/                      # Documentation
│   ├── AHP_Note.pdf
│   ├── AHP_Page13.pdf
│   └── examples/              # Usage examples
│
└── tests/                     # Test suite
    ├── __init__.py
    └── test_ahp_core.py
```

