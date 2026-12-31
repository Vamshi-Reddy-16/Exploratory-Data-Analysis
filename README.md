# Titanic Exploratory Data Analysis

> Explore patterns and relationships in passenger data using descriptive statistics and visualization.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)

## Overview

Explore patterns and relationships in passenger data using descriptive statistics and visualization. This learning-oriented project uses a Jupyter notebook to document the workflow and its outputs.

## Workflow

1. Load and inspect the dataset.
2. Handle missing values and duplicates.
3. Generate descriptive statistics and exploratory plots.
4. Examine correlations and summarize findings.

## Repository contents

| File | Purpose |
| --- | --- |
| [`EDA_Project.ipynb`](./EDA_Project.ipynb) | Notebook containing code and analysis |
| [`Titanic-Dataset.csv`](./Titanic-Dataset.csv) | Input dataset |

## Technology stack

Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter.

## Getting started

```bash
git clone https://github.com/Vamshi-Reddy-16/Exploratory-Data-Analysis.git
cd Exploratory-Data-Analysis
python -m pip install jupyter pandas numpy matplotlib seaborn
python -m jupyter notebook EDA_Project.ipynb
```

Run the notebook cells in order from the repository directory. Refer to the notebook for exact preprocessing choices and results.

## Author

[Kotha Vamshidhar Reddy](https://github.com/Vamshi-Reddy-16) · CSE (AI & ML)

## Reusable exploratory analysis utilities

`csv_profile.profile_csv(path)` reports column missingness and unique nonempty values; `numeric_profile.numeric_profile(values)` separates invalid and missing observations and reports descriptive statistics; `categorical_profile.categorical_profile(values)` summarizes frequencies; `correlation.pearson_pairs(left, right)` reports complete-pair count and Pearson correlation (undefined results are `None`).

Run `python -m unittest test_eda_extensions -v`. These are descriptive utilities, not causal inference, and the original notebook remains unchanged.

Run `python titanic_profile.py > profile.json` for a dependency-free Titanic report combining completeness, numeric and categorical profiles and IQR outliers. Outlier indices are zero-based data-row positions; flags are exploratory, not automatic deletion rules.
