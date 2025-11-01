import os
import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

# Locate project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'churn.db')

# Connect to SQLite DB
engine = create_engine(f'sqlite:///{DB_PATH}')

# Load table
df = pd.read_sql('SELECT * FROM customers', engine)

# Summary
print("Total records:", len(df))
print(df.head())

# 1. Churn distribution
churn_counts = df['Churn'].value_counts()
churn_counts.plot(kind='bar', color=['skyblue', 'salmon'])
plt.title('Customer Churn Distribution')
plt.xlabel('Churn')
plt.ylabel('Count')
plt.show()

# 2. Churn rate by contract type
query = """
SELECT Contract, 
       ROUND(SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*),2) AS churn_rate
FROM customers
GROUP BY Contract;
"""
contract_churn = pd.read_sql(query, engine)
plt.bar(contract_churn['Contract'], contract_churn['churn_rate'], color='orange')
plt.title('Churn Rate by Contract Type')
plt.xlabel('Contract Type')
plt.ylabel('Churn Rate (%)')
plt.show()
