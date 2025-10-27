# Solution Analysis Scripts

This folder contains two powerful scripts for analyzing and verifying NeurIPS 2025 Google Code Golf Championship solutions.

## Scripts Overview

### 1. `analyze_solutions.py` - Comprehensive Analysis
**Purpose**: Complete analysis with detailed scoring and CSV reporting

**Features**:
- Validates all solutions against test cases
- Calculates scores using competition rules: `max(1, 2500 - character_length)`
- Generates detailed CSV report with validation status
- Provides summary statistics

**Usage**:
```bash
python analyze_solutions.py
```

**Output**: 
- `analysis_report.csv` with columns:
  - task_name (e.g., "task001")
  - filename (e.g., "task001.py")
  - file_size (bytes)
  - score (competition scoring)
  - validation_status (PASS/FAIL)
  - validation_message (detailed error info)

### 2. `verify_solutions.py` - Quick Verification
**Purpose**: Fast validation without detailed analysis

**Features**:
- Batch verification of all solutions
- Individual task verification
- No visualization (fast execution)
- Detailed error reporting

**Usage**:
```bash
# Verify all solutions
python verify_solutions.py

# Verify specific task
python verify_solutions.py 1    # Verifies task001.py
python verify_solutions.py 25   # Verifies task025.py
```

## Directory Structure Expected

```
SolScripts/
├── analyze_solutions.py
├── verify_solutions.py
├── submission/           # Your solution files here
│   ├── task001.py
│   ├── task002.py
│   └── ...
└── ../Data/              # Task data files
    ├── task001.json
    ├── task002.json
    └── ...
```

## Solution File Format

Each solution must be a Python file with:
- A function named `p(input_grid)` 
- The function returns the transformed grid
- Only Python standard library imports allowed

Example solution:
```python
def p(grid):
    # Your transformation logic here
    return transformed_grid
```

Or compact format:
```python
p=lambda g:[[transformation logic]]
```

## Competition Scoring Rules

- **Correct solution**: `max(1, 2500 - character_count)`
- **Incorrect solution**: `0.001`
- **Goal**: Minimize character count while maintaining correctness

## Quick Start

1. Place your solution files in `submission/` folder
2. Run analysis: `python analyze_solutions.py`
3. Check `analysis_report.csv` for detailed results
4. Fix any failing solutions
5. Re-run verification: `python verify_solutions.py`

## Output Examples

### analyze_solutions.py output:
```
Found 400 solution files to analyze...
Analyzing task001.py...
  Size: 52 bytes, Score: 2448, Status: PASS
...
=== ANALYSIS SUMMARY ===
Total files analyzed: 400
Passed validation: 385
Failed validation: 15
Total score: 892,450.015
Average score per task: 2231.13
Results saved to: analysis_report.csv
```

### verify_solutions.py output:
```
Found 400 solution files to verify...
==================================================
Verifying task001.py... ✅ PASS
Verifying task002.py... ❌ FAIL - Output mismatch in test
...
==================================================
SUMMARY: 385 passed, 15 failed out of 400 solutions
⚠️  15 solutions need attention before submission
```

## Error Handling

The scripts handle various error scenarios:
- Missing task data files
- Import errors in solution files
- Runtime errors during execution
- Invalid output formats
- Missing `p()` function

All errors are clearly reported with specific error messages to help debugging.

## Tips for High Scores

1. **Test thoroughly**: Use `verify_solutions.py` frequently during development
2. **Optimize character count**: Every character matters in code golf
3. **Use lambda functions**: Often shorter than `def` statements  
4. **Leverage Python built-ins**: `map`, `zip`, list comprehensions
5. **Check edge cases**: Ensure solutions work on all test examples