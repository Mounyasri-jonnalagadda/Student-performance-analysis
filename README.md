# Student Performance Statistical Analysis

This repository contains a Python analysis script for the UCI Student Performance dataset (`student-mat.csv`). The script performs data loading, exploration, missing value handling, feature creation, statistical calculations, and saves a final report.

## Files

- `student_performance_analysis.py` - Main analysis script.
- `student-mat.csv` - Math student performance dataset (UCI).
- `student_performance_analysis_report.txt` - Generated summary report.
- `requirements.txt` - Project dependencies.

## Requirements

- Python 3.8+
- `pandas`

## Installation

1. Open a terminal in this folder.
2. Install dependencies:

```powershell
pip install -r requirements.txt
```

## Usage

Run the analysis script:

```powershell
python student_performance_analysis.py
```

The script will print intermediate output and create `student_performance_analysis_report.txt`.

## Notes

- Ensure `student-mat.csv` is in the same folder as `student_performance_analysis.py`.
- The script includes exception handling for file loading and report writing.
