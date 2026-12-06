# Student Performance Analysis

This repository contains the Experiment 9 project: creating and managing a GitHub repository for a student-performance analysis project.

## Project structure

```text
student-performance-analysis/
├── data/student-performance.csv
├── docs/dataset-description.txt
├── notebooks/student_performance_analysis.ipynb
├── src/analysis.py
└── README.md
```

## Problem statement

Use a small academic dataset to inspect student marks, calculate summary statistics, compare average performance by assignment, and generate a visual comparison chart.

## Dataset

`data/student-performance.csv` contains student ID, student name, assignment marks, midterm marks, final marks, attendance percentage, and a derived total. It is synthetic classroom data prepared for demonstration.

## Tools and technologies

- Python 3
- pandas
- matplotlib
- Jupyter Notebook

## How to run

```bash
pip install pandas matplotlib jupyter
python src/analysis.py
jupyter notebook notebooks/student_performance_analysis.ipynb
```

The Python script prints descriptive statistics, identifies the highest performer, and saves `performance_comparison.png` in the project root.

## Expected outcome

The project produces a concise performance summary and a bar chart comparing average assignment, midterm, and final marks. It demonstrates a clean repository layout, dataset documentation, reproducible analysis code, and meaningful Git commits.

## Experiment 9 result

A GitHub repository named `EX9` was organized with project files, documentation, a dataset, Python analysis code, and a Jupyter notebook. The repository can be shared with faculty or team members using its GitHub URL.
