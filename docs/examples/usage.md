# Usage Examples

## Basic Usage

### Running a Complete Analysis

```bash
# From project root
python run.py
```

This will:
1. Load configuration from `config/skeleton.json`
2. Process all CSV files in `data/vulnerability_risk/` and `data/disaster_potential/`
3. Generate results in `output/ahp_weights_result.json`

## Custom Configuration

### Adding New Risk Categories

1. Create a new folder in `data/` directory:
```bash
mkdir data/environmental_risk
```

2. Add your comparison CSV files to the folder

3. Update `config/skeleton.json`:
```json
{
  "name": "環境風險",
  "display_name": "environmental_risk",
  "folder": "data/environmental_risk",
  "property": [
    { "name": "空氣污染", "display_name": "air_pollution" },
    { "name": "水污染", "display_name": "water_pollution" }
  ]
}
```

### Creating Comparison Matrices

Example CSV format for pairwise comparisons:

```csv
,criterion_a,criterion_b,criterion_c
criterion_a,1,3,5
criterion_b,0.333,1,2
criterion_c,0.2,0.5,1
```

**Scale interpretation:**
- 1: Equal importance
- 3: Moderate importance
- 5: Strong importance
- 7: Very strong importance
- 9: Extreme importance
- 2,4,6,8: Intermediate values

## Programmatic Usage

### Using as a Library

```python
from src.ahp_core import create_criteria, merge_dataframes_geometric_mean
from src.data_loader import load_skeleton, save_weights
from src.config import SKELETON_PATH, AHP_WEIGHTS_RESULT_PATH

# Load configuration
skeleton = load_skeleton(SKELETON_PATH)

# Process criteria
comparisons = []
for config in skeleton:
    comparison = create_criteria(config)
    if comparison:
        comparisons.append(comparison)

# Save results
save_weights(comparisons, AHP_WEIGHTS_RESULT_PATH)
```

### Custom Consistency Threshold

```python
from src import config

# Temporarily change threshold
config.CONSISTENCY_THRESHOLD = 0.15

# Run your analysis
# ...
```

## Reading Results

### Python

```python
import json

with open('output/ahp_weights_result.json', 'r', encoding='utf-8') as f:
    results = json.load(f)

# Access weights
vuln_weights = results['vulnerability_risk']
print(f"Highest risk: {max(vuln_weights, key=vuln_weights.get)}")
```

### Command Line

```bash
# Pretty print results
cat output/ahp_weights_result.json | python -m json.tool

# Extract specific category
jq '.vulnerability_risk' output/ahp_weights_result.json
```

## Troubleshooting

### Consistency Check Failures

If you see "CR: X.XXX -> failed", the comparison matrix is inconsistent:

1. Review the pairwise comparisons for logical consistency
2. Check for typos or errors in the CSV file
3. Consider reconsidering the expert judgments

### Missing Data Files

```
Folder not found: data/xxx
```

Solution: Ensure the folder path in `config/skeleton.json` matches your `data/` structure.

### Import Errors

```
ModuleNotFoundError: No module named 'src'
```

Solution: Run from project root directory, not from `src/` folder.
