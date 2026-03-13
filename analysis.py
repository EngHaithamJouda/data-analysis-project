import pandas as pd

data = pd.read_csv("sales_data.csv")

print("Total Sales:")
print(data["price"].sum())

print("\nBest Selling Products:")
print(data.groupby("product")["quantity"].sum())

print("\nAverage Order Value:")
print(data["price"].mean())