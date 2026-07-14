import pandas as pd
from utils.loader import load_dataframe

products_df = pd.read_csv("data/products.csv")

load_dataframe(products_df, "products")