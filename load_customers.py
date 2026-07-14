import pandas as pd
from utils.loader import load_dataframe

customers_df = pd.read_csv("data/customers.csv")

load_dataframe(customers_df, "customers")