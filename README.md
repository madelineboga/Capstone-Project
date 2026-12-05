# Retail Store Sales Analysis
ISM2411 — Python for Business Capstone Project

[text](retail_analysis_cleaned.py)

[text](Retail_Sales_Business_Report.pdf)

## Project Overview

This project analyzes a fictional retail sales dataset using Python and pandas. The purpose is to identify which product categories, geographic regions, and customer segments generate the most sales revenue.

The original dataset contains 5,000 records and six columns.

## Tools Used

- Python 3
- pandas for data cleaning and analysis
- matplotlib for charts
- Visual Studio Code for development
- AI Copilot

## Data Cleaning

Before analyzing the data, I performed the following cleaning operations:

1. Removed 40 duplicate records.
2. Converted unit prices from dollar-formatted text into numeric values.
3. Removed records with missing order dates or quantities.
4. Replaced missing geographic regions with "Unknown".
5. Excluded zero-quantity transactions and three unusually large transactions containing 9,999 units.
6. Standardized product category names and corrected spelling inconsistencies.

After cleaning, 4,816 records remained.

## Business Questions and Results

### 1. Which product category generates the most revenue?

Electronics generated the highest revenue at **$809,022.39**, representing approximately 41.4% of total revenue.

### 2. Which geographic region generates the most revenue?

The South region generated the highest revenue at **$596,104.87**, representing approximately 30.5% of total revenue.

### 3. Which customer segment generates the most revenue?

Corporate customers generated the highest revenue at **$961,868.53**, representing approximately 49.2% of total revenue.

## Overall Results

Total sales revenue from the cleaned dataset was **$1,956,222.21**.

## Project Files

- `capstone_retail.csv` — Original dataset
- `retail_analysis.py` — Python analysis program
- `revenue_by_category.png` — Product category chart
- `revenue_by_region.png` — Geographic region chart
- `revenue_by_segment.png` — Customer segment chart

## How to Run the Project

Install the required Python libraries:

```bash
python3 -m pip install pandas matplotlib
```

Run the analysis from the project directory:

```bash
python3 retail_analysis.py
```

The program prints the analysis results and saves three PNG charts in the project directory.

## Limitations

This analysis uses fictional data. Revenue measures sales value rather than profitability. Records with unknown regions were retained, and unusually large quantities were excluded because they could distort the results.