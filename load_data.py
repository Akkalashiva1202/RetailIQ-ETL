import pandas as pd

from utils.loader import load_dataframe

sales_df = pd.read_csv("data/sales.csv")

load_dataframe(sales_df, "sales")

print("Sales loaded successfully.")