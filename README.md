# COVID Data Analysis

## Goal

Practice data cleaning and basic analysis on a small sample COVID-style dataset: handling missing values, removing duplicates, fixing data types, and summarizing cases by state.

> Note: The data in `analysis.py` is sample practice data, not official statistics.

## Tools

- Python
- pandas
- matplotlib

## Steps

1. Install libraries: `pip install pandas matplotlib`
2. Run the script: `python analysis.py`
3. See the raw data with missing values and a duplicate row.
4. Clean the data: drop duplicates, fill missing values, convert dates.
5. View totals by state and a bar chart of total cases.

## What I Learned

- `df.isnull().sum()` finds missing values
- `df.drop_duplicates()` removes duplicate rows
- `fillna(0)` replaces missing numbers
- `pd.to_datetime()` converts text to dates
- `groupby()` summarizes cases by state
- Data cleaning must happen before analysis

## File

- `analysis.py` - data cleaning and analysis script
