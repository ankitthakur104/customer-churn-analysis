import os
import pandas as pd
from sqlalchemy import create_engine

# Locate project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'WA_Fn-UseC_-Telco-Customer-Churn.csv')
DB_PATH = os.path.join(BASE_DIR, 'churn.db')

# Load dataset
df = pd.read_csv(DATA_PATH)

# Clean data
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df.dropna(inplace=True)

# Create SQLite database and load table
engine = create_engine(f'sqlite:///{DB_PATH}')
df.to_sql('customers', con=engine, if_exists='replace', index=False)

print("✅ Database created successfully at:", DB_PATH)
