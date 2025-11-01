# Customer Churn Analysis (Python + SQL)

## Project Overview
This project analyzes telecom customer churn data to identify patterns that drive customer loss.  
Built using **Python**, **SQLite**, and **pandas** to demonstrate data cleaning, SQL querying, and visualization.

## Tools & Tech Stack
- Python (pandas, matplotlib, seaborn, SQLAlchemy)
- SQLite (for query-based analysis)
- Power BI (future visualization extension)

## Steps
1. `setup_db.py` → Converts CSV into SQLite database (`churn.db`)
2. `analysis.py` → Runs SQL queries and visualizes churn patterns

## Key Insights
- Month-to-month contracts show the highest churn rate.
- Customers with fiber internet churn more frequently.
- Higher monthly charges correlate with higher churn probability.

## Folder Structure
data/ → Dataset
notebook/ → Python scripts
sql/ → SQL queries


## How to Run
pip install -r requirements.txt
python notebook/setup_db.py
python notebook/analysis.py